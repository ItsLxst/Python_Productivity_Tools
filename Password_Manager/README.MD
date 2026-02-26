# 🎲 Yumeko Password Manager

A secure, locally stored password manager built with Python's `tkinter` module. Styled with a sleek Kakegurui (Yumeko Jabami) theme, this desktop application generates strong passwords, saves them securely, and allows you to retrieve them instantly.

## ✨ Features
* **Strong Password Generation:** Automatically creates highly secure passwords using a randomized mix of letters, numbers, and symbols.
* **Auto-Clipboard:** Generated passwords are automatically copied to your clipboard (using the `pyperclip` module) for instant pasting.
* **Data Storage:** Saves your website credentials securely in a structured, local `data.json` file.
* **Search Functionality:** Instantly retrieve forgotten passwords and emails by searching for the website name.
* **Robust Error Handling:** Employs intuitive popup message boxes to gracefully handle missing files, empty input fields, or unfound websites.

## 🚀 How to Run

1. Open your terminal or command prompt.
2. Navigate to the `Password_Manager` directory.
3. Install the required clipboard module (if you haven't already):
   ```bash
   pip install pyperclip
   ```
4. Ensure the logo.png is in the same directory as the script.
5. Run the application:
    ```bash
   python password_manager.py
    ```