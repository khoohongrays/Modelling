import numpy as np
import matplotlib.pyplot as plt
import random
dt = 0.002
T = 0
class Particle:
    def __init__(self,x,y,z,v_x,v_y,v_z,r=1.5,m=4.8*10**-26):
        self.pos = np.array([x,y,z], dtype=float)
        self.vel = np.array([v_x,v_y,v_z], dtype=float)
        self.radius = r
        self.mass = m
    def pos_new(self,dt):
        self.pos += self.vel * dt
particles = []
for i in range (0, 200 ):
    pos = np.random.uniform(-18, 18, size = 3)
    vel = np.random.uniform(150, 400, size = 3)
    n = random.randint(1,2)
    m = random.randint(1,2)
    l = random.randint(1,2)
    vel[0]*(-1)**n
    vel[1]*(-1)**m
    vel[2]*(-1)**l
    particles.append(Particle(*pos,*vel))
while T < 1:
    for p in particles:
        p.pos_new(dt)
    for i in range(len(particles)):
        p1 = particles[i]
        if p1.pos[0] + p1.radius > 20 or p1.pos[0] - p1.radius < -20:
            p1.vel[0] = -1*p1.vel[0]
        if p1.pos[1] + p1.radius > 20 or p1.pos[1] - p1.radius < -20:
            p1.vel[1] = -1*p1.vel[1]
        if p1.pos[2] + p1.radius > 20 or p1.pos[2] - p1.radius < -20:
            p1.vel[2] = -1*p1.vel[2]
        for j in range(i+1, len(particles)):
            p2 = particles[j]
            diff = p2.pos - p1.pos
            dist_sq = np.dot(diff,diff)
            if dist_sq < (p2.radius*2)**2 and np.dot(p2.vel-p1.vel,p2.pos-p1.pos)<0:
                del_v = ((np.dot(p2.vel-p1.vel,p2.pos-p1.pos)/dist_sq)*(p2.pos-p1.pos))
                p1.vel += del_v
                p2.vel -= del_v
    T += dt
speeds = []
for i in range(len(particles)):
    p = particles[i]
    speeds.append(np.linalg.norm(p.vel))
speeds = np.array(speeds)
a = np.mean(speeds**2)/3
tem = (a * 4.8*10**-26) / (1.38*10**-23)
v = np.linspace(0,max(speeds),200)
f_v = (np.sqrt(2/np.pi))*((v**2)/(a**1.5))*np.exp(-(v**2)/(2*a))

plt.hist(speeds, bins=15, density=True, edgecolor="black", label="Simulated Speed Distribution")
plt.plot(v, f_v, "r-", linewidth=2, label="Standard Boltzmann Distribution Curve")
plt.legend()
plt.xlabel("Speed")
plt.ylabel("Probability Density")
plt.title("3D Gas Speed Distribution")
plt.show()
print(f"Temperature of sample = {tem:.2f}K")