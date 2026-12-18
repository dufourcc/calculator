#!/bin/bash

set -e

cd "$(dirname "$0")/.."

export MSYS_NO_PATHCONV=1

mkdir -p smoke-output

docker run --rm \
    -v "$(pwd)/smoke":/smoke \
    -v "$(pwd)/smoke-output":/output \
    calculator:ci \
    /smoke/input.csv /output/results.csv

test -f smoke-output/results.csv

diff --strip-trailing-cr smoke/expected.csv smoke-output/results.csv

echo "Smoke check passed!"
