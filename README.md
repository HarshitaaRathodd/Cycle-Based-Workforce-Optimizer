# 🚀 Cycle-Based Workforce Optimizer

## 📌 Overview

The **Cycle-Based Workforce Optimizer** is a Python-based optimization tool designed to efficiently allocate machines to operators in a production line.

It minimizes workload imbalance by ensuring that no single operator is overloaded, thereby improving overall system efficiency and productivity.

---

## 🎯 Problem Statement

In manufacturing systems, machines operate with different cycle times. Assigning these machines to operators without proper planning can lead to workload imbalance, reduced efficiency, and bottlenecks.

This project solves the problem by:

* Distributing machines among operators
* Maintaining continuity (sequential assignment)
* Minimizing the maximum workload across all operators

---

## ✨ Features

* ✅ Optimal machine-to-operator allocation
* ✅ Minimizes maximum operator workload (load balancing)
* ✅ Supports constraints like max machines per operator
* ✅ User-friendly GUI (Tkinter-based)
* ✅ Excel report generation
* ✅ Capacity calculation for production analysis

---

## 🧠 How It Works

1. **Input Collection**

   * Number of machines
   * Number of operators
   * Maximum machines per operator
   * Cycle times for each machine

2. **Partition Generation**

   * Generates all valid contiguous partitions of machines

3. **Optimization**

   * Computes workload for each operator
   * Selects the assignment that minimizes the maximum workload

4. **Output Generation**

   * Machine-wise assignment
   * Operator workload summary
   * Production capacity calculation

---

## 📊 Output Details

The system generates an Excel file (`output/output.xlsx`) with:

### Sheet 1: Machine Assignment

* Machine number
* Cycle time
* Assigned operator
* Cumulative operator workload

Includes:

* **MAX** → Maximum operator workload
* **Total Capacity** → Calculated system capacity

### Sheet 2: Operator Times

* Total workload assigned to each operator

---

## 📈 Formula Used

Capacity is calculated using:

Capacity = 430 / (MAX / 60)

Where:

* MAX = Maximum operator workload (in minutes)

---

## 🛠️ Tech Stack

* **Python**
* **Tkinter** (GUI)
* **Pandas** (Data handling)
* **OpenPyXL** (Excel export)

---

## 📂 Project Structure

```
manpower-optimization/
│
├── app/
│   ├── main.py
│   ├── optimizer.py
│   └── utils.py
│
├── output/
│   └── output.xlsx
│
├── requirements.txt
├── README.md
├── .gitignore
```

---

## ▶️ How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/cycle-based-workforce-optimizer.git
cd cycle-based-workforce-optimizer
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Environment

* Windows:

```bash
venv\Scripts\activate
```

* Mac/Linux:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python app/main.py
```

---

## 🧪 Sample Input

```
Number of Machines: 6
Number of Operators: 3
Max Machines per Operator: 4
Cycle Times: 10,5,15,8,14,6
```

---

## 📌 Key Concept

> The system minimizes the **maximum workload assigned to any operator**, ensuring balanced workload distribution across the production line.

---

## 🚀 Future Improvements

* Web-based interface (Streamlit/Flask)
* Advanced optimization algorithms (DP/Greedy improvements)
* Real-time visualization dashboard
* Multi-line production support

---

## 👨‍💻 Author

Harshita Kanwar Rathod

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!
