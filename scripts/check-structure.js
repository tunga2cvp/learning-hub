const fs = require('fs');
const path = require('path');

const required = [
  'README.md',
  'cv/nguyen-thanh-tung-frontend-cv.md',
  'cv/recruiter-notes.md',
  'interview-plan/12-week-roadmap.md',
  'interview-plan/baseline-and-readiness.md',
  'interview-plan/binance-bap.md',
  'interview-plan/question-bank-from-reviews.md',
  'interview-plan/worldquant-frontend.md',
  'practice/algorithms/README.md',
  'practice/react/README.md',
  'practice/testing/README.md',
  'practice/frontend-system-design/README.md',
  'practice/projects/01-market-watch-dashboard.md',
  'practice/sql-linux/README.md'
];

const missing = required.filter((file) => !fs.existsSync(path.join(process.cwd(), file)));

if (missing.length > 0) {
  console.error('Missing files:');
  for (const file of missing) console.error(`- ${file}`);
  process.exit(1);
}

console.log('learning-hub structure looks good');
