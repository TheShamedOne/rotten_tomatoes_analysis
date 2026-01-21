import pandas as pd
import json

def read_data(path, drop_columns):
  with open("archive/new_rotten_tomatoes_dataset.json", mode="r", encoding="utf-8") as read_file:
    data = json.load(read_file)

  df = pd.json_normalize(data)

  # drop unnecessary columns

  drop_columns = ["emsId", "vanity", "full_image", "full_title", "critic_reviews", "full_consensus", "directors"]

  for column in drop_columns:
    df = df.drop(column, axis=1)

  return df

def collect_actor_data(movie_df, thresholds):
  actor_dict = dict()

  for cast, critic_score, audience_Score, title in zip(movie_df["cast"], movie_df["critics_score"], movie_df["audience_score"], movie_df["title"]):
      # determine whether the movie was successful
    successful = ((critic_score >= thresholds["fresh"]) & (audience_Score >= thresholds["popular"]))
    rotten = ((critic_score < thresholds["rotten"]) & (audience_Score >= thresholds["unpopular"]))

    for member in cast:
      if "personId" not in member.keys():
        continue
      if member["role"] != "Actor":
        continue
    
      if member["personId"] not in actor_dict.keys():
        actor_dict[member["personId"]] = dict()
        actor_dict[member["personId"]]["name"] = member["name"]
        actor_dict[member["personId"]]["frequency"] = dict()
        actor_dict[member["personId"]]["movies"] = dict()
        actor_dict[member["personId"]]["movies"]["successfull"] = []
        actor_dict[member["personId"]]["movies"]["rotten"] = []
        actor_dict[member["personId"]]["movies"]["all"] = [title]
        actor_dict[member["personId"]]["frequency"]["total"] = 1
        actor_dict[member["personId"]]["frequency"]["successful"] = 0
        actor_dict[member["personId"]]["frequency"]["rotten"] = 0
      else:
        actor_dict[member["personId"]]["frequency"]["total"] += 1
        actor_dict[member["personId"]]["movies"]["all"].append(title)

      if successful:
        actor_dict[member["personId"]]["frequency"]["successful"] += 1
        actor_dict[member["personId"]]["movies"]["successfull"].append(title)
      elif rotten:
        actor_dict[member["personId"]]["frequency"]["rotten"] += 1
        actor_dict[member["personId"]]["movies"]["rotten"].append(title)
  
  return actor_dict
