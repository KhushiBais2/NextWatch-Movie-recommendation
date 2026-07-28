from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from recommender import Recommender
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="FlickPick API")

# Allow CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

recommender = Recommender()

class FilterRequest(BaseModel):
    # included_genres: List[str] = []
    # excluded_genres: List[str] = []
    # min_year: Optional[int] = None
    # max_year: Optional[int] = None
    # length_category: Optional[str] = None
    # class FilterRequest(BaseModel):
    included_genres: List[str] = []
    excluded_genres: List[str] = []
    min_year: Optional[int] = None
    max_year: Optional[int] = None
    length_category: Optional[str] = None
    industry: Optional[str] = None   # 👈 NEW

@app.get("/")
def root():
    return {"message": "Welcome to the FlickPick Movie Recommendation System API"}

@app.get("/api/movies")
def get_all_movies():
    if recommender.df is None:
        raise HTTPException(status_code=404, detail="Data not found")
    sample_df = recommender.df.head(100)
    sample_df = sample_df.fillna('')
    movies = sample_df.to_dict(orient='records')
    return {"movies": movies}

@app.get("/api/recommend")
def recommend_movie(movie_title: str):
    result = recommender.get_recommendations(movie_title)
    if not result:
        raise HTTPException(status_code=404, detail="No matches found.")
    return {"recommendations": result}

# @app.post("/api/filter")
# def filter_movies(req: FilterRequest):
#     result = recommender.filter_movies(req.included_genres, req.excluded_genres, req.min_year, req.max_year, req.length_category)
#     return {"movies": result}

@app.post("/api/filter")
def filter_movies(req: FilterRequest):
    result = recommender.filter_movies(
        req.included_genres,
        req.excluded_genres,
        req.min_year,
        req.max_year,
        req.length_category,
        req.industry   # 👈 YAHI ADD KARNA HAI
    )
    return {"movies": result}



    
