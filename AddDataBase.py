import firebase_admin
from firebase_admin import credentials
import cryptography.exceptions
from firebase_admin import db

cred = credentials.Certificate("faceattendance-d310f-firebase-adminsdk-fbsvc-350dfb6fdc.json")
firebase_admin.initialize_app(cred,{'databaseURL':"https://faceattendance-d310f-default-rtdb.firebaseio.com/"})
ref=db.reference('Students')
data={
    "321654":
        {
            "name":"Amine Bouanani",
            "major":"Data Science",
            "starting_year":2020,
            "totalattendance":6,
            "year":5,
            "last_attendance_time":"2024-12-11 10:55:05",
            "standing":"G"
        },
    "852741":
        {
            "name":"Hamza",
            "major":"Cyber Securité",
            "starting_year":2018,
            "totalattendance":8,
            "year":2,
            "last_attendance_time":"2024-12-11 10:55:05",
            "standing":"G"
        },
    "963852":
        {
            "name":"Elon Musk",
            "major":"Physics",
            "starting_year":2017,
            "totalattendance":2,
            "year":4,
            "last_attendance_time":"2024-12-11 10:55:05",
            "standing":"G"
        }
}
for key, value in data.items():
    ref.child(key).set(value)