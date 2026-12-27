"""
Simulation of processes in an operating system
Algorithms and Data Structures, worksheet 5
Universidad del Valle de Guatemala

@author Pablo Herrera
@author Guillermo Santos
@author Jorge Andrino
"""

import simpy as sp
import random as rd
import numpy as np

# this class initializes the simulation, it sets the value of each resource
class InitializeSimulation():
    def __init__(self,env,cpu=1,memory=100,speed=3):
        self.env = env
        self.cpu = sp.Resource(env,capacity = cpu)
        self.speed = speed
        self.RAM = sp.Container(env,init=memory,capacity=memory)
        self.waiting = sp.Resource(env,capacity=1)
                
# this function creates and simulates one single process        
def OperatingSystemSimulation(env,RAM,num,process,rand):
    # A new Process is created
    print(f'Process Number: {num} in NEW')
    # the process requests a random amount of memory
    memory = rand.randint(1,10)
    instructions = rand.randint(1,10)
    start = env.now
    #once the process has memory assigned, it is ready to run
    with RAM.RAM.get(memory) as READY:
        yield READY
        print(f'Process Number: {num} is READY')
        #the process runs until it has no instructions left
        while(instructions > 0):
            with RAM.cpu.request() as RUNNING:
                yield RUNNING
                yield env.timeout(1)
                print(f'Process Number: {num} is RUNNING')
                instructions = instructions - RAM.speed

            #the CPU is free again. If there is work left, the process may need an input/output operation
            if instructions > 0:
                if rand.randint(1,2)==2:
                    with RAM.waiting.request() as WAITING:
                        yield WAITING
                        print(f'Process Number: {num} is currently Waiting')
                        yield env.timeout(1)
                print(f'Process Number: {num} is READY')

    #the process is over: it gives its memory back and its total time is recorded once
    yield RAM.RAM.put(memory)
    print(f'Process Number: {num} has been executed, current state: TERMINATED')
    process.add(env.now-start)

class Stats():
    def __init__(self,total,cpu,memory,speed,time_interval):
        
        self.times = []
        self.total = total
        
    def add(self,item):
        self.times.append(item)
        
    def show(self):
        print(f'{self.total}\t{np.mean(self.times):2f}\t{np.std(self.times):2f}')
        

def RealTimeSimulation(memory=100,total_processes = 25,cpu=1,speed=3,time_interval = 10):
    env = sp.Environment()
    stats = Stats(total_processes,cpu,memory,speed,time_interval)
    RAM = InitializeSimulation(env,cpu,memory,speed)
    rand = rd.Random(123)
    num = 0
    total = total_processes
    
    for interval in range (1,25000):
        single_process = int(rand.expovariate(1.0/interval))
        for _ in range(single_process):
            env.process(OperatingSystemSimulation(env, RAM, num, stats, rand))
            num = num+1
            print(num)
            if num == total:
                break
        if num == total:
            break
        
        x = interval*time_interval
        env.run(x)
        
    env.run(env.now + 10000000000)
    return stats

# analysis block
list1 = []
for total_processes in [25,50,100,150,200]:
    #feel free to set the parameters of the RealTimeSimulation function to work with different scenarios
    list1.append(RealTimeSimulation(total_processes = total_processes))

print("Process\tAverage\tStandard Deviation")
for process in list1:
    process.show()
