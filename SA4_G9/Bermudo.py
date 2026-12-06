# Art Clarence G. Bermudo
class Song:
    def __init__(self, title, artist, album, genre, duration):
        self.title = title
        self.artist = artist
        self.album = album
        self.genre = genre
        self.duration = duration

    def __str__(self):
        return (f"Title: {self.title}\n"
                f"Artist: {self.artist}\n"
                f"Album: {self.album}\n"
                f"Genre: {self.genre}\n"
                f"Duration: {self.duration}")
