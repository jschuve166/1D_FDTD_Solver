# 1D FDTD Solver

A personal educational project implementing a one-dimensional Finite-Difference Time-Domain (FDTD) electromagnetic solver in C++, with Python used for data plotting and visualization.

## How to run

```sh
python3 -m pip install matplotlib imageio-ffmpeg
make -C cpp plot PLOT_ARGS=--nosave  # Generate Animation only
make -C cpp plot PLOT_ARGS=--save    # Save
```

## Reference

John B. Schneider, *Understanding the Finite-Difference Time-Domain Method*, Washington State University, March 22, 2026.

- [Reference PDF](FDTD_Solver_Reference.pdf)
- [Official Website](https://eecs.wsu.edu/~schneidj/ufdtd/)

The reference textbook is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
