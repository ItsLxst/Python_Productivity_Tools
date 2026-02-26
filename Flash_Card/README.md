# 🗂️ Language Learning Flash Cards

A smart, interactive flashcard desktop application built to help you memorize vocabulary efficiently. Powered by Python's `tkinter` for the graphical interface and the `pandas` library for data management, this app ensures you only study the words you don't know yet.

## ✨ Features
* **Automated Card Flipping:** Displays a word in French, waits for 3 seconds, and automatically flips the card to reveal the English translation.
* **Smart Progress Tracking:** Click the ✅ (Right) button if you know the word, and it will be permanently removed from your study list. Click the ❌ (Wrong) button to keep it in rotation.
* **Data Persistence:** Automatically generates and updates a `words_to_learn.csv` file. The app remembers your progress even after you close it!
* **Clean & Intuitive UI:** Uses custom images for flashcards and buttons, providing a distraction-free and visually pleasing study environment.

## 🚀 How to Run

1. Open your terminal or command prompt.
2. Navigate to the `Flash_Card` directory.
3. Install the required `pandas` module (if you haven't already):
   ```bash
   pip install pandas
   ```
4. Important: Ensure the data and images folders are in the same directory as the script.
5. Run the application:
    ```bash
   python main.py
   ```