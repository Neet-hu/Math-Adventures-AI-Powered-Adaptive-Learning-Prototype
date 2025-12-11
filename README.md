# Math Adventures — AI-Powered Adaptive Learning Prototype

An AI-powered adaptive math learning prototype designed for children ages 5–10.  
The system dynamically adjusts puzzle difficulty based on user performance using a simple and explainable rule-based adaptive engine.

This project was built as part of an Adaptive Learning assignment.

---

## 🚀 Features

### ✔ Adaptive Difficulty  
- Easy, Medium, Hard levels  
- Difficulty increases when students perform well  
- Difficulty decreases when students struggle  
- Keeps the learner in their optimal challenge zone  

### ✔ Puzzle Generator  
- Generates dynamic math problems  
- Supports addition, subtraction, multiplication, division  
- Difficulty-based number ranges + operations  

### ✔ Performance Tracking  
- Logs correctness  
- Records time taken to answer  
- Tracks difficulty transitions  
- Computes session accuracy + average time  

### ✔ Final Summary Report  
Includes:
- Accuracy %
- Average response time
- Difficulty trend
- Next recommended difficulty level  

---

## 📁 Project Structure

math-adventures-adaptive-learning/
├─ README.md
├─ requirements.txt
└─ src/
├─ main.py
├─ puzzle_generator.py
├─ tracker.py
└─ adaptive_engine.py
## ▶️ How to Run

### 1. Navigate into the project folder:
```sh
cd math-adventures-adaptive-learning/src

 Run the main script:
sh
Copy code
python main.py
Optional: Create virtual environment
python -m venv venv
venv\Scripts\activate  
source venv/bin/activate
