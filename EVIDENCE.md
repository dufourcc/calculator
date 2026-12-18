# Coursework evidence

## 1. Starting point and Git review

starting commit: c59d1ab730aefa4e15bbe9347c3c78779ec8a6c5
i used the calculator.py file from the labs mostly unchanged. batch_runner.py, batch_runner.py, data/ and the EVIDENCE.md template have all come from the studrnt pack supplied on moodle.
PR URL: https://github.com/dufourcc/calculator/pull/1 

self review;
the before ci run in evidence shows 0 tests collected, because the test file has not reached github yet. my local runs and hook transcripts show the notimplementederror failure, i will explain this segment in EVIDENCE.md section 2

i developed on 3.15 locally but ci and docker use 3.13, which is a limitation i considered in my project

## 2. Test failure, diagnosis and fix

requirement and retained test; R1 test_batch_calculator.py::test_add which calls process_calculation("add","2","5") and expects ("OK", 7, "")
expected result and actual failure; the excepcted tuple, versus the actual notimplementederror: complete process_calculation for the coursework, raised from the stub at batch_calculator.py line 21
before/fix commits;
the fix commit; 
471651dec49a441ebe820f48d030d8bcd772ebe3
before commit; 
e4f95e637edda1a567f305cedba272494d452a5e
failing/passing local runs; python -m pytest -v > evidence/local-before.txt 2>&1 (failed) and local-after.txt (passed) also hook-blocked.txt and hook-allowed.txt show the same failure and pass through the check script
failing/passing CI runs; 
run URL: 
https://github.com/dufourcc/calculator/actions/runs/50281548036
- CI diagnosis: [event, runner, job, failed step and useful log message]
- Cause and implementation fix: [explain what changed and why]


https://github.com/dufourcc/calculator/actions/runs/50036280267

## 3. Repeatable checks and local hook

common check script; scripts/check.sh, run as bash scripts/check.sh locally and in ci (the "Run the checks" step in .github/workflows/ci.yml)
prequisites and hook installation; Python and pip install -r requirements-dev.txt.  to enable the hook in a fresh clone, run cp hooks/pre-commit .git/hooks/pre-commit and chmod +x .git/hooks/pre-commi ; the tracked copy has its executable bit stored with git update-index --chmod=+x. see readme.md section on enabling the hook
blocked commit attempt; the transcript is evidence/hook-blocked.txt. the base commit is the one before the attempt, "add pre commit hook" (6aee0cf in PR ), , the working-tree state = README.md modified and staged with a test line. The commit was refused with test_add failing, and no new hash was created
permitted commit after the fix; evidence/hook-allowed.txt, resulting hash 471651dec49a441ebe820f48d030d8bcd772ebe3, with the base being the hook commit
hook limitations and independent ci checks; pre=commit hooks can be bypassed via git commit --no-- verify, and hooks stored in .git/hooks arent copied when someone clones the repository, so a different developer on the team may not actually get the same hook. github actions provides an independent ci check by running tests on pushed changes and pull requests, so problems are caught even when the local hook is unavailable/skipped

## 4. Native and container batch runs

**native normal/mixed runs**
native normal run: python batch_runner.py data/normal.csv results.csv
native mixed run: python batch_runner.py data/mixed.csv mixed-results.csv
mixed-run results: evidence/native-mixed-results.csv
mixed-run summary: evidence/native-mixed-summary.txt
mixed-run errors: evidence/native-mixed-errors.txt
native mixed batch command: python batch_runner.py data/mixed.csv mixed-results.csv > evidence/native-mixed-summary.txt 2> evidence/native-mixed-errors.txt
mixed results were copied to evidence/native-mixed-results.csv

the image was based on python:3.13-slim. i used this version because the slim provides a smaller base image, whuke the 3.13 version tag makes this python version predictable and easier reproducible.

**container build/run commands and image tag**
the docker image was built using docker build -t calculator:local
the image ID is 9395c5f48245
normal batch; MSYS_NO_PATHCONV=1 docker run --rm -v "$(pwd)/data":/data -v "$(pwd)/out":/out calculator:local /data/normal.csv /out/results.csv

mixed batch; MSYS_NO_PATHCONV=1 docker run --rm -v "$(pwd)/data":/data -v "$(pwd)/out":/out calculator:local /data/mixed.csv /out/mixed-results.csv

**i/o transfer**
Used docker volume mounts to counteract the problem of docker not being able to direct access files on host computer
the local data/folder was mounted at /data inside the container
the local out/folder was mounted at /out inside the container
the runner read the input csv from /data and wrote results to /out
as /out was mounted to the local out/ folder the generated results are still accessible after the container stops

**mixed-run interpreation**
the mixed batch processed 8 records. 4 of them succeeded and 4 failed
the errors were;
record 2: DIVISION_BY_ZERO
record 4: UNKNOWN_OPERATION
record 5: INVALID_NUMBER
record 8: INVALID_NUMBER

this shows how an invalid record/invalid records does not stop the batch from processing valid records subsequently 

**python version and docker environment**
docker base image; python:3.13-slim
docker image tag; calculator:local
docker image ID; 9395c5f48245
docker version; 29.10.2, build 57d3ebd
local python version; 3.15.3
operating system; windows 11

## 5. Container checks in CI during development

checked-out source commit and CI run; github actions checks the repository source and runs the calculator CI workflow,
ci run url: 
https://github.com/dufourcc/calculator/actions/runs/50281548036
all ci evidence in evidence/
test gate, image build and smoke-test outcomes; the workflow first runs bash scripts/check.sh to execute the automated test,  then builds the docker image using docker build -t calculator:ci . and runs bash scripts/smoke.sh. The local smoke test completed successfully
smoke fixture and expected-output check; the smoke test uses smoke/input.csv as its input and compares the generated output against smoke/expected.csv, it checks that the output file exists and that its contents match the expected results
failure handling; The workflow stops if an earlier step fails.
The smoke script uses set -e and diff to ensure that a failed Docker command, missing output file or incorrect CSV output causes the smoke check to fail, ad this prevents an unsuccessful check from being reported as a successful CI run

## 6. Reproduction notes

checkout tested during development; the main branch was tested during development, the commit hash will be recorded using git rev-parse HEAD
documented setup and commands tried; see readme.md for setup instructions and commands, the automated checks were run using bash scripts/check.sh and the docker smoke test was run using bash scripts/smoke.sh
outcome and any limitations; all 17 automated test functions passed. the local docker smoke test passed also passed, producing the expected CSV output. a final fresh checkour test of the tagged release commit is completed.

