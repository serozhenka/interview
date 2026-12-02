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

Build a small app that accepts a short MP4 and describes what happens on screen.

- Complete `POST /analyze` in `be/main.py`. Accept a multipart upload in the `file` field. Reject empty files and files larger than 5 MiB.
- On success, return HTTP 200 and a JSON object with one string field, `report`. Write 3–6 sentences that describe the whole video in chronological order. Cover the main people or objects, what they do, and how the scene changes from beginning to end. Stick to what is visible.
- Submit the form from `fe/index.html` and show the report or an error without navigating away.
- Demonstrate the result with the supplied `sample.mp4` and show one failure case.

Use the supplied `analyze_video` stub to check the upload and UI. For live analysis, give a vision-capable model visual evidence from across the clip. If you receive an OpenAI test key, set it as `OPENAI_API_KEY` in the backend environment. Keep it out of the browser and Git.

The sample uses [*Wheelchair basketball 3* by Splash tv](https://commons.wikimedia.org/wiki/File:Wheelchair_basketball_3.webm), resized and transcoded to MP4 under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
