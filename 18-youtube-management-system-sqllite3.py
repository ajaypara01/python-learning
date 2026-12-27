import sqlite3

connection = sqlite3.connect('youtube_management.db')

cursor = connection.cursor()

cursor.execute('''

CREATE TABLE IF NOT EXISTS videos (
id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT NOT NULL,
description TEXT NOT NULL
)''' )

def add_video():
    title  = input("Enter video title: ")
    description = input("Enter video description: ")

    cursor.execute("INSERT INTO videos (title, description) VALUES (?, ?)", (title, description))
    connection.commit()

def view_videos():
    cursor.execute("SELECT * FROM videos")
    videos = cursor.fetchall()
    for video in videos:
        print(f"ID: {video[0]}, Title: {video[1]}, Description: {video[2]}")

def update_video():
    video_id = input("Enter the video ID to update: ")
    title = input("Enter new video title: ")
    description = input("Enter new video description: ")

    cursor.execute("UPDATE videos SET title = ?, description = ? WHERE id = ?", (title, description, video_id))
    connection.commit()

def delete_video():
    video_id = input("Enter the video ID to delete: ")

    cursor.execute("DELETE FROM videos WHERE id = ?", (video_id,))
    connection.commit()

def main():
    while True:
        print("\nYouTube Management System")
        print("1. Add Video")
        print("2. View Videos")
        print("3. Update Video")
        print("4. Delete Video")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_video()
        elif choice == "2":
            view_videos()
        elif choice == "3":
            update_video()
        elif choice == "4":
            delete_video()
        elif choice == "5":
            break
        else:
            print("Invalid choice. Please try again.")

    connection.close()
if __name__ == "__main__":
    main()
