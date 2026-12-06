# Henriah Angela R. Fetalvero
class Playlist:
    def __init__(self, name="My Playlist"):
        self.name = name
        self.songs = []

    def add(self, song):
        """Add a Song object to the playlist."""
        self.songs.append(song)

    def getBy(self, title):
        """Return the first Song matching the given title (case-insensitive), or None."""
        target = title.strip().lower()
        for song in self.songs:
            if song.title.strip().lower() == target:
                return song
        return None

    def getAll(self):
        """Return all Song objects in the playlist."""
        return self.songs

    def removeBy(self, title):
        """Remove song(s) matching the given title. Return True if removed, else False."""
        target = title.strip().lower()
        original_count = len(self.songs)
        self.songs = [
            song for song in self.songs if song.title.strip().lower() != target
        ]
        return len(self.songs) < original_count

    def count(self):
        """Return the total number of songs in the playlist."""
        return len(self.songs)
