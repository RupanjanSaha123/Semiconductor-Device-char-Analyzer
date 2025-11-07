
# 🧠 Semiconductor Device Characteristics Analyzer

An **interactive Python application** that visualizes and analyzes the characteristics of semiconductor devices such as **Diodes, BJTs, MOSFETs, and LEDs**.
Adjust parameters, explore I–V relationships, and understand how semiconductor behavior changes — all in real time.

---

## 🚀 Project Inspiration

This project was inspired by my **B.Tech ECE syllabus**, particularly the *Electronics Devices and Circuits (EDC)* subject.
It was created to provide an **interactive and visual way** to study semiconductor device behavior through simulation instead of traditional lab setups.

---

## 🧩 Features

### 🔹 1. Device Simulation Modes

#### **Diode Mode**

* Simulates **I–V characteristics** using the Shockley diode equation
  [
  I = I_s (e^{(qV / n k T)} - 1)
  ]
* Adjustable parameters:

  * Saturation Current (Is)
  * Ideality Factor (n)
  * Temperature (T)

#### **BJT Mode**

* Visualizes **Collector Current vs. Collector–Emitter Voltage (Ic–Vce)**
* Adjustable parameters:

  * Base Current (Ib)
  * Current Gain (β)
  * Early Voltage (Va)

#### **MOSFET Mode**

* Shows both **Transfer** and **Output Characteristics**
* Adjustable parameters:

  * Threshold Voltage (Vt)
  * Transconductance (K)
  * Gate–Source Voltage (Vgs)

#### **LED Mode**

* Simulates **LED forward I–V behavior**
* Displays **light intensity vs. current** and color shift visualization

---

### 🔹 2. Real-Time Visualization

* Interactive **Matplotlib graphs** embedded in a **Tkinter GUI**
* Instant updates when sliders or inputs change
* Option to **compare multiple curves** (e.g., diode at different temperatures)

---

### 🔹 3. User Interface (Tkinter)

* Intuitive layout with:

  * **Device selection dropdown**
  * **Sliders and entry boxes** for parameter adjustment
  * **Buttons**: *Plot*, *Reset*, *Save Graph*, *Exit*
* Real-time feedback with dynamic graphs and labels

---

### 🔹 4. Additional Functionalities

* Save graphs as PNG images
* Reset all parameters easily
* Responsive window resizing
* Clean, minimalistic, and beginner-friendly UI

---

## ⚙️ Tech Stack

| Component               | Library      | Purpose                                      |
| ----------------------- | ------------ | -------------------------------------------- |
| **Frontend**            | Tkinter      | GUI for user interaction                     |
| **Backend Computation** | NumPy, SciPy | Mathematical modeling and data computation   |
| **Visualization**       | Matplotlib   | Real-time plotting of device characteristics |

---

## 📸 Screenshots 

* Diode I–V curve
 <img width="1919" height="1022" alt="Screenshot 2025-11-02 064759" src="https://github.com/user-attachments/assets/dbe6f1ae-b053-47b0-a7a7-dab9fb5ce899" />

* BJT output characteristics
* MOSFET transfer curve
* LED behavior visualization

---

## 🧪 How to Run

1. **Clone the repository**

   ```bash
   git clone https://github.com/<your-username>/Semiconductor-Device-Analyzer.git
   cd Semiconductor-Device-Analyzer
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**

   ```bash
   python main.py
   ```

---

## 🧰 Dependencies

* Python 3.x
* Tkinter
* NumPy
* SciPy
* Matplotlib

*(You can install them all at once using the `requirements.txt` file.)*

---

## 🎯 Learning Outcomes

* Visual understanding of semiconductor device characteristics.
* Practical application of electronics equations in Python.
* Integration of **GUI + scientific computation + visualization**.
* Useful for **students, researchers, and electronics hobbyists**.

---

## 📘 License

This project is released under the **MIT License** — free to use, modify, and share with proper attribution.

---

## 🙌 Acknowledgment

Project developed by **Rupanjan Saha**, inspired by concepts from the **B.Tech ECE syllabus**.
Special thanks to open-source Python libraries that made this project possible: *Tkinter, NumPy, SciPy, and Matplotlib.*

---

