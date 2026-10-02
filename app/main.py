from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {
        "message": "Root API Route"
    }

#rate and comment at the song level. albums will contain a reference to songs
@app.get("/albums")
def get_albums():
    return [
        {
            "album_title": "title 1",
            "artists": ["artist 1"],
            "songs": [
                "song 1", 
                "song 2",
                "song 3"
            ],
            "rating_by_song": 0,
            "overall_rating": 0,
            "comments": ""
        },
        {
            "album_title": "title 2",
            "artists": ["artist 1"],
            "songs": [
                "song 1",
                "song 2",
                "song 3"
            ],
            "rating_by_song": 0,
            "overall_rating": 0,
            "comments": ""
        }
    ]

@app.get("/songs")
def get_songs():
    return [
        {
            "song_title": "song 1",
            "rating": 0,
            "notes": ""
        },
        {
            "song_title": "song 2",
            "rating": 0,
            "notes": ""
        }
    ]