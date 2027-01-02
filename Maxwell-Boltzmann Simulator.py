import numpy as np
import matplotlib.pyplot as plt
dt = 0.01
T = 0
class Particle:
    def __init__(self,x,y,z,v_x,v_y,v_z,r=0.3,m=1):
        self.pos = np.array([x,y,z], dtype=float)
        self.vel = np.array([v_x,v_y,v_z], dtype=float)
        self.radius = r
        self.mass = m
    def pos_new(self,dt):
        self.pos += self.vel * dt
particles = []
for i in range (1, 101):
    pos = np.random.uniform(-10, 10, size = 3)
    vel = np.random.uniform(-5, 5, size = 3)
    particles.append(Particle(*pos,*vel))
while T < 10:
    for p in particles:
        p.pos_new(dt)
    for i in range(len(particles)):
        p1 = particles[i]
        if p1.pos[0] + p1.radius > 10 or p1.pos[0] - p1.radius < -10:
            p1.vel[0] = -1*p1.vel[0]
        if p1.pos[1] + p1.radius > 10 or p1.pos[1] - p1.radius < -10:
            p1.vel[1] = -1*p1.vel[1]
        if p1.pos[2] + p1.radius > 10 or p1.pos[2] - p1.radius < -10:
            p1.vel[2] = -1*p1.vel[2]
        for j in range(i+1, len(particles)):
            p2 = particles[j]
            distance = np.linalg.norm(p1.pos - p2.pos)
            if distance < p2.radius*2:
                del_v = ((np.dot(p1.vel-p2.vel,p1.pos-p2.pos)/(distance**2))*(p1.pos-p2.pos))
                p1.vel -= del_v
                p2.vel += del_v
    T += dt