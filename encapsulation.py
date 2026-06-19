class YouTubeVideo:
    def __init__(self, title, views, likes=0):
        self.title = title
        self.__views = views
        self._likes = likes

    # Getter for views
    @property
    def views(self):
        return self.__views

    # Setter for views
    @views.setter
    def views(self, value):
        if value >= 0:
            self.__views = value
        else:
            print("Views cannot be negative!")

    # Getter for likes
    @property
    def likes(self):
        return self.__likes

    # Setter for likes
    @likes.setter
    def likes(self, value):
        if value >= 0:
            self.__likes = value
        else:
            print("Likes cannot be negative!")

    # Method to display video info
    def display_info(self):
        print(f"Title: {self.title}")
        print(f"Views: {self.__views}")
        print(f"Likes: {self.__likes}")


# Program Tasks
video = YouTubeVideo("Python Tutorial", 1500)

# Display the video information
video.display_info()

# Update the views to 2500
video.views = 2500

# Display the updated views
print("Updated Views:", video.views)

# Try setting views to -100
video.views = -100

# Display the final video information
video.display_info()

# Bonus
video.likes = 300
print("Updated Likes:", video.likes)
video.likes = -50
video.display_info()
