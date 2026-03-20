# GeodesicOrbitSim
Numerical simulation of particle motion in curved spacetime around a black hole using geodesic equations.

##  Overview

This project focuses on simulating the motion of a particle in the gravitational field of a black hole using principles from **General Relativity**.
Instead of treating gravity as a force (Newtonian mechanics), this simulation models motion as **geodesic trajectories in curved spacetime**.
The goal is to bridge physics and computation by numerically solving the equations governing motion near a black hole.

---

##  Key Concepts

- General Relativity
- Curved Spacetime
- Geodesics
- Schwarzschild Metric
- Orbital Dynamics
- Numerical Methods

---

##  Physics Background

In General Relativity, particles follow geodesics defined by:

![Geodesic Equation](https://latex.codecogs.com/png.image?\dpi{150}\frac{d^2x^\mu}{d\tau^2}+\Gamma^\mu_{\alpha\beta}\frac{dx^\alpha}{d\tau}\frac{dx^\beta}{d\tau}=0)

Where:
- \( x^\mu \) = spacetime coordinates  
- \( \tau \) = proper time  
- \( \Gamma^\mu_{\alpha\beta} \) = Christoffel symbols (represent spacetime curvature)

---

### Schwarzschild Metric (Non-rotating Black Hole)

The Schwarzschild metric describes the spacetime geometry around a non-rotating black hole:

![Schwarzschild Metric](https://latex.codecogs.com/png.image?\dpi{150}ds^2=-(1-\frac{2GM}{r})dt^2+(1-\frac{2GM}{r})^{-1}dr^2+r^2d\Omega^2)

This metric defines how spacetime is curved and is used to compute geodesic motion in this project.

---

##  What This Simulation Does

- Computes particle trajectories near a black hole
- Visualizes orbital paths
- Demonstrates:
  - Stable orbits
  - Decaying orbits
  - Capture by event horizon

---

##  Tech Stack

- Python
- NumPy
- Matplotlib

---

##  Features

- Numerical integration of equations of motion
- Adjustable initial conditions (velocity, radius)
- Orbit visualization
- Modular code structure for future upgrades

---

##  Future Improvements

- Kerr metric (rotating black holes)
- Light ray (photon) trajectories
- Accretion disk simulation
- 3D visualization
- GPU acceleration

---

##  Motivation

This project is an attempt to understand gravity beyond classical mechanics and explore how geometry governs motion in our universe.

---

##  Project Structure

│GeodesicOrbitSim/
├── main.py # Runs the simulation
├── physics.py # Core equations (geodesics)
├── integrator.py # Numerical solver
├── visualization.py # Plotting and graphs
└── README.md


---

##  How to Run

```bash
git clone https://github.com/KrishParker11/GeodesicOrbitSim.git
cd GeodesicOrbitSim
pip install numpy matplotlib
python main.py

Contributing
Open to ideas, improvements, and discussions related to computational physics and general relativity.

  Author
  Krish 

- Matter tells spacetime how to curve.
  Spacetime tells matter how to move.

 ##  Current Progress

- Implemented Newtonian orbital simulation
- Visualized circular, elliptical, and escape trajectories
- Built using Python and matplotlib
