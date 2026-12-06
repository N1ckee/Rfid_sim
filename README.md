# RFID Anti-Collision Simulation

A Python-based simulation comparing two RFID anti-collision algorithms: **Fixed Framed Slotted ALOHA (FSA)** and **Dynamic Framed Slotted ALOHA (DFSA)**.

The project investigates how the number of RFID tags and the initial frame size affect identification efficiency and collisions.

## Algorithms

- **FSA:** Uses a fixed number of time slots per frame.
- **DFSA:** Dynamically adjusts the frame size using Schoute's collision-based estimation method.

## Usage

Requires Python 3.

Run the simulation experiments:

```bash
python experiments.py
```

The experiments generate a CSV file containing the simulation results, including:

- Identification efficiency
- Successful identifications
- Collision and empty slots
- Total frames and slots

## Limitations

The simulation assumes ideal communication conditions without interference or transmission errors. Some experiments may terminate before all tags are identified due to the maximum attempt limit.
