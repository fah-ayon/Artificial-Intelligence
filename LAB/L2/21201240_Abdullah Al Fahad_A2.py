import random
import math


#Task 1
#----------------------------------------------------


class genetic_algo:
    def __init__(self):
        self.component = {
            "ALU": (5, 5),
            "Cache": (7, 4),
            "Control Unit": (4, 4),
            "Register File": (6, 6),
            "Decoder": (5, 3),
            "Floating Unit": (5, 5)
        }

        self.com_list = []
        for k,v in self.component.items():
            self.com_list.append(k)

        self.grid = 25
        self.population_len = 6
        self.generation = 15
        self.alpha = 1000
        self.beta = 2
        self.gamma = 1
        self.mutation_rate = 0.1

        self.connected = [
            ("Register File", "ALU"),
            ("Control Unit", "ALU"),
            ("ALU", "Cache"),
            ("Register File", "Floating Unit"),
            ("Cache", "Decoder"),
            ("Decoder", "Floating Unit")]

    def generate_chromo(self):
        chromo = {}
        for j in self.com_list:
            width, height = self.component[j]
            x_max = self.grid - width
            y_max = self.grid - height
            x = random.randint(0, x_max)
            y = random.randint(0, y_max)
            chromo[j] = (x, y)
        return chromo

    def euclidean_dis(self, a, b):
        d_x = a[0] - b[0]
        d_y = a[1] - b[1]
        dis = math.sqrt(d_x ** 2 + d_y ** 2)
        return dis

    def center(self, pos,size):
        mid_x = pos[0] + size[0] / 2
        mid_y = pos[1] + size[1] / 2
        return (mid_x , mid_y)

    def fitness(self, chromo):
        overlap = 0 
        wire_dis = 0
        blck = {}
        x_min = float('inf')
        x_max = float('-inf')
        y_min = float('inf')
        y_max = float('-inf')

        for k, v in chromo.items():
            width, height = self.component[k]
            blck[k] = (v[0], v[1], v[0] + width, v[1] + height)  
        
        for i in range(len(self.com_list)):
            for j in range(i + 1, len(self.com_list)):
                A = blck[self.com_list[i]]
                B = blck[self.com_list[j]]
                no_overlap = (A[2] <= B[0]) or (A[0] >= B[2]) or (A[3] <= B[1]) or (A[1] >= B[3])
                if not no_overlap:
                    overlap += 1
        
        for i in self.connected:
            blc1, blc2 = i
            c1 = self.center(chromo[blc1], self.component[blc1])
            c2 = self.center(chromo[blc2], self.component[blc2])
            wire_dis += self.euclidean_dis(c1, c2)
            
        for name in self.com_list:
            x, y = chromo[name]
            width, height = self.component[name]
            x_min = min(x_min, x)
            x_max = max(x_max, x + width)
            y_min = min(y_min, y)
            y_max = max(y_max, y + height)
        bounding_area = (x_max - x_min) * (y_max - y_min)
        final_fitness = -(self.alpha * overlap + self.beta * wire_dis + self.gamma * bounding_area)
        return final_fitness, overlap, wire_dis, bounding_area

    def single_cross(self, p1,p2):
        keys = self.com_list
        point = random.randint(1, len(keys) - 1)
        child1 = {}
        child2 = {}

        for i in range(len(keys)):
            key = keys[i]
            if i < point:
                child1[key] = p1[key]
                child2[key] = p2[key]
            else:
                child1[key] = p2[key]
                child2[key] = p1[key]

        return child1, child2

    def mutation(self, chromo):
        chance = random.random()
        if chance < self.mutation_rate:
            block = random.choice(self.com_list)
            width, height = self.component[block]
            max_x = self.grid - width
            max_y = self.grid - height

            new_x = random.randint(0, max_x)
            new_y = random.randint(0, max_y)

            chromo[block] = (new_x, new_y)
        
        return chromo

    def gen_al(self):
        population = []
        for i in range(self.population_len):
            population.append(self.generate_chromo())

        for gen in range(self.generation):
            scored_population = []
            for chrom in population:
                fit_value, overlap_count, wiring_distance, bounding_area = self.fitness(chrom)
                scored_population.append((fit_value, chrom))

            scored_population.sort(reverse=True, key=lambda x: x[0])

            new_population = []
            new_population.append(scored_population[0][1])
            new_population.append(scored_population[1][1])

            while len(new_population) < self.population_len:
                p1 = random.choice(population)
                p2 = random.choice(population)

                child1, child2 = self.single_cross(p1, p2)

                child1 = self.mutation(child1)
                child2 = self.mutation(child2)

                new_population.append(child1)
                if len(new_population) < self.population_len:
                    new_population.append(child2)

            population = new_population

        best_chromosome = scored_population[0][1]
        best_fitness, overlap_count, wiring_distance, bounding_area = self.fitness(best_chromosome)

        print("Best Fitness:", best_fitness)
        print("Overlap Count:", overlap_count)
        print("Wiring Distance:", wiring_distance)
        print("Bounding Area:", bounding_area)
        print("Best Chromosome:", best_chromosome)


# driver code
ga = genetic_algo()
ga.gen_al()









#----------------------------------------------------
#Task 2
#----------------------------------------------------


class genetic_algo:
    def __init__(self):
        self.component = {
            "ALU": (5, 5),
            "Cache": (7, 4),
            "Control Unit": (4, 4),
            "Register File": (6, 6),
            "Decoder": (5, 3),
            "Floating Unit": (5, 5)
        }

        self.com_list = []
        for k,v in self.component.items():
            self.com_list.append(k)

        self.grid = 25
        self.population_len = 6
        self.generation = 15
        self.alpha = 1000
        self.beta = 2
        self.gamma = 1
        self.mutation_rate = 0.1

        self.connected = [
            ("Register File", "ALU"),
            ("Control Unit", "ALU"),
            ("ALU", "Cache"),
            ("Register File", "Floating Unit"),
            ("Cache", "Decoder"),
            ("Decoder", "Floating Unit")]

    def generate_chromo(self):
        chromo = {}
        for j in self.com_list:
            width, height = self.component[j]
            x_max = self.grid - width
            y_max = self.grid - height
            x = random.randint(0, x_max)
            y = random.randint(0, y_max)
            chromo[j] = (x, y)
        return chromo

    def euclidean_dis(self, a, b):
        d_x = a[0] - b[0]
        d_y = a[1] - b[1]
        dis = math.sqrt(d_x ** 2 + d_y ** 2)
        return dis

    def center(self, pos,size):
        mid_x = pos[0] + size[0] / 2
        mid_y = pos[1] + size[1] / 2
        return (mid_x , mid_y)

    def fitness(self, chromo):
        overlap = 0 
        wire_dis = 0
        blck = {}
        x_min = float('inf')
        x_max = float('-inf')
        y_min = float('inf')
        y_max = float('-inf')

        for k, v in chromo.items():
            width, height = self.component[k]
            blck[k] = (v[0], v[1], v[0] + width, v[1] + height)  
        
        for i in range(len(self.com_list)):
            for j in range(i + 1, len(self.com_list)):
                A = blck[self.com_list[i]]
                B = blck[self.com_list[j]]
                no_overlap = (A[2] <= B[0]) or (A[0] >= B[2]) or (A[3] <= B[1]) or (A[1] >= B[3])
                if not no_overlap:
                    overlap += 1
        
        for i in self.connected:
            blc1, blc2 = i
            c1 = self.center(chromo[blc1], self.component[blc1])
            c2 = self.center(chromo[blc2], self.component[blc2])
            wire_dis += self.euclidean_dis(c1, c2)
            
        for name in self.com_list:
            x, y = chromo[name]
            width, height = self.component[name]
            x_min = min(x_min, x)
            x_max = max(x_max, x + width)
            y_min = min(y_min, y)
            y_max = max(y_max, y + height)
        bounding_area = (x_max - x_min) * (y_max - y_min)
        final_fitness = -(self.alpha * overlap + self.beta * wire_dis + self.gamma * bounding_area)
        return final_fitness, overlap, wire_dis, bounding_area

    def two_cross(self, p1, p2):
        keys = self.com_list
        size = len(keys)
        point1 = random.randint(0, size - 2)
        point2 = random.randint(point1 + 1, size - 1)

        child1 = {}
        child2 = {}

        for i in range(size):
            key = keys[i]
            if point1 <= i <= point2:
                child1[key] = p2[key]
                child2[key] = p1[key]
            else:
                child1[key] = p1[key]
                child2[key] = p2[key]

        return child1, child2


    def mutation(self, chromo):
        chance = random.random()
        if chance < self.mutation_rate:
            block = random.choice(self.com_list)
            width, height = self.component[block]
            max_x = self.grid - width
            max_y = self.grid - height

            new_x = random.randint(0, max_x)
            new_y = random.randint(0, max_y)
            chromo[block] = (new_x, new_y)
        
        return chromo

    def gen_al(self):
        population = []
        for i in range(self.population_len):
            population.append(self.generate_chromo())

        for gen in range(self.generation):
            scored_population = []
            for chrom in population:
                fit_value, overlap_count, wiring_distance, bounding_area = self.fitness(chrom)
                scored_population.append((fit_value, chrom))
                
            scored_population.sort(reverse=True, key=lambda x: x[0])
            new_population = []
            new_population.append(scored_population[0][1])
            new_population.append(scored_population[1][1])

            while len(new_population) < self.population_len:
                p1 = random.choice(population)
                p2 = random.choice(population)

                child1, child2 = self.two_cross(p1, p2)


                child1 = self.mutation(child1)
                child2 = self.mutation(child2)

                new_population.append(child1)
                if len(new_population) < self.population_len:
                    new_population.append(child2)

            population = new_population

        best_chromosome = scored_population[0][1]
        best_fitness, overlap_count, wiring_distance, bounding_area = self.fitness(best_chromosome)

        print("Best Fitness:", best_fitness)
        print("Overlap Count:", overlap_count)
        print("Wiring Distance:", wiring_distance)
        print("Bounding Area:", bounding_area)
        print("Best Chromosome:", best_chromosome)

def output(): 
    ga = genetic_algo()
    print("\nChecking assignment solution for task2")
    P1 = {
        "ALU": (9, 3),
        "Cache": (12, 15),
        "Control Unit": (13, 16),
        "Register File": (1, 13),
        "Decoder": (4, 15),
        "Floating Unit": (9, 6)
    }

    fitness, overlap, wire_dist, bounding_area = ga.fitness(P1)

    print("Fitness:", round(fitness, 2))
    print("Overlap Count:", overlap)
    print("Wiring Distance:", round(wire_dist, 2))
    print("Bounding Box:", bounding_area)


# driver code
ga = genetic_algo()
#ga.gen_al()
output()
