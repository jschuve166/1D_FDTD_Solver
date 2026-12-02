#include <iostream>
#include <fstream>
#include <iomanip>
#include <filesystem>
#include "main.hpp"
#include <stdio.h>
#include <math.h>

#define SIZE 200
void printMessage()
{
    std::cout << "Hello, C++ is working!" << std::endl;
}

int main()
{
    double ez[SIZE] = {}, hy[SIZE] = {}, imp0=377.0; // Start both fields at zero.
    int qTime, maxTime = 1600, mm; // Show several trips across the cavity.
    const double pi = acos(-1.0);
    const int resonanceMultiplier = 9; // PEC/PMC resonances use odd multipliers.
    const double sourcePeriod = 4.0 * (SIZE - 0.5) / resonanceMultiplier;

    // Find the python folder when running from either the project root or cpp.
    std::filesystem::path csvPath = "python/efield.csv";
    if (!std::filesystem::is_directory("python")) {
        csvPath = "../python/efield.csv";
    }
    std::ofstream fieldOutput(csvPath); // Replace the CSV on each run.
    if (!fieldOutput) {
        std::cerr << "Could not open " << csvPath.string() << " for writing.\n";
        return 1;
    }
    fieldOutput << "time_step,grid_index,efield\n";
    fieldOutput << std::setprecision(17); // Keep enough digits to preserve double values.

    // Start a time stepping loop
    for (qTime=0; qTime < maxTime; qTime++) {

        // Update the interior magnetic field; the last node is the PMC boundary.
        for (mm=0; mm < SIZE-1; mm++) {
            hy[mm] = hy[mm] + (ez[mm+1] - ez[mm]) / imp0;
        }

        // Right-side PMC (Schneider, section 3.6): tangential H must be zero.
        // The electric field reflects without inversion at this boundary.
        hy[SIZE-1] = 0.0;

        // Update the electric field, including the node next to the PMC.
        for (mm=1; mm < SIZE; mm++) {
            ez[mm] = ez[mm] + (hy[mm] - hy[mm-1]) * imp0;
        }

        // Left-side PEC: ez[0] stays zero because it is never updated.
        // Drive the fifth PEC/PMC mode: nine times the fundamental frequency.
        // Period ~88.67 steps at Courant number 1; reflections build a standing wave.
        ez[0] += sin(2.0 * pi * qTime / sourcePeriod);
        // Save the electric field at each grid point for this time step.
        for (mm=0; mm < SIZE; mm++) {
            fieldOutput << qTime << ',' << mm << ',' << ez[mm] << '\n';
        }
    }
    printMessage();
    return 0;
}
