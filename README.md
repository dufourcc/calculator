# Overview
A Python 3 calculator developed as a devops coursework project, expanding on a basic python interface calculator with features such as automated testing via ci pipeline and docker containerisation. 

the main purpose of this project was to demonstrate how an application can be tested, automated, then packaged and released using devops practices and culture.

## acceptance criteria
the completed project shall follow the following criteria:

all four arithmetic operations produce correct results
positive numbers, negative numbers, decimals and whitespace are supported
division by zero can be handed without an unhandled exception
invalid operations/operands return appropriate error codes
the original calculator remains usable
automated tests pass both loally and in github actions
an invalid csv record wont prevent subsequent records from being processed
the docker image can process batch csv files
the container smoke test checks generated output against expected results

## requirements and setup
the project uses;
python 3.13
pytest
docker
git

clone the repositiry and enter the project directory, 
install the development dependences;
python -m pip install -r requirements-dev.txt

## running the calculator
run the original calculator using 
python calculator.py
enter the first number, an oerator, and the second number when prompted

the batch runner accepts an input csv file and an output csv file
input files use the following header;
operation,a,b
run the supplied normal batch;
python batch_runner.py data/normal.csv results.csv
run the supplied mixed batch;
python batch_runner.py data/mixed.csv mixed-results.csv
the output contains the columns;
 row,status,result,error_code
the output preserves the order of input records, errors are recorded in output rather than stopping the entire batch

## testing and automation
run the projects check script from the repository root;
bash scripts/check.sh
this runs the pytest test suite, and the script returns a non-zero ecist status if a check fails

the project has a version controlled hook in hooks/pre-commit
to install it in a fresh clone using git bash;
cp hooks/pre-commit .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
the hook runs the same check script before any commit is created,
hooks are local to a git repo and are not automatically copied when it is cloned. they can also be bypassed with git commit --no--verify, so they cant fully replace CI ever

github actions runs the calculator continuous integration workflow on pushes to main and coursework as well as pull requests
the workflow-
1. checks repository
2. sets up python 3.13
3. installs developmental dependencies
4. runs scripts/check.sh
5. builds docker image using tag calculator:ci
6. runs the container smoke test using scripts/smoke.sh
a failed test prevents the later image-building and smoke test steps from running, the smoke test also fails if the generated CSV output does not match the expected output

## docker
build the local docker image from the repo root;
docker build -t calculator:local
the dockerfile uses the python:3.13-lim base image and sets app as the working directory
building an image packages both application and runtime environment, running a contaner creates an instance of that image for the calculator to be executed

create an output directory;
mkdir -p out
run the normal batch;
MSYS_NO_PATHCONV=1 docker run --rm \
  -v "$(pwd)/data":/data \
  -v "$(pwd)/out":/out \
  calculator:local \
  /data/normal.csv /out/normal-results.csv
run the mixed batch;
MSYS_NO_PATHCONV=1 docker run --rm \
  -v "$(pwd)/data":/data \
  -v "$(pwd)/out":/out \
  calculator:local \
  /data/mixed.csv /out/mixed-results.csv

-v options mount local input and output directories into the container, and this allows the containe to read the csv files and write results that can be then inspected from the host computer.

run the automated docker smoke test;
bash scripts/smoke.sh
the smoke test uses smoke/input.csv as its input, smoke/expected.csv as the expected output, smoke-output/ for the generated results
it checks that the output file exists and compares its contents against the expected csv file

## release notes
cw-v1.0
the first coursework release includes;
completed batch calculation funcionality
a repeatable local check script
a version controlled pre-commit hook
automated tests for error handling
automated tests for arithmetic operations
an automated container smoke test
docker configuration and container execution
github actions CI

## reused material and ai declaration
the project is built around the calculator developed on the devops course lab work, so the orignal arithmetic functions from calculator.py were kept, and the batch_runner.py, batch_calculator.py and data/ examples from the moodle zip kit were also used in the coursework

ai assistance was used, mainly to make  the brief clearer and help understand the requirements of the project.
