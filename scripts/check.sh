
#!/bin/bash

# Runs the calculator test suit

set -e

cd "$(dirname "$0")/.."

echo "Running calculator tests..."

python -m pytest -v

echo "All checks passed!"
