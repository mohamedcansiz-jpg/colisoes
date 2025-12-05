import pygame
import numpy as np
import math
import cmath
cfg = {}
with open("config.txt", "r") as f:
    for linha in f:
        linha = linha.strip()
        if "=" in linha:
            chave, valor = linha.split("=")
            cfg[chave] = valor
n_particulas = int(cfg["N"])
largura = int(cfg["LARGURA"])
altura = int(cfg["ALTURA"])
vel_min = int(cfg["VEL_MIN"])
vel_max = int(cfg["VEL_MAX"])
raio = int(cfg["RAIO"])
pygame.init()

largura, altura = 1440, 720 
janela = pygame.display.set_mode((largura, altura))
lista_particulas = []


FPS = 60
clock = pygame.time.Clock()
x = 0
y = 1
class Particula:
    def __init__(self, posx, posy, vx, vy, r):
        self.pos = np.array([float(posx), float(posy)]) 
        self.vel = np.array([vx, vy]) 
        self.raio = r
    def atualizar_posicao(self, dt):
       self.pos += self.vel*dt 
    def colisao_parede(self):
        if self.pos[0]+self.raio >=largura:
            self.pos[0] = largura - self.raio
            self.vel[0]=self.vel[0]*-1
        if self.pos[0]-self.raio <0:
            self.pos[0] =self.raio
            self.vel[0]=self.vel[0]*-1
    def colisao_teto(self):
        if self.pos[1]+self.raio >=altura:
            self.pos[1] = altura - self.raio
            self.vel[1]=self.vel[1]*-1
        if self.pos[1]-self.raio <0:
            self.pos[1] =self.raio
            self.vel[1]=self.vel[1]*-1
    def colisao_particula(self, outra_particula):
        if (math.sqrt((self.pos[0]-outra_particula.pos[0])*(self.pos[0]-outra_particula.pos[0])+(self.pos[1]-outra_particula.pos[1])*(self.pos[1]-outra_particula.pos[1]))<=self.raio+outra_particula.raio):
            self.pos[0]=self.pos[0]+((self.pos[0]-outra_particula.pos[0])/math.sqrt((self.pos[0]-outra_particula.pos[0])*(self.pos[0]-outra_particula.pos[0])+(self.pos[1]-outra_particula.pos[1])*(self.pos[1]-outra_particula.pos[1])))*(self.raio+outra_particula.raio-math.sqrt((self.pos[0]-outra_particula.pos[0])*(self.pos[0]-outra_particula.pos[0])+(self.pos[1]-outra_particula.pos[1])*(self.pos[1]-outra_particula.pos[1])))
            self.pos[1]=self.pos[1]+((self.pos[1]-outra_particula.pos[1])/math.sqrt((self.pos[0]-outra_particula.pos[0])*(self.pos[0]-outra_particula.pos[0])+(self.pos[1]-outra_particula.pos[1])*(self.pos[1]-outra_particula.pos[1])))*(self.raio+outra_particula.raio-math.sqrt((self.pos[0]-outra_particula.pos[0])*(self.pos[0]-outra_particula.pos[0])+(self.pos[1]-outra_particula.pos[1])*(self.pos[1]-outra_particula.pos[1])))
            outra_particula.pos[0]=outra_particula.pos[0]-((self.pos[0]-outra_particula.pos[0])/math.sqrt((self.pos[0]-outra_particula.pos[0])*(self.pos[0]-outra_particula.pos[0])+(self.pos[1]-outra_particula.pos[1])*(self.pos[1]-outra_particula.pos[1])))*(self.raio+outra_particula.raio-math.sqrt((self.pos[0]-outra_particula.pos[0])*(self.pos[0]-outra_particula.pos[0])+(self.pos[1]-outra_particula.pos[1])*(self.pos[1]-outra_particula.pos[1])))
            outra_particula.pos[1]=outra_particula.pos[1]-((self.pos[1]-outra_particula.pos[1])/math.sqrt((self.pos[0]-outra_particula.pos[0])*(self.pos[0]-outra_particula.pos[0])+(self.pos[1]-outra_particula.pos[1])*(self.pos[1]-outra_particula.pos[1])))*(self.raio+outra_particula.raio-math.sqrt((self.pos[0]-outra_particula.pos[0])*(self.pos[0]-outra_particula.pos[0])+(self.pos[1]-outra_particula.pos[1])*(self.pos[1]-outra_particula.pos[1])))

            a=self.vel[0]-((self.vel[0]-outra_particula.vel[0])*(self.pos[0]-outra_particula.pos[0])+(self.vel[1]-outra_particula.vel[1])*(self.pos[1]-outra_particula.pos[1]))/((self.pos[0]-outra_particula.pos[0])*(self.pos[0]-outra_particula.pos[0])+(self.pos[1]-outra_particula.pos[1])*(self.pos[1]-outra_particula.pos[1]))*(self.pos[0]-outra_particula.pos[0])
            b=self.vel[1]-(((self.vel[0]-outra_particula.vel[0])*(self.pos[0]-outra_particula.pos[0]))+(self.vel[1]-outra_particula.vel[1])*(self.pos[1]-outra_particula.pos[1]))/((self.pos[0]-outra_particula.pos[0])*(self.pos[0]-outra_particula.pos[0])+(self.pos[1]-outra_particula.pos[1])*(self.pos[1]-outra_particula.pos[1]))*(self.pos[1]-outra_particula.pos[1])
            outra_particula.vel[0]=outra_particula.vel[0]+((self.vel[0]-outra_particula.vel[0])*(self.pos[0]-outra_particula.pos[0])+(self.vel[1]-outra_particula.vel[1])*(self.pos[1]-outra_particula.pos[1]))/((self.pos[0]-outra_particula.pos[0])*(self.pos[0]-outra_particula.pos[0])+(self.pos[1]-outra_particula.pos[1])*(self.pos[1]-outra_particula.pos[1]))*(self.pos[0]-outra_particula.pos[0])
            outra_particula.vel[1]=outra_particula.vel[1]+(((self.vel[0]-outra_particula.vel[0])*(self.pos[0]-outra_particula.pos[0]))+(self.vel[1]-outra_particula.vel[1])*(self.pos[1]-outra_particula.pos[1]))/((self.pos[0]-outra_particula.pos[0])*(self.pos[0]-outra_particula.pos[0])+(self.pos[1]-outra_particula.pos[1])*(self.pos[1]-outra_particula.pos[1]))*(self.pos[1]-outra_particula.pos[1])
            self.vel[0]=a
            self.vel[1]=b

            

for i in range(n_particulas):
    lista_particulas.append(Particula( np.random.randint(50, largura - 50),np.random.randint(50, altura - 50),np.random.randint(vel_min, vel_max),np.random.randint(vel_min, vel_max),raio))
run = True

while run:
    dt=clock.tick(FPS)/1000

    for event in pygame.event.get(): 
        if event.type == pygame.QUIT: 
            run = False

    janela.fill((0, 140, 70)) 

    







    for particula in lista_particulas:
        pygame.draw.circle(janela, (0, 0, 255), (int(particula.pos[x]), int(particula.pos[y])), particula.raio)
        particula.atualizar_posicao(dt)
        particula.colisao_parede()
        particula.colisao_teto()
    for i in range(len(lista_particulas)):
        for j in range(i+1, len(lista_particulas)):
            lista_particulas[i].colisao_particula(lista_particulas[j])

    









    pygame.display.update()

pygame.quit()
