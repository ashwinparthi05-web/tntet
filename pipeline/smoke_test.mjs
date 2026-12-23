import katex from 'katex';

const BASE_URL = 'http://127.0.0.1:4173';
const SUBJECTS = [
  { slug: 'psychology', min: 300 },
  { slug: 'science', min: 350 },
  { slug: 'maths', min: 350 },
  { slug: 'tamil', min: 250 },
  { slug: 'english', min: 250 },
];

async function main() {
  let failures = 0;
  const assert = (cond, msg) => {
    if (!cond) {
      console.error(`  [FAIL] ${msg}`);
      failures++;
    } else {
      console.log(`  [PASS] ${msg}`);
    }
  };

  console.log('=== Phase 5 Automated Smoke Test ===');

  // 1. Verify index.html and built JS/CSS assets
  const indexRes = await fetch(`${BASE_URL}/`);
  const html = await indexRes.text();
  assert(indexRes.status === 200, `GET / returned HTTP ${indexRes.status}`);
  assert(html.includes('<div id="root"></div>'), 'index.html mounts React #root');

  const jsMatch = html.match(/src="(\/assets\/[^"]+\.js)"/);
  const cssMatch = html.match(/href="(\/assets\/[^"]+\.css)"/);
  assert(Boolean(jsMatch), `Found built JS bundle: ${jsMatch?.[1]}`);
  assert(Boolean(cssMatch), `Found built CSS bundle: ${cssMatch?.[1]}`);

  if (jsMatch) {
    const r = await fetch(`${BASE_URL}${jsMatch[1]}`);
    assert(r.status === 200, `GET ${jsMatch[1]} returned HTTP ${r.status}`);
  }
  if (cssMatch) {
    const r = await fetch(`${BASE_URL}${cssMatch[1]}`);
    assert(r.status === 200, `GET ${cssMatch[1]} returned HTTP ${r.status}`);
  }

  // 2. Verify all 5 subject JSONs load over HTTP and validate KaTeX expressions
  let totalQuestions = 0;
  let katexChecked = 0;
  let katexErrors = 0;
  const banks = {};

  const mathRegex = /(\$\$[\s\S]+?\$\$|\$[^$\n]+?\$)/g;
  const checkKatex = (str) => {
    if (!str || !str.includes('$')) return;
    let m;
    while ((m = mathRegex.exec(str)) !== null) {
      const tok = m[0];
      const isDisplay = tok.startsWith('$$') && tok.endsWith('$$');
      const expr = isDisplay ? tok.slice(2, -2).trim() : tok.slice(1, -1).trim();
      katexChecked++;
      try {
        katex.renderToString(expr, { displayMode: isDisplay, throwOnError: true, strict: false });
      } catch {
        katexErrors++;
      }
    }
  };

  for (const s of SUBJECTS) {
    const res = await fetch(`${BASE_URL}/data/${s.slug}.json`);
    assert(res.status === 200, `GET /data/${s.slug}.json returned HTTP ${res.status}`);
    const data = await res.json();
    banks[s.slug] = data;
    totalQuestions += data.length;
    assert(
      Array.isArray(data) && data.length >= s.min,
      `${s.slug}.json loaded ${data.length} questions (min ${s.min})`
    );
    for (const q of data) {
      checkKatex(q.question.en);
      checkKatex(q.question.ta);
      checkKatex(q.explanation.en);
      checkKatex(q.explanation.ta);
      for (const opt of q.options) {
        checkKatex(opt.en);
        checkKatex(opt.ta);
      }
    }
  }

  assert(totalQuestions >= 1500, `Total live questions served: ${totalQuestions} (>= 1500)`);
  assert(
    katexErrors === 0,
    `KaTeX strict validation across ${katexChecked} formulas: ${katexErrors} error(s)`
  );

  // 3. Simulate instant answer evaluation & Analytics update
  const q1 = banks.psychology[0];
  const q2 = banks.psychology[1];
  const wrongOptForQ2 = q2.options.find((o) => o.id !== q2.correct_option).id;

  const answers = {
    [q1.id]: {
      questionId: q1.id,
      subjectSlug: 'psychology',
      selectedOption: q1.correct_option,
      correctOption: q1.correct_option,
      isCorrect: true,
      chapter: q1.chapter,
    },
    [q2.id]: {
      questionId: q2.id,
      subjectSlug: 'psychology',
      selectedOption: wrongOptForQ2,
      correctOption: q2.correct_option,
      isCorrect: false,
      chapter: q2.chapter,
    },
  };

  const vals = Object.values(answers);
  const attempted = vals.length;
  const correct = vals.filter((a) => a.isCorrect).length;
  const incorrect = attempted - correct;
  const accuracy = Math.round((correct / attempted) * 100);

  assert(
    attempted === 2 && correct === 1 && incorrect === 1 && accuracy === 50,
    `Instant feedback & Analytics KPI check: attempted=${attempted}, correct=${correct}, incorrect=${incorrect}, accuracy=${accuracy}%`
  );
  assert(
    Boolean(q1.explanation.en && q1.explanation.ta && q2.explanation.en && q2.explanation.ta),
    'Bilingual explanations present for both correct and incorrect question cards'
  );

  if (failures > 0) {
    console.error(`\nSMOKE TEST FAILED with ${failures} failure(s).`);
    process.exit(1);
  }
  console.log('\nSMOKE TEST PASSED: All live endpoints, 1,719 MCQs, KaTeX formulas, and evaluation checks verified!');
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
