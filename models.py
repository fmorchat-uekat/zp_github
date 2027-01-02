class Movie:
    def __init__(self, movieId, title, genres):
        self.movieId = int(movieId)
        self.title = title
        self.genres = genres


class Link:
    def __init__(self, movieId, imdbId, tmdbId):
        self.movieId = int(movieId)
        self.imdbId = imdbId
        self.tmdbId = int(tmdbId) if tmdbId else None


class Rating:
    def __init__(self, userId, movieId, rating, timestamp):
        self.userId = int(userId)
        self.movieId = int(movieId)
        self.rating = float(rating)
        self.timestamp = int(timestamp)


class Tag:
    def __init__(self, userId, movieId, tag, timestamp):
        self.userId = int(userId)
        self.movieId = int(movieId)
        self.tag = tag
        self.timestamp = int(timestamp)
