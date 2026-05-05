#Nathan Todd
#CSC 231 section 001


import time
from hashmap import HashMap

def read_birds_hashmap(filename):
   """
   :param filename: the name of the file to open.
   :return: the HashMap containing the count of bird species
   """
   counts = HashMap()
   with open(filename, 'r') as f:
      for line in f:
         bird = line.strip()
         if bird:
            if bird in counts:
               counts[bird] = counts[bird] + 1
            else:
               counts[bird] = 1

   for key in counts.get_keys():
      print(key, counts[key])

   return counts


def read_birds_dictionary(filename):
   """
   :param filename: the name of the file to open.
   :return: the dictionary containing the count of bird species
   """
   counts = {}
   with open(filename, 'r') as f:
      for line in f:
         bird = line.strip()
         if bird:
            if bird in counts:
               counts[bird] += 1
            else:
               counts[bird] = 1

   for key in counts:
      print(key, counts[key])

   return counts



if __name__ == "__main__":
   start = time.perf_counter()
   print('-' * 3, "Reading bird_observations_small.txt with Python dictionary", '-' * 3)
   results = read_birds_dictionary("bird_observations_small.txt")

   print('\n', '-' * 3, "Reading bird_observations_large.txt with Python dictionary", '-' * 3)
   results = read_birds_dictionary("bird_observations_large.txt")
   read_time = time.perf_counter() - start
   print('-' * 3, "Total time for reading bird_observations_large.txt with Python dictionary = ", read_time, '-' * 3, '\n')


   start = time.perf_counter()
   print('-' * 3, "Reading bird_observations_small.txt with my HashMap implementation", '-' * 3)
   results = read_birds_hashmap("bird_observations_small.txt")

   print('\n', '-' * 3, "Reading bird_observations_large.txt with my HashMap implementation", '-' * 3)
   results = read_birds_hashmap("bird_observations_large.txt")
   read_time = time.perf_counter() - start
   print('-' * 3, "Total time for reading bird_observations_large.txt with my HashMap implementation = ", read_time, '-' * 3, '\n')

   #The python built in dictionary was significantly faster. I was not sure why so I did some research on the topic. Python's dictionaries are implemented in C.
   #My function runs in pure python, making it significantly slower in comparrison. 