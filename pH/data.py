import matplotlib.pyplot as plt
import sys
from math import *
from numpy import mean
import numpy as np

fname="complete dataset.csv"

def read_data(fname):
    f=open(fname, "r")
    x=f.read().split("\n")[1:]
    print(x[0:10])
    f.close()
    data={
        "0.2": [[],[]],
        "0.4": [[],[]],
        "0.8": [[],[]],
        "1.6": [[],[]],
    }
    n=0
    for l in x:
        #print(l)
        
        for i in range(4):
            for a in range(2):
                b=l.split(";")
                try:
                    data[str(0.1*(2**(i+1)))][a].append(float(b[2*(i+1)+a-1].replace(",", ".")))
                except Exception as e:
                    print(i, a, n, repr(e))
                    pass
        n+=1
    return data
def joinData(data):
    data2={
        "t":   [],
        "0.2": [],
        "0.4": [],
        "0.8": [],
        "1.6": []
        }
    a=[0.2,0.4,0.8,1.6]
    t=0
    lens=[]
    for i in a:
        lens.append(len(data[str(i)][0]))
    for i in range(max(lens)):
        data2["t"].append(t)
        for x in data.keys():
            try:
                data2[x].append(float(mean([data[x][0][i], data[x][1][i]])))
            except Exception as e:
                print(e)
                data2[x].append(data2[x][-1])
        t += 0.25
    print(data2)
    return data2

def plot2D(data):
    for k in data.keys():
        if k!="t":
            plt.plot(data["t"], data[k], label=k)
    leg=plt.legend()
    plt.show()

def plot3D(data):
    
    x=data["t"]
    y=[0.2,0.4,0.8,1.6]
    z=np.array([data["0.2"], data["0.4"], data["0.8"], data["1.6"]])
    X,Y=np.meshgrid(x,y)
    fig,ax = plt.subplots(subplot_kw={"projection": "3d"})
    surf = ax.plot_surface(X, Y, z, cmap='viridis', edgecolor='black')
    fig.colorbar(surf, ax=ax, shrink=0.5, label='Z-waarde')
    ax.set_xlabel("t (uur)")
    ax.set_ylabel("hoeveelheid toegevoegd bicarbonaat(g/l)")
    ax.set_zlabel("pH")
    plt.savefig("fig1.svg")
    plt.show()
a = read_data(fname)
b=joinData(a)
plot3D(b)

