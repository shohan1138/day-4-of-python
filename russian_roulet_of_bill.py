name_string=input("give me everybody names by a coma:")
names=name_string.split(",")
# print(names)
num_items=len(names)
print(num_items)

import random
random_choice=random.randint(0,num_items-1)
# print(random_choice)
person_peying=names[random_choice]
print(f"Person who will pay is {person_peying}")

