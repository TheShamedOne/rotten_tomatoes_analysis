import numpy as np
import pandas as pd

from functions import read_data, collect_actor_data

path = "archive/new_rotten_tomatoes_dataset.json"
drop_columns = ["emsId", "vanity", "full_image", "full_title", "critic_reviews", "full_consensus", "directors"]

df = read_data(path, drop_columns)

thresholds = dict()

thresholds["rotten"] = 59
thresholds["unpopular"] = 59
thresholds["fresh"] = 75
thresholds["popular"] = 75
thresholds["movies_minimum"] = 5
thresholds["success_ratio"] = 0.75
thresholds["rotten_ratio"] = 0.75

# Movies that did well with critics

critics_clean = df[np.isreal(df["critics_score"])]
certified_fresh = critics_clean[critics_clean["critics_score"] >= thresholds["fresh"]]

# Movies that did well with audience

audience_clean = df[np.isreal(df["audience_score"])]
popular = audience_clean[audience_clean["audience_score"] >= thresholds["popular"]]

# Movies that did well with both

both_clean = df[np.isreal(df["audience_score"]) & np.isreal(df["critics_score"])]
popular_fresh = both_clean[(both_clean["audience_score"] >= thresholds["popular"]) & 
                           (both_clean["critics_score"] >= thresholds["fresh"])]

# Movies that flopped with both

rotten_unpopular = both_clean[(both_clean["audience_score"] <= thresholds["unpopular"]) &
                              (both_clean["critics_score"] <= thresholds["rotten"])]

# Actors frequently in successful movies

  # In order to be frequent, actors must have been in at least 5 movies and 75% of those
  # movies need to be both popular and certified fresh

actor_dict = collect_actor_data(both_clean, thresholds)

successful_actors = dict()

for Id in actor_dict.keys():
  total_movies = actor_dict[Id]["frequency"]["total"]
  successful_movies = actor_dict[Id]["frequency"]["successful"]

  frequent_actor = (total_movies >= thresholds["movies_minimum"])
  frequently_successful = (successful_movies/total_movies >= thresholds["success_ratio"])

  if (frequent_actor & frequently_successful):
    successful_actors[Id] = actor_dict[Id]["name"]

print(successful_actors)

# Actors frequently in unsuccessful movies

rotten_actors = dict()

for Id in actor_dict.keys():
  total_movies = actor_dict[Id]["frequency"]["total"]
  rotten_movies = actor_dict[Id]["frequency"]["rotten"]

  frequent_actor = (total_movies >= thresholds["movies_minimum"])
  frequently_rotten = (rotten_movies/total_movies >= thresholds["rotten_ratio"])

  if (frequent_actor & frequently_rotten):
    rotten_actors[Id] = actor_dict[Id]["name"]

# Actors that frequently work well together

  # Actors that are frequently casted together
cast_dict = dict()

  # Actors that are freqeuntly casted together and are successful
successful_cast_dict = dict()

# for cast, critic_score, audience_Score, title in zip(both_clean["cast"], both_clean["critics_score"], both_clean["audience_score"], both_clean["title"]):

# Actors that frequently rotten together

# Most frequent genre

# Least frequent genre

# frequent genre combinations

# movies by year

# fresh/popular movies by year