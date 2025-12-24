sandwich_orders=['turkey','grilled','pastrami','veggie','chicken']
finished_sandwiches=[]
while sandwich_orders:
    recent_sandwich=sandwich_orders.pop()
    print(f"i made your {recent_sandwich} sandwich.")
    finished_sandwiches.append(recent_sandwich)

print("\nList of finished sandwiches:")
for sandwich in finished_sandwiches:
    print(sandwich)

sandwich_orders=['turkey','pastrami','grilled','pastrami','veggie','pastrami','chicken']
finished_sandwiches=[]

print("The Deli has run out of pastrami.")
while 'pastrami' in sandwich_orders:
    sandwich_orders.remove('pastrami')

while sandwich_orders:
    recent_sandwich=sandwich_orders.pop(0)
    print(f"I made your {recent_sandwich} sandwich.")
    finished_sandwiches.append(recent_sandwich)

print("\nList of finished_sandwiches:")
for sandwich in finished_sandwiches:
    print(sandwich)
