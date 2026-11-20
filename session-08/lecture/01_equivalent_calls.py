def describe_leader(name, role='activist'):
    """Display information about a civil rights leader."""
    print(f"{name.title()} was a {role}.")

# All of these calls are equivalent:
describe_leader('rosa parks')
describe_leader(name='rosa parks')
describe_leader(name='john lewis', role='organizer')
describe_leader(role='organizer')