#!/usr/bin/env node
/* simulate.js: run a finished voter quiz without a browser.

   node scripts/simulate.js path/to/quiz.html [answers.json]

   Checks the quiz's setup, then answers it as a series of synthetic voters
   and prints each one's cheat sheet:
     - everything YES, everything NO, everything skipped
     - one voter at each pole of each axis (yes to every question that
       pushes the axis that way, no to every question that pushes against)
     - the voter in answers.json, if given: { "Question text.": "yes" | "no" | "skip" }
   Where the quiz offers a choice of ballots, every voter is run on each.

   Exit status 1 when the setup has errors, when a voter who skipped
   everything still receives a recommendation, or when the all-YES and
   all-NO voters receive the same sheet. */
const fs = require('fs');
const vm = require('vm');

const [file, answersFile] = process.argv.slice(2);
if (!file) {
  console.error('usage: node simulate.js quiz.html [answers.json]');
  process.exit(2);
}

const html = fs.readFileSync(file, 'utf8');
const scripts = [...html.matchAll(/<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/g)].map(m => m[1]);
if (!scripts.length) {
  console.error('no inline <script> found in ' + file);
  process.exit(2);
}

// The quiz declares its data with top-level const, which a vm context does
// not expose, so an epilogue hands the needed names out explicitly.
const epilogue = `
;globalThis.__quiz = {
  QUESTIONS, CANDIDATES, MEASURES, RACE_GROUPS, state,
  AXES: (typeof AXES !== 'undefined') ? AXES : null,
  BALLOT_CHOICES: (typeof BALLOT_CHOICES !== 'undefined') ? BALLOT_CHOICES : [],
  checkConfig: (typeof checkConfig === 'function') ? checkConfig : null,
  startQuiz, answer, buildResultsText
};`;

const el = () => ({ innerHTML: '', style: {}, appendChild() {}, click() {}, setAttribute() {} });
const app = el();
const sandbox = {
  console,
  document: { getElementById: () => app, createElement: el, body: el(), title: '' },
  window: { scrollTo() {}, location: { href: 'file:///quiz.html', protocol: 'file:' } },
  navigator: {},
  location: { href: 'file:///quiz.html', protocol: 'file:' },
  setTimeout,
  URL, Blob: function () {},
};
sandbox.globalThis = sandbox;
vm.createContext(sandbox);
vm.runInContext(scripts.join('\n;\n') + epilogue, sandbox, { filename: file });
const quiz = sandbox.__quiz;

let failed = false;

// ---- setup check -----------------------------------------------------------
if (quiz.checkConfig) {
  const { errors, notes } = quiz.checkConfig();
  notes.forEach(n => console.log('note:  ' + n));
  errors.forEach(e => console.log('ERROR: ' + e));
  if (errors.length) failed = true;
  console.log(errors.length ? `\nSetup has ${errors.length} error(s).\n` : 'Setup check passed.\n');
}

// ---- synthetic voters ------------------------------------------------------
function run(ballot, pick) {
  quiz.startQuiz(ballot);
  quiz.QUESTIONS.forEach(q => quiz.answer(pick(q)));
  return quiz.buildResultsText();
}

const voters = [
  ['everything YES', () => 'yes'],
  ['everything NO', () => 'no'],
  ['everything skipped', () => 'skip'],
];
const axisNames = quiz.AXES
  ? Object.keys(quiz.AXES)
  : [...new Set(quiz.QUESTIONS.flatMap(q => Object.keys(q.d || {})))];
axisNames.forEach(axis => {
  [[1, 'high'], [-1, 'low']].forEach(([sign, word]) => {
    voters.push([`${axis}: ${word}`, q => {
      const d = (q.d && q.d[axis]) || 0;
      return d === 0 ? 'skip' : (d * sign > 0 ? 'yes' : 'no');
    }]);
  });
});
if (answersFile) {
  const given = JSON.parse(fs.readFileSync(answersFile, 'utf8'));
  const unknown = Object.keys(given).filter(k => !quiz.QUESTIONS.some(q => q.q === k));
  unknown.forEach(k => { console.log('ERROR: answers.json names a question the quiz does not ask: ' + k); failed = true; });
  voters.push([`voter from ${answersFile}`, q => given[q.q] || 'skip']);
}

const ballots = quiz.BALLOT_CHOICES.length ? quiz.BALLOT_CHOICES.map(b => b.id) : [undefined];
ballots.forEach(ballot => {
  const sheets = {};
  voters.forEach(([name, pick]) => {
    const text = run(ballot, pick);
    sheets[name] = text;
    const head = `===== ${name}${ballot ? ' (ballot ' + ballot + ')' : ''} =====`;
    const tooFew = text.split('\n').find(l => /not enough answers/i.test(l));
    console.log(tooFew && name !== 'everything skipped' ? `${head}\n${tooFew}\n` : `${head}\n${text}\n`);
  });
  if (!/not enough answers/i.test(sheets['everything skipped'])) {
    console.log('ERROR: a voter who skipped every question still received recommendations.');
    failed = true;
  }
  if (sheets['everything YES'] === sheets['everything NO']) {
    console.log('ERROR: the all-YES and all-NO voters received the same sheet. The questions do not separate the candidates.');
    failed = true;
  }
});

process.exit(failed ? 1 : 0);
