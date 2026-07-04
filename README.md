# Harbor Task Repair: Log Report (dynamo/log-report)

This repository contains the repaired version of the `log-report` task for the Terminal-Bench 2 (Harbor) benchmark framework.

## What was wrong

1. **Broken Format:** `task.toml` declared `artifacts` as a string rather than a list, and pointed to `out.json` instead of `report.json`. This failed Pydantic validation and prevented Harbor from identifying the directory as a task.
2. **Unpinned and Leaky Environment:** `environment/Dockerfile` used the unpinned `python:latest` image and copied a `solution_hint.py` file containing the reference implementation, leaking the solution to the agent.
3. **Weak Verifier:** The original test suite only checked if `/app/report.json` was created and non-empty. It did not verify any of the values, making it completely gameable.
4. **Incorrect Reward and Outputs:** The verification script wrote the reward to `/app/reward.txt` instead of `/logs/verifier/reward.txt` and did not produce the required `ctrf.json` test report.
5. **Vague Instructions:** `instruction.md` was ambiguous and did not specify the output path, format, or required JSON fields.

---

## How we found it

1. Checked task execution using `harbor run` which initially failed to resolve the task directory due to the TOML parsing/validation error.
2. Inspected the files (`task.toml`, `environment/Dockerfile`, `instruction.md`, and the verifier scripts under `tests/`) to cross-reference them with the Harbor framework specification.
3. Inspected the built docker context and found `solution_hint.py` leaked in the image build steps.

---

## How we fixed it

1. **task.toml:** Fixed `artifacts` format to a list (`["/app/report.json"]`) and disabled internet access since the task is self-contained.
2. **Dockerfile:** Pinned the base image using a verified SHA-256 digest (`python:3.11-slim@sha256:b27df5841f3355e9473f9a516d38a6783b6c8dfeacaf2d14a240f443b368ddb6`) and removed `solution_hint.py` from the build context and codebase.
3. **Verifier:** Updated `tests/test_outputs.py` to parse the output JSON and assert the correct values (`total_requests == 6`, `unique_ips == 3`, and `top_path == "/index.html"`).
4. **test.sh:** Configured the verifier shell script to run pytest with the CTRF reporter plugin (`--ctrf /logs/verifier/ctrf.json`) and write the final reward (`1` or `0`) to `/logs/verifier/reward.txt`.
5. **instruction.md:** Re-wrote instructions to clearly define the JSON output structure, required keys, and path.
