#!/bin/bash

# Ensure verifier log directory exists
mkdir -p /logs/verifier

# Run tests and output CTRF json report
pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py -rA
EXIT_CODE=$?

# Write reward value based on exit code
if [ $EXIT_CODE -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit $EXIT_CODE
