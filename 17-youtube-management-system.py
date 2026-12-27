
import json
def load_videos():
    try:
        with open("videos.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_videos(videos):
    with open("videos.json", "w") as file:
        json.dump(videos, file, indent=4)

def add_video():
    videos = load_videos()
    title = input("Enter video title: ")
    description = input("Enter video description: ")
    video = {"title": title, "description": description}
    videos.append(video)
    save_videos(videos)

def view_videos():
    videos = load_videos()
    if not videos:
        print("No videos found.")
        return
    for index, video in enumerate(videos, start=1):
        print(f"{index}. Title: {video['title']}, Description: {video['description']}")

def update_video():
    videos = load_videos()

    if not videos:
        print("No Videos found.")
        return

    try:
        index = int(input("Enter the video number to update: ")) - 1
        if 0 <= index < len(videos):
            title = input("Enter new video title: ")
            description = input("Enter new video description: ")
            videos[index] = {"title": title, "description": description}
            save_videos(videos)
        else:
            print("Invalid video number.")
    except ValueError:
        print("Invalid input. Please enter a valid number.")

def delete_video():
    videos = load_videos()

    if not videos:
        print("No videos found.")
        return

    try:
        index = int(input("Enter the video number to delete: ")) - 1
        if 0 <= index < len(videos):
            del videos[index]
            save_videos(videos)
            print("Video deleted successfully.")
        else:
            print("Invalid video number.")
    except ValueError:
        print("Invalid input. Please enter a valid number.")
def main():
    while True:
        print("Welcome to the Youtube Management System:)")
        print("#" * 50)
        print("1. Add a new video")
        print("2. View all videos")
        print("3. Update video details")
        print("4. Delete a video")
        print("5. Exit")

        choice = int(input("Enter your choice (1-5): "))

        match choice:
            case 1:
                add_video()
            case 2:
                view_videos()
            case 3:
                update_video()
            case 4:
                delete_video()
            case 5:
                print("Exiting the program. Goodbye!")
                break
            case _:
                print("Invalid choice. Please try again.")





if __name__ == "__main__":
    main()