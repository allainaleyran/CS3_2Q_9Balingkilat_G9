# Allaina Maxene C. Leyran

from Bermudo import Song
from Fetalvero import Playlist

playlist = Playlist("My Spotify Playlist")

print(r"""
     ███████╗██████╗  ██████╗ ████████╗██╗███████╗██╗   ██╗
     ██╔════╝██╔══██╗██╔═══██╗╚══██╔══╝██║╚══██╔╝╚██╗ ██╔╝
     ███████╗██████╔╝██║   ██║   ██║   ██║   ██║   ╚████╔╝
     ╚════██║██╔═══╝ ██║   ██║   ██║   ██║   ██║    ╚██╔╝
     ███████║██║     ╚██████╔╝   ██║   ██║   ██║     ██║
     ╚══════╝╚═╝      ╚═════╝    ╚═╝   ╚═╝   ╚═╝     ╚═╝
""")

print("==============================================")
print("             WELCOME TO SPOTIFY")
print("==============================================")

while True:
    print("\n--------------- MAIN MENU ----------------")
    print("[1] Add Song")
    print("[2] Get Song by Title")
    print("[3] Get All Songs")
    print("[4] Remove Song by Title")
    print("[5] Count Songs")
    print("[6] Exit")
    print("-------------------------------------------")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        print("\n ADD A SONG")

        title = input("Title: ").strip()
        artist = input("Artist: ").strip()
        album = input("Album: ").strip()
        genre = input("Genre: ").strip()

        try:
            duration = int(input("Duration (in seconds): "))

            if duration <= 0:
                print("Duration must be greater than zero.")
                continue

        except ValueError:
            print("Invalid duration. Please enter a number.")
            continue

        song = Song(title, artist, album, genre, duration)
        playlist.add(song)

        print("Song added successfully!")

    elif choice == "2":
        print("\n SEARCH SONG BY TITLE")

        title = input("Enter song title: ").strip()
        song = playlist.getBy(title)

        if song is not None:
            print("\n Song found:")
            print(song)
        else:
            print("Song not found.")

    elif choice == "3":
        print("\n ALL SONGS")

        songs = playlist.getAll()

        if len(songs) == 0:
            print("Your playlist is empty.")
        else:
            for number, song in enumerate(songs, start=1):
                print(f"\n Song #{number}")
                print(song)

    elif choice == "4":
        print("\n REMOVE SONG BY TITLE")

        title = input("Enter song title to remove: ").strip()
        removed = playlist.removeBy(title)

        if removed:
            print("Song removed successfully!")
        else:
            print("Song not found.")

    elif choice == "5":
        print("\n TOTAL SONGS")
        print("Number of songs:", playlist.count())

    elif choice == "6":
        print("Thank you for using Spotify!")
        break

    else:
        print("Invalid choice. Please select from 1 to 6.")
