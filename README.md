# Real-Time Face Recognition Attendance System

<p align="center">
  <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV"/>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Firebase-FFCA28?style=for-the-badge&logo=firebase&logoColor=black" alt="Firebase"/>
</p>

---

### 📄 Project Description
This project is a real-time facial recognition system for automated attendance tracking. It was developed using **CVZone** and **OpenCV** for robust face detection and recognition from a live video stream. The system is integrated with **Firebase** for backend data storage and real-time synchronization, providing an accurate and efficient attendance management solution with minimal human intervention.

---

### ✨ Key Features
- **Real-Time Detection:** Identifies and recognizes faces instantly from a webcam feed.
- **Automated Attendance:** Automatically marks attendance and records the time upon successful recognition.
- **Firebase Integration:** All user data and attendance logs are stored and managed in a Firebase Realtime Database.
- **Dynamic Encoding:** Easily add new users by placing their images in a folder and running the encoding script.
- **Data Persistence:** Uses pickle files to store face encodings efficiently.

---

### 🛠️ Setup & Installation

Follow these steps to get the project running on your local machine.

1.  **Clone the Repository**
    ```sh
    git clone https://github.com/YOUR_USERNAME/face-attendance-system.git
    cd face-attendance-system
    ```

2.  **Create and Activate a Virtual Environment**
    ```sh
    # For Windows
    python -m venv venv
    .\venv\Scripts\activate

    # For macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Dependencies**
    Install all the required libraries from the `requirements.txt` file.
    ```sh
    pip install -r requirements.txt
    ```

4.  **Set Up Firebase**
    - Create a new project on the [Firebase Console](https://firebase.google.com/).
    - From your project's dashboard, select **Realtime Database** and create a new database. Start in **test mode** for easy setup.
    - Go to **Project settings** (click the ⚙️ icon) > **Service accounts**.
    - Click **"Generate new private key"** to download your service account JSON file.
    - **IMPORTANT:** Rename this downloaded file to `serviceAccountKey.json` and place it in the root folder of this project. The `.gitignore` file is already configured to keep this file secure and private.

---

### 🚀 How to Run the System

1.  **Add User Images**
    Place the image files (e.g., `elon_musk.jpg`, `bill_gates.png`) of the individuals you want to enroll into an `images` folder.

2.  **Generate Face Encodings**
    Run the `EncodeGenerator.py` script. This will process all the images in the `ressources` folder and create a file named `EncoderFile.p` containing the facial encodings.
    ```sh
    python EncodeGenerator.py
    ```

3.  **Launch the Application**
    Run the main script to start the webcam and begin tracking attendance.
    ```sh
    python main.py
    ```
The system will now be running, ready to detect faces and mark attendance in real-time.