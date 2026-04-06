# IMU Orientation Solver

CLI tool to determine IMU board orientation based on observed motion responses.

## Features

- CLI input
- Supports:
  - Nose Down
  - Roll Right
  - Upside Down
- Computes correct board-to-body mapping

## How it works
The solver:
1. Generates all valid axis mappings (24 rotations)
2. Simulates expected IMU responses
3. Compares against user observations
4. Selects best matching orientation

## Usage

```bash
python3 main.py