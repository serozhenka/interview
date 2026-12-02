# Video analysis interview

## Run locally

With Python 3.11 or newer, run these commands from the repository root.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn be.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000`. FastAPI serves the page from `fe/index.html`.

## Exercise

- Complete `POST /analyze` in `be/main.py`. Accept a multipart upload in the `file` field. Reject empty files and files larger than 5 MiB. Return a JSON `report` string from the supplied `analyze_video` stub.
- Submit the form from `fe/index.html` and show the report or an error on the page without navigating away.
- Show one successful run with `sample.mp4` and one failure case.

The starter runs with a mock analyzer. If you receive an OpenAI test key during the interview, set it as `OPENAI_API_KEY` in your backend environment. Keep it out of the browser and Git. Use synthetic inputs for live model calls.
