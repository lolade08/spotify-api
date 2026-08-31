import base64
import json
import requests

# 1. Credentials (Replace with your Spotify Developer App credentials)
CLIENT_ID = "31c942f5b3824c0485ffdbe6c7778c67"
CLIENT_SECRET = "b54c7666f4ea415f9de32fbb92580d3c"


def get_spotify_token(client_id, client_secret):
  auth_str = f"{client_id}:{client_secret}"
  b64_auth_str = base64.b64encode(auth_str.encode()).decode()

  url = "https://accounts.spotify.com/api/token"
  headers = {
      "Authorization": f"Basic {b64_auth_str}",
      "Content-Type": "application/x-www-form-urlencoded",
  }
  data = {"grant_type": "client_credentials"}

  response = requests.post(url, headers=headers, data=data)
  return response.json().get("access_token")


def get_top_artists_and_tracks(token):
  headers = {"Authorization": f"Bearer {token}"}

  # Using Spotify Search or predefined top artist IDs (e.g., searching a general query or playlist)
  # For demonstration, we'll search for top global genres/artists or look up specific popular artist IDs.
  # Here are sample IDs for popular artists: The Weeknd, Taylor Swift, Drake, etc.
  artist_ids = [
      "1Xyo4u8uXC1ZmMpatF05PJ",  # The Weeknd
      "06HL4z0CvFAxyc27GXpf02",  # Taylor Swift
      "3TVXtAsR1Inumwj472S9r4",  # Drake
      "6eUKZXaKkcviH0Ku9w2n3V",  # Ed Sheeran
      "0du5cEVh5yTK9QJze8zA0C",  # Bruno Mars
      "66CXWjxzNUsdJxJ2JdwvnR",  # Ariana Grande
      "7dGJo4pcD2V6oG8kP0tJRR",  # Eminem
      "0C0XlULifJtAgn6ZNCW2eu",  # Killers / Sample ID
      "4gzpq5DPGxSnKTe4SA8HAU",  # Coldplay
      "246dkjvS1zLTtiykXe5h60",  # Post Malone
  ]

  top_data = []

  for artist_id in artist_ids[:10]:
    # Get artist details
    artist_url = f"https://api.spotify.com/v1/artists/{artist_id}"
    artist_res = requests.get(artist_url, headers=headers).json()

    # Get artist's top tracks (up to 10 songs)
    tracks_url = (
        f"https://api.spotify.com/v1/artists/{artist_id}/top-tracks?market=US"
    )
    tracks_res = requests.get(tracks_url, headers=headers).json()

    songs = [
        {"song_name": track["name"], "album": track["album"]["name"]}
        for track in tracks_res.get("tracks", [])[:10]
    ]

    top_data.append({
        "artist_name": artist_res.get("name"),
        "genres": artist_res.get("genres"),
        "popularity": artist_res.get("popularity"),
        "top_songs": songs,
    })

  return top_data


# Execution
token = get_spotify_token(CLIENT_ID, CLIENT_SECRET)
if token:
  result_json = json.dumps(get_top_artists_and_tracks(token), indent=4)
  print(result_json)
else:
  print("Failed to authenticate with Spotify API.")