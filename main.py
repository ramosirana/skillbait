from pyscript import document
#the dictionaries themselves
info = {
    "Glee Club": {
        "Description": "Sing in a choir alongside other students",
        "Meeting": "Monday & Friday, 3:00-4:30 PM",
        "Location": "JHS Music Room, Room 316",
        "Moderator": "Sir Martin",
        "Members": 29,
    },
    "Marching Band": {
        "Description": "Play Instruments with other students and perform with said students.",
        "Meeting": "Monday & Friday, 3:00-4:30 PM",
        "Location": "Band Room",
        "Moderator": "Sir Alumno",
        "Members": 41,
    },
    "Math Club": {
        "Description": "Solve mathematical equations with other interested students.",
        "Meeting": "Every Monday, 2:30-4:30 PM",
        "Location": "Room 404",
        "Moderator": "Sir Gabuya",
        "Members": 16,
    },
    "Comm. Arts Club": {
        "Description": "Write poetry and journal special events with other students.",
        "Meeting": "Monday & Friday, 3:00-4:30 PM",
        "Location": "Room 305",
        "Moderator": "Sir Blancaflor",
        "Members": 67,
    },
}

def receipt(event=None):
    selection = document.getElementById('clubs').value #takes the tag from the html file and gets its value
    infoget = info.get(selection) #looks at the selected club from the dictionary

    if infoget:
        receipt = f"""
            <h2>{selection}</h2>
            <p>Overview: {infoget['Description']}</p>
            <p>Meetings: {infoget['Meeting']}</p>
            <p>Room: {infoget['Location']}</p>
            <p>Moderator: {infoget['Moderator']}</p>
            <p>Members: {infoget['Members']}</p>
        """
       #gets the descriptions of the club infos
    else:
        receipt = f"<p>No information found for &quot;{selection}&quot;.</p>"

document.getElementById('result').innerHTML = receipt #shows the physical form of the dictionaries as shown above