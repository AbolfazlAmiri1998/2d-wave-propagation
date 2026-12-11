# 2D Wave Propagation, Obstacles, and Interference

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.14%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![NumPy](https://img.shields.io/badge/NumPy-2.5.5-013243?logo=numpy&logoColor=white)](https://numpy.org/)

## Project Overview

This project presents a numerical study of two-dimensional wave propagation using an explicit finite-difference time-domain (FDTD) scheme.

The simulations investigate the propagation of an initial Gaussian pulse, wave interaction with an internal obstacle, interference between two coherent sources, and the numerical stability of the finite-difference scheme.

The project was developed as part of the **Sharif Summer School - Session 3 Project**, organized by the Physics Scientific Association of Sharif University of Technology.

## Physical Model

The governing equation is the two-dimensional scalar wave equation:

$$
\frac{\partial^2 u}{\partial t^2} = c^2\left( \frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2} \right)
$$

where:

- $u(x,y,t)$ is the scalar wave field.
- $c$ is the wave propagation speed.
- $x$ and \(y\) are spatial coordinates.
- $t$ is time.

For the two-source experiment, the model is extended by including an external source term:

$$
\frac{\partial^2 u}{\partial t^2} = c^2\nabla^2u + S(x,y,t)
$$

## Numerical Method

The governing equation is discretized using second-order central finite differences in space and time on a uniform Cartesian grid.

The resulting explicit update scheme advances the numerical solution in time using a five-point spatial stencil.

For a two-dimensional uniform grid, the Courant–Friedrichs–Lewy (CFL) stability condition is

$$
\left(\frac{c\Delta t}{\Delta x}\right)^2 + \left(\frac{c\Delta t}{\Delta y}\right)^2 \leq 1
$$

For a square grid, where $\Delta x=\Delta y$, this becomes

$$
\frac{c\Delta t}{\Delta x} \leq \frac{1}{\sqrt{2}}
$$

The simulations use a Courant number of 0.5 for the stable baseline configuration.

## Simulation Experiments

The notebook contains the following numerical experiments:

1. **Gaussian pulse propagation:** propagation of a localized initial disturbance in a two-dimensional domain.
2. **Obstacle interaction:** reflection, scattering, and diffraction around a rectangular internal obstacle.
3. **Two-source interference:** comparison of in-phase and opposite-phase coherent sources.
4. **Stability analysis:** comparison of stable and unstable simulations using different Courant numbers.
5. **Numerical interpretation:** discussion of numerical dispersion, grid resolution, boundary effects, and possible numerical artifacts.

## Boundary Conditions and Modeling Assumptions

The outer boundaries of the computational domain are modeled using homogeneous Dirichlet conditions:

$$
u=0
$$

These boundaries can produce reflections and should not be interpreted as perfectly absorbing boundaries.

The internal obstacle is approximated using a zero-normal-gradient condition on the wave field. The implementation uses a grid-based neighbor-replacement approach and sets the field inside the obstacle to zero.

This is an approximate numerical treatment of the obstacle boundary rather than an exact high-order boundary representation.

The model assumes a homogeneous propagation speed and does not include damping or material heterogeneity.

## Numerical Configuration

The main baseline simulation uses:

| Parameter | Value |
|---|---:|
| Grid size | $81 \times 81$ |
| Domain size | $1.0 \times 1.0$ |
| Wave speed ($c$) | 1.0 |
| Spatial step ($\Delta x=\Delta y$) | 0.0125 |
| Time step ($\Delta t$) | 0.00625 |
| Courant number | 0.5 |
| Baseline simulation time | 0.5 |

The two-source experiment uses a longer simulation interval to examine the resulting interference patterns.

## Project Structure

```text
2d-wave-propagation/
│
├── docs/               # Project documentation
├── notebooks/          # Numerical experiments and analysis
│   └── 01_wave_equation.ipynb
├── results/            # Simulation outputs and figures
├── src/                # Python source files
│   └── environment_check.py
│
├── .gitignore
├── LICENSE
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.14 or later
- NumPy 2.5.5
- Matplotlib 3.11.2
- Jupyter support in Visual Studio Code or another Jupyter environment

Install the required Python packages with:

```bash
pip install -r requirements.txt
```

## Running the Notebook

1. Clone or download this repository.
2. Install the required dependencies.
3. Open `notebooks/01_wave_equation.ipynb` in Jupyter Notebook or Visual Studio Code.
4. Select the Python environment containing the required packages.
5. Run all notebook cells from top to bottom.

## Project Status

**Numerical implementation and experiments completed.**

The notebook includes the theoretical formulation, finite-difference discretization, baseline wave propagation, obstacle interaction, two-source interference, stability experiments, visualizations, and physical interpretation of the results.

## References

1. Courant, R., Friedrichs, K., & Lewy, H. (1928). Über die partiellen Differenzengleichungen der mathematischen Physik. *Mathematische Annalen, 100*, 32–74. https://doi.org/10.1007/BF01448839

2. LeVeque, R. J. (2007). *Finite Difference Methods for Ordinary and Partial Differential Equations: Steady-State and Time-Dependent Problems*. SIAM. https://doi.org/10.1137/1.9780898717839

3. Strikwerda, J. C. (2004). *Finite Difference Schemes and Partial Differential Equations* (2nd ed.). SIAM. https://doi.org/10.1137/1.9780898717938

4. Morton, K. W., & Mayers, D. F. (2005). *Numerical Solution of Partial Differential Equations: An Introduction* (2nd ed.). Cambridge University Press.

5. Taflove, A., & Hagness, S. C. (2005). *Computational Electrodynamics: The Finite-Difference Time-Domain Method* (3rd ed.). Artech House.

6. Engquist, B., & Majda, A. (1977). Absorbing boundary conditions for numerical simulation of waves. *Mathematics of Computation, 31*(139), 629–651. https://doi.org/10.1090/S0025-5718-1977-0436612-4

7. Virieux, J. (1986). P-SV wave propagation in heterogeneous media: Velocity-stress finite-difference method. *Geophysics, 51*(4), 889–901. https://doi.org/10.1190/1.1442147

8. Langtangen, H. P. (2016). *Finite Difference Methods for Wave Motion*. University of Oslo. http://hplgit.github.io/INF5620/doc/pub/H14/wave/pdf/main_wave-4print-A4-2up.pdf

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.
