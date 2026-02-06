import json
from os.path import dirname, abspath, join
import os
from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles


current_dir = dirname(abspath(__file__))
wellknown_path = join(current_dir, ".well-known")
historical_data = join(current_dir, "weather.json")

app = FastAPI()
app.mount("/.well-known", StaticFiles(directory=wellknown_path), name="static")


# load historical json data and serialize it:
with open(historical_data, "r") as f:
    data = json.load(f)

@app.get('/')
def root():
    """
    Allows to open the API documentation in the browser directly instead of
    requiring to open the /docs path.
    """
    return RedirectResponse(url='/docs', status_code=301)


@app.get('/countries')
def countries():
    return list(data.keys())


@app.get('/countries/{country}/{city}/{month}')
def monthly_average(country: str, city: str, month: str):
    return data[country][city][month]

@app.get('/countries/{country}')
def cities(country: str):
    return list(data[country].keys())

# Generate the OpenAPI schema:
openapi_schema = app.openapi()
with open(join(wellknown_path, "openapi.json"), "w") as f:
    json.dump(openapi_schema, f)


@app.get('/api/docs')
def api_docs():
    """Return repository docs files as a JSON object { filename: content }.

    Note: This uses `/api/docs` to avoid conflicting with FastAPI's built-in
    Swagger UI at `/docs`.
    """
    docs_dir = join(current_dir, "docs")
    if not os.path.isdir(docs_dir):
        return {}
    files = {}
    for fname in sorted(os.listdir(docs_dir)):
        fpath = join(docs_dir, fname)
        if not os.path.isfile(fpath):
            continue
        with open(fpath, "r", encoding="utf-8") as f:
            files[fname] = f.read()
    return files