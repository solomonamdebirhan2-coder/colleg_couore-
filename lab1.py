world = {"A": "dirty", "B": "clean"}

location = 'A'

# Sensor perceives the environment
perception = (location, world[location])
print("Perception:", perception)

# Agent makes a decision
if world[location] == "dirty":
    action = 'clean'
else:
    action = 'move'

# Actuator performs the action
if action == 'clean':
    world[location] = 'clean'

print("Action:", action)
print("World:", world)