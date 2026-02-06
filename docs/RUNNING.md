# Running the Travel Weather API

## Prerequisites
- Python 3.10+
- Git
- (Optional) Docker

## Run locally (venv)
1. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Start the app:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

4. Open the API docs in your browser:

http://localhost:8000/docs

Files of interest:
- Application entry: `main.py` (see `main.app`)
- Data: `weather.json`
- Tests: `test_main.py`

## Run tests
Run the test suite with:

```bash
pytest -q
```

## Run with Docker
1. Build the image:

```bash
docker build -t travel-weather .
```

2. Run the container:

```bash
docker run -p 8000:8000 travel-weather
```

3. Open the API docs:

http://localhost:8000/docs

## Use Dev Container / Codespaces
Open the repository in GitHub Codespaces or VS Code Dev Containers. The container is configured by `devcontainer.json` and can be used to run the app or tests inside a reproducible environment.

## Notes
- API routes are defined in `main.py`: `main.root`, `main.countries`, `main.cities`, and `main.monthly_average`.
- The dataset is `weather.json` and tests live in `test_main.py`.
