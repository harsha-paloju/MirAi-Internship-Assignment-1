# 🚀 The Identity Echo Interface

A simple interactive web application built using **Streamlit** as part of the **MirAI School of Technology – Virtual Summer Internship 2026 (AI Builder Track)**.

## 📖 Project Overview

The Identity Echo Interface collects a user's name and message through an interactive web interface, validates the input, and displays a personalized response upon successful submission.

This project demonstrates the fundamentals of building web applications using Streamlit without writing HTML, CSS, or JavaScript.

---

## ✨ Features

- 📝 User Name Input
- 💬 Message Input
- 📤 "Transmit" button to submit data
- ❌ Error handling for missing name
- ⚠️ Warning for empty message
- ✅ Personalized success message using Python f-strings
- 🤖 Estimated AI token consumption based on message length (Advanced Challenge)

---

## 🛠️ Technologies Used

- Python 3
- Streamlit

---

## 📂 Project Structure

```
.
├── app.py
└── README.md
```

---

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/your-username/identity-echo-interface.git
```

### 2. Navigate into the project

```bash
cd identity-echo-interface
```

### 3. Install Streamlit

```bash
pip install streamlit
```

### 4. Run the application

```bash
streamlit run app.py
```

---

## 📸 Application Workflow

1. Enter your Name.
2. Enter your Message.
3. Click the **Transmit** button.
4. The application validates the inputs.
5. Displays:
   - Error if the name is empty.
   - Warning if the message is empty.
   - Success message if both fields are provided.
6. Estimates the approximate number of AI tokens consumed by the message.

---

## 💡 Advanced Challenge

This project also includes a simple **Token Cost Estimator**.

The estimated token count is calculated using:

```python
tokens = len(message) / 4
```

This approximation is based on the commonly used assumption that **1 token ≈ 4 characters** for English text.

---

## 🎯 Learning Outcomes

- Building interactive web applications using Streamlit
- Handling user input
- Conditional execution with buttons
- Input validation
- Displaying different UI messages
- Using Python f-strings
- Understanding basic AI token estimation

---

## 👨‍💻 Author

**Harsha Paloju**

B.Tech CSE (AI & ML)

GitHub: https://github.com/harsha-paloju

LinkedIn: https://www.linkedin.com/in/harsha-paloju-44388239b/

---

## 📜 Internship

**MirAI School of Technology**

**Virtual Summer Internship 2026**

**Track:** AI Builder

Assignment: **The Identity Echo Interface**
