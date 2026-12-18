# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: 11a59c2011aea3f0687d5b4c4d709c81f1c77b76
- Reused lab files, tests and examples: used labs from week 1 to 8
- Feature branch and PR: coursework https://github.com/charlo54/calculator/pull/5 
- Self-review: i added the files whih werec in the zipped file

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: R1/R5 Successfulcalculations/ Add independently chosen pytest tests
- Expected result and actual failure: all caluclatcions which involve negative numbers will calculate as normal unless it has an error
- Before/fix commits: 8fc177099db6d049bee529255b234508d4d0e183
- Failing/passing local runs: python3 batch_runner.py data/normal.csv results.csv all equations involving negative numbers are invalid
- Failing/passing CI runs: (https://github.com/charlo54/calculator/commit/8fc177099db6d049bee529255b234508d4d0e183)
- CI diagnosis:  I used an isdigit() function which meant all negative numbers were immediately invalid numbers
- Cause and implementation fix: switched isdigit() to try hangingc a and b to float, so it doesnt disregard negatives while transforming int into float

## 3. Repeatable checks and local hook

- Common check script: chmod +x .githooks/precommit
- Prerequisites and hook installation: git config core.hooksPath hooks
- Blocked commit attempt: if it doesnt pass tests in the hook it wont allow it to be commited, which is why the hook is precommit
- Permitted commit after the fix:(https://github.com/charlo54/calculator/commit/ac3398450453de52e52914ac1d903543f49a0806)
- Hook limitations and independent CI checks: local hooks can be bypassed or disabled so github actions runs checks independently

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: python3 batch_runner.py data/mixed.csv mixed-results.csv 
- Container build/run commands and image tag: python3 batch_runner.py data/normal.csv results.csv  localhost/calculator:ci
- Input/output transfer: 1 input at a time, 1 out which is compared with one stored
- Mixed-run interpretation: each record will cdeliver its own result and error message if needed
- Python version and Docker environment: Python 3.11 podman version 4.9.3

## 5. Container checks in CI during development

- Checked-out source commit and CI run: 65b1664027e21b78b84f09b5aac6fd5a2d83ca3c (https://github.com/charlo54/calculator/commit/65b1664027e21b78b84f09b5aac6fd5a2d83ca3c) 
- Test gate, image build and smoke-test outcomes: selet what rulesets and tests you want to apply to the CI. then when selectedeah time there is a commit, it will also go through an additional round of checks in the CI to ensure safe commits and merging
- Smoke fixture and expected-output check: odman run --rm -v "$(pwd)/coursework/data:/app/data:Z" localhost/calculator:ci python batch_runner.py data/smoke.csv data/smoke-actual.csv
cat coursework/data/smoke-actual.csv
- Failure handling: this prevents errorous commits and merges from happpening, prevents overwritting

## 6. Reproduction notes

- Checkout tested during development: 36a70d9224964dd27cdb1f39b3a14538b0923184
- Documented setup and commands tried: to atiatce all vtests, on README.txt
- Outcome and any limitations: is possible to --force which will ruin most tests, especially those preventing commits to failed tests

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
