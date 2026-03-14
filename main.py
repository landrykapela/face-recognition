#!/usr/bin/env python
import requests
import json

API_TOKEN = "8f63f2ca3e9441508d149af9df32963e"

# This function adds a person to the database
def add_person():
    # Adding a person
    name = input("Enter name: ")
    photo = input("Enter path to image file: ").strip()
    dob = input("Enter year of birth: ")

    if photo.startswith("https://"):
        files = {"photos": photo}
    else:
        files = {"photos": open(photo, "rb")}

    response = requests.post(
        url="https://api.luxand.cloud/v2/person",
        headers={"token": API_TOKEN},
        data={"name": name, "dob": dob, "store": "1", "collections": "people"},
        files=files,
    )

    if response.status_code == 200:
        person = response.json()

        print("Added person", name, "with UUID", person)
        return person["uuid"]
    else:
        print("Can't add person", name, ":", response.text)
        return None


# This function recognizes a face in an image
def recognize_face(image_path):
    url = "https://api.luxand.cloud/photo/search/v2"
    headers = {"token": API_TOKEN}

    if image_path.startswith("https://"):
        files = {"photo": image_path}
    else:
        files = {"photo": open(image_path, "rb")}

    response = requests.post(url, headers=headers, files=files)
    result = json.loads(response.text)

    if response.status_code == 200:
        return result
    else:
        print("Can't recognize people:", response.text)
        return None


def show_menu():
    print("Welcome to Triface")
    print("1. Add a face")
    print("2. Face Search")
    print("3. Exit")

    choice = input("Select activity by entering the number: ")
    match choice:
        case "3":
          print("Sad that you had to go")
          exit()
        case "1":
          add_person()
          return
        case "2":
          image_path = input("Enter path to image file: ")
          result = recognize_face(image_path)
          print(result)
          return
        case _:
          print("Invalid choice, please try again")
          show_menu()


if __name__ == "__main__":
    show_menu()
