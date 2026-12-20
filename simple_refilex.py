def vac_cleaner(location, environment):
    action = []

    # Check whether both rooms are clean
    if environment['A'] == 'clean' and environment['B'] == 'clean':
        action.append('stop')

    # Check whether the current room is dirty
    elif environment[location] == 'dirty':
        action.append('clean')
        environment[location] = 'clean'

    # If current room is clean, move to B
    else:
        action.append('move')
        location = 'B'

        # Check room B
        if environment[location] == 'dirty':
            action.append('clean')
            environment[location] = 'clean'

    return action, location


# Environment
environment = {
    'A': 'clean',
    'B': 'dirty'
}

location = 'A'

# Call the agent
action, location = vac_cleaner(location, environment)

# Display results
print("Actions:", action)
print("Location:", location)
print("Environment:", environment)