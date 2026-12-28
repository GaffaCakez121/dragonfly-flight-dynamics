from pathlib import Path
import csv, hashlib, subprocess, sys
import numpy as np
root=Path(__file__).resolve().parent
src=root
def read(name):
    return np.loadtxt(src/name,delimiter=',',skiprows=1)
def check_mav():
    a=read('flight.csv')
    assert a.shape==(3000,8) and np.allclose(np.diff(a[:,0]),10)
    print('Dragonfly manual run peak absolute total body-Z force (N)',abs(a[:,4:].sum(1)).max())

if __name__=='__main__':
    check_mav()
