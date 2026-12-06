# 1D FDTD Solver

A personal educational project implementing a one-dimensional Finite-Difference Time-Domain (FDTD) electromagnetic solver in C++, with Python used for data plotting and visualization.

## How to run

```sh
make -C cpp run      # Run the solver
make -C cpp preview  # Run the solver, Open the live animation
make -C cpp save     # Run the solver, Save plot_outputs/efield_animation.mp4
```

## Reference

John B. Schneider, *Understanding the Finite-Difference Time-Domain Method*, Washington State University, March 22, 2026.

- [Reference PDF](FDTD_Solver_Reference.pdf)
- [Official Website](https://eecs.wsu.edu/~schneidj/ufdtd/)

The reference textbook is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
