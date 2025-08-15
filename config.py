import os


class User:
    """Optionally set as enviroment variables"""

    USER_DATA_DIR = os.path.expanduser("~/Desktop/chrome_profile")  # Set to your profile folder
    PROFILE_DIRECTORY = "Profile 1"  # Profile name


class Constants:
    FILE_NAME = "list_of_sources.txt"
    FILE_PATH = os.path.join(os.path.dirname(__file__), FILE_NAME)
    ELEMENT_TIMEOUT = 10  # seconds
    SOURCE_CAP = 50
