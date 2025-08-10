#task1
import random
import math

grid_size=25
population=[]
components=[(5,5),(7,4),(4,4),(6,6),(5,3),(6,5)]
names=["alu","cache","control_unit","register_file","decoder","floating_unit"]
connections_index=[(0,1),(0,2),(0,3),(1,4),(3,5),(4,5)]
def fitness(chromosome):
    overlap=overlap_count(chromosome)
    wiring_length=wiring(chromosome)
    area=bounding_box_area(chromosome)
    fitness= -((1000*overlap)+(2*wiring_length)+(1*area))
    return fitness
def parent_selection(population):
    p1=random.choice(population)
    p2=random.choice(population)
    return p1,p2
def cross_over(parent1,parent2):
    index=random.randint(1,5) #selecting random index for cross over
    child1=parent1[:index]+parent2[index:]
    child2=parent2[:index]+parent1[index:]
    n=random.randint(0,100)
    idx=random.randint(0,5) #selecting random index for mutation
    if 5<=n<=10:
        child1[idx]=(random.randint(0,25),random.randint(0,25))
        child2[idx]=(random.randint(0,25),random.randint(0,25))
        if child1[idx][0]+components[idx][0]>25 or child1[0][1]+components[idx][1]>25: #making sure that the mutated childs stay inside the grid 
            child1[idx]=(random.randint(0,25-components[idx][0]),random.randint(0,25-components[idx][1]))
        if child2[idx][0]+components[idx][0]>25 or child2[0][1]+components[idx][1]>25: #making sure that the mutated childs stay inside the grid 
            child2[idx]=(random.randint(0,25-components[idx][0]),random.randint(0,25-components[idx][1]))
    return child1,child2
def overlap_count(chromosome):
    count=0
    for i in range(len(chromosome)):
        for j in range(i+1,len(chromosome)):
            if not((chromosome[i][0]>=chromosome[j][0]+components[j][0])or(chromosome[i][0]+components[i][0]<=chromosome[j][0])or(chromosome[i][1]>=chromosome[j][1]+components[j][1])or(chromosome[i][1]+components[i][1]<= chromosome[j][1])):
                count += 1  
    return count
def wiring(chromosome):
    total_length=0
    for i in range (len(connections_index)):
        g1= connections_index[i][0]  #getting the component indexes
        g2= connections_index[i][1]
        x1=chromosome[g1][0]+components[g1][0]/2  #getting the centers
        y1=chromosome[g1][1]+components[g1][1]/2
        x2=chromosome[g2][0]+components[g2][0]/2
        y2=chromosome[g2][1]+components[g2][1]/2
        total_length +=math.sqrt((x2-x1)**2+(y2-y1)**2) #euclidean distance
    return total_length
    
def bounding_box_area(chromosome):
    x_max,y_max=0,0
    x_min,y_min=0,0   
    for i in range(len(chromosome)):
        if chromosome[i][0]+components[i][0]>x_max: #x_max update
            x_max=chromosome[i][0]+components[i][0]
        if chromosome[i][1]+components[i][1]>y_max: #Y_max update
            y_max=chromosome[i][1]+components[i][1]
        if x_min==0 or chromosome[i][0]<x_min:  #x_min update
            x_min=chromosome[i][0]
        if y_min==0 or chromosome[i][1]<y_min:  #y_min update
            y_min=chromosome[i][1]
    return (x_max-x_min)*(y_max-y_min)
def elite_check(population):
    fitness_scores=-99999999
    elite=[]
    for i in range(len(population)):
        if fitness(population[i])>fitness_scores: #checking for the mos elite chromosome
            fitness_scores=fitness(population[i])
            elite=population[i]
    return elite,fitness_scores


for i in range(6):
    chromosome = []
    for j in range(6):
        x,y=random.randint(0,25),random.randint(0,25)
        if components[j][0]+x<=25 and components[j][1]+y<=25:
            chromosome.append((x,y))
        else:
            x= random.randint(0,25-components[j][0])
            y= random.randint(0,25-components[j][1])
            chromosome.append((x,y))
    population.append(chromosome) #initial population
iterations=15
limit=4
count=0
fitness_scores=0
for x in range(iterations):
    if count>=limit: #plateau 
        break
    elite,elite_fitness=elite_check(population)
    next_gen=[elite]#carrying the elite chroosome to the next_gen
    while len(next_gen)<=6:
        parent1,parent2=parent_selection(population)
        child1,child2=cross_over(parent1,parent2) 
        next_gen.append(child1)
        next_gen.append(child2) 
    population=next_gen[:6]#making sure that the popiulation size is 6
    if elite_fitness==fitness_scores:  
        count+=1
    else: #if the consecute elite is not same then reset count 
        count=0
    fitness_scores=elite_fitness
final_chromosome,final_fitness=elite_check(population)
print((f"Best total fitness value {final_fitness}"))
print(f"total wiring length is {wiring(final_chromosome)}")
print(f"the total bounding box area {bounding_box_area(final_chromosome)}")
print(f"total overlap count {overlap_count(final_chromosome)}")





#task2

import random
import math

grid_size=25
population=[]
components=[(5,5),(7,4),(4,4),(6,6),(5,3),(6,5)]
names=["alu","cache","control_unit","register_file","decoder","floating_unit"]
connections_index=[(0,1),(0,2),(0,3),(1,4),(3,5),(4,5)]
def fitness(chromosome):
    overlap=overlap_count(chromosome)
    wiring_length=wiring(chromosome)
    area=bounding_box_area(chromosome)
    fitness= -((1000*overlap)+(2*wiring_length)+(1*area))
    return fitness
def parent_selection(population):
    p1=random.choice(population)
    p2=random.choice(population)
    return p1,p2
def cross_over(parent1, parent2):
    index1 = random.randint(0, len(parent1)-3) #making sure that 1st index is in between (0-3) so that the second index can be greater 
    index2 = random.randint(index1+1,len(parent1)-1)
    child1 = parent1[:index1] + parent2[index1:index2] + parent1[index2:]
    child2 = parent2[:index1] + parent1[index1:index2] + parent2[index2:]
    n=random.randint(0,100)
    idx=random.randint(0,5)
    if 5<=n<=10:
        child1[idx]=(random.randint(0,25),random.randint(0,25))
        child2[idx]=(random.randint(0,25),random.randint(0,25))
        if child1[idx][0]+components[idx][0]>25 or child1[0][1]+components[idx][1]>25:
            child1[idx]=(random.randint(0,25-components[idx][0]),random.randint(0,25-components[idx][1]))
        if child2[idx][0]+components[idx][0]>25 or child2[0][1]+components[idx][1]>25:
            child2[idx]=(random.randint(0,25-components[idx][0]),random.randint(0,25-components[idx][1]))
    return child1,child2
def overlap_count(chromosome):
    count=0
    for i in range(len(chromosome)):
        for j in range(i+1,len(chromosome)):
            if not((chromosome[i][0]>=chromosome[j][0]+components[j][0])or(chromosome[i][0]+components[i][0]<=chromosome[j][0])or(chromosome[i][1]>=chromosome[j][1]+components[j][1])or(chromosome[i][1]+components[i][1]<= chromosome[j][1])):
                count += 1  
    return count
def wiring(chromosome):
    total_length=0
    for i in range (len(connections_index)):
        g1= connections_index[i][0]  #getting the component indexes
        g2= connections_index[i][1]
        x1=chromosome[g1][0]+components[g1][0]/2  #getting the centers
        y1=chromosome[g1][1]+components[g1][1]/2
        x2=chromosome[g2][0]+components[g2][0]/2
        y2=chromosome[g2][1]+components[g2][1]/2
        total_length +=math.sqrt((x2-x1)**2+(y2-y1)**2) #euclidean distance
    return total_length
    
def bounding_box_area(chromosome):
    x_max,y_max=0,0
    x_min,y_min=0,0   
    for i in range(len(chromosome)):
        if chromosome[i][0]+components[i][0]>x_max: #x_max update
            x_max=chromosome[i][0]+components[i][0]
        if chromosome[i][1]+components[i][1]>y_max: #Y_max update
            y_max=chromosome[i][1]+components[i][1]
        if x_min==0 or chromosome[i][0]<x_min:  #x_min update
            x_min=chromosome[i][0]
        if y_min==0 or chromosome[i][1]<y_min:  #y_min update
            y_min=chromosome[i][1]
    return (x_max-x_min)*(y_max-y_min)
def elite_check(population):
    fitness_scores=-99999999
    elite=[]
    for i in range(len(population)):
        if fitness(population[i])>fitness_scores: #checking for the mos elite chromosome
            fitness_scores=fitness(population[i])
            elite=population[i]
    return elite,fitness_scores


for i in range(6):
    chromosome = []
    for j in range(6):
        x,y=random.randint(0,25),random.randint(0,25)
        if components[j][0]+x<=25 and components[j][1]+y<=25:
            chromosome.append((x,y))
        else:
            x= random.randint(0,25-components[j][0])
            y= random.randint(0,25-components[j][1])
            chromosome.append((x,y))
    population.append(chromosome) #initial population
iterations=15
limit=4
count=0
fitness_scores=0
for x in range(iterations):
    if count>=limit: 
        break
    elite,elite_fitness=elite_check(population)
    next_gen=[elite]#carrying the elite chroosome to the next_gen
    while len(next_gen)<=6:
        parent1,parent2=parent_selection(population)
        child1,child2=cross_over(parent1,parent2)
        next_gen.append(child1)
        next_gen.append(child2) 
    population=next_gen[:6]#making sure that the popiulation size is 6
    if elite_fitness==fitness_scores :
        count+=1
    else:
        count=0
    fitness_scores=elite_fitness
final_chromosome,final_fitness=elite_check(population)
print((f"Best total fitness value {final_fitness}"))
print(f"total wiring length is {wiring(final_chromosome)}")
print(f"the total bounding box area {bounding_box_area(final_chromosome)}")
print(f"total overlap count {overlap_count(final_chromosome)}")
