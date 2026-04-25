# Robotic Arm — PS4 Controller via Arduino

A 4-DOF robotic arm controlled in real time with a PS4 DualShock controller, using an Arduino Uno and servo motors.

## Demo

> *(Add a GIF or photo of the arm here)*

## Hardware

| Component | Details |
|---|---|
| Microcontroller | Arduino Uno |
| Servo motors | 4× SG90 / MG996R |
| Controller | PS4 DualShock 4 (USB or Bluetooth) |
| Power supply | 5 V / 2 A external (for servos) |

### Pin mapping

| Joint | Arduino Pin |
|---|---|
| Base | 9 |
| Shoulder | 10 |
| Elbow | 11 |
| Gripper | 6 |

## Software

| Library | Version |
|---|---|
| Python | ≥ 3.8 |
| pygame | ≥ 2.0 |
| pyFirmata | ≥ 1.1 |

## Setup

**1. Flash StandardFirmata onto the Arduino**

Open the Arduino IDE → *File → Examples → Firmata → StandardFirmata* → Upload.

**2. Install Python dependencies**

```bash
pip install -r requirements.txt
```

**3. Connect the PS4 controller** via USB (or pair via Bluetooth).

**4. Set the correct COM port** in `control_brat.py`:

```python
PORT = 'COM3'   # change to your port
```

**5. Run**

```bash
python control_brat.py
```

## Controls

| Input | Action |
|---|---|
| **X** button | Cycle through joints (Base → Shoulder → Elbow → Gripper) |
| D-Pad UP / RIGHT | Increase angle (+1°/step) |
| D-Pad DOWN / LEFT | Decrease angle (−1°/step) |
| Ctrl+C | Safe shutdown |

## Joint limits

| Joint | Min | Max |
|---|---|---|
| Base | 0° | 180° |
| Shoulder | 70° | 180° |
| Elbow | 100° | 180° |
| Gripper | 90° | 180° |

## Project structure

```
.
├── control_brat.py   # main script
├── requirements.txt  # Python dependencies
└── README.md
```

## License

MIT — free to use and modify.
