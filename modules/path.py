import os


def create_path(name: str):
    try:
        path = os.path.abspath(__file__ + "/../..")
        path = os.path.join(path, f"assets/{name}")
        return path
    except Exception as error:
        print(error)

        

