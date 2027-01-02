import csv
from pathlib import Path
from fastapi import FastAPI
from models import Link, Movie, Rating, Tag

DATA_DIR = Path(__file__).parent

app = FastAPI()


def load(filename, model):
    result = []
    with open(DATA_DIR / filename, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            obj = model(**row)
            result.append(obj.__dict__)
    return result


@app.get("/")
def hello():
    return {"hello": "world"}


@app.get("/movies")
def get_movies():
    return load("database/movies.csv", Movie)


@app.get("/links")
def get_links():
    return load("database/links.csv", Link)


@app.get("/ratings")
def get_ratings():
    return load("database/ratings.csv", Rating)


@app.get("/tags")
def get_tags():
    return load("database/tags.csv", Tag)
