# 💳 ATM Management System (Python + MySQL)

A simple command-line **ATM system** built using **Python**, **MySQL**, and **Tabulate**.  
This project allows users to:

✔ Sign Up  
✔ Sign In  
✔ Deposit Money  
✔ Withdraw Money  
✔ Check Balance  

It demonstrates **database connectivity**, **CRUD operations**, **login system**, and **basic banking operations**.

---

## 🚀 Features

### 🔐 User Authentication
- New users can **sign up** by creating a username & PIN.
- Existing users can **sign in** using saved credentials.

### 💰 Deposit Money
- Adds money to the user's account.
- Automatically creates a balance row if not present.

### 🏧 Withdraw Money
- Withdraws money only if the balance is sufficient.
- Prevents negative balance.

### 🧾 Check Balance
- Displays total available balance in a clean table using `tabulate`.

### 🗄 MySQL Database Integration
- Stores:
  - User login credentials
  - User account balance

---

## 🛠️ Technologies Used

| Technology | Purpose |
|-----------|---------|
| **Python** | Application logic |
| **MySQL** | Database storage |
| **Tabulate** | Formatting tables |
| **PwInput** | Secure password input |

---

## 📂 Database Tables

### **1. signup_user_data**
Stores user login info.

| Column | Type |
|--------|------|
| user_name | VARCHAR(50) |
| user_id | INT |

### **2. deposit**
Stores user wallet balance.

| Column | Type |
|--------|------|
| user_name | VARCHAR(255) |
| depo_amount | INT DEFAULT 0 |

---

## 📌 How to Run the Project

### **1️⃣ Install Required Libraries**
```bash
pip install mysql-connector-python tabulate pwinput
