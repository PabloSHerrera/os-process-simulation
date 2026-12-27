# Operating System Process Simulation

A discrete-event simulation of how an operating system runs several processes at the same time, when they have to share one CPU and a limited amount of memory. Built with Python and SimPy.

## How it works

1. **New:** processes arrive at random times and ask for a random amount of memory.
2. **Ready:** once a process has its memory, it waits for the CPU.
3. **Running:** the CPU executes a few instructions of the process at a time.
4. **Waiting:** a process may have to wait for an input/output operation before going back to ready.
5. **Terminated:** the process finishes and gives its memory back.

The simulation runs with 25, 50, 100, 150 and 200 processes, and measures how long each one takes from arrival to finish. A fixed random seed makes the results reproducible.

## Results

With the default settings, the more processes there are, the longer each one waits:

| Processes | Average time | Standard deviation |
|---|---|---|
| 25 | 16.0 | 10.4 |
| 50 | 31.1 | 19.5 |
| 100 | 63.1 | 39.3 |
| 150 | 95.2 | 56.7 |
| 200 | 124.2 | 71.0 |

## Try other scenarios

The parameters of `RealTimeSimulation` can be changed to see how the system reacts:

| Parameter | Meaning | Default |
|---|---|---|
| `memory` | Memory available | 100 |
| `cpu` | Number of CPUs | 1 |
| `speed` | Instructions executed per turn | 3 |
| `time_interval` | Time between arrivals | 10 |

## How to run

```bash
git clone https://github.com/PabloSHerrera/os-process-simulation.git
cd os-process-simulation
pip install -r requirements.txt
python os_simulation.py
```

## Authors

Developed in 2022 by Pablo Herrera, Guillermo Santos and Jorge Andrino for the Algorithms and Data Structures course at Universidad del Valle de Guatemala.
