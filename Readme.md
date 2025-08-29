# 🏗️ OOP Assignment in Python

This project demonstrates **Object-Oriented Programming (OOP)** concepts in Python, including **classes, constructors, inheritance, encapsulation, and polymorphism**.

It contains two main activities:

---

## Assignment 1: Design Your Own Class

We designed a **Smartphone** class that inherits from a **Device** parent class.

### Key Features:

- **Attributes**: brand, model, OS, storage
- **Constructor (`__init__`)**: Initializes each object with unique values
- **Encapsulation**:
  - `_protected` and `__private` attributes
  - Getter & setter methods to safely access and modify data
- **Inheritance**: Smartphone inherits from Device
- **Polymorphism**: Smartphone redefines the `use()` method for custom behavior

**Example Output:**
Apple iPhone 15
Storage: 256GB
✅ Upgraded to 512GB
Using Apple iPhone 15 with iOS OS

## Activity 2: Polymorphism Challenge

We created a base class **Vehicle** and subclasses (**Car, Plane, Boat**) that each implement the same method `move()` differently.

### Example Output:

🚗 Driving on the road
✈️ Flying in the sky
⛵ Sailing on water

This demonstrates **polymorphism** — the same method name behaves differently depending on the object.

---

## Project Structure

.
├── activity1.py
├── activity2.py
└── README.md

## How to Run

1. Make sure you have **Python 3.x** installed.
2. Clone this repository or download the files.
3. Run the files in your terminal or IDE:
   ```bash
   python activity1.py
   python activity2.py
   🎯 Learning Objectives
   Understand how to design classes in Python
   ```

Apply constructors (**init**)

Practice inheritance and encapsulation

Implement polymorphism with multiple subclasses

Strengthen real-world OOP skills in Python
