# problems.py

def get_problems():
    """Defines the 10 programming problems and their test cases."""
    return {
        'HE1': {
            'description': "Create a function `solve(nums)` that takes a list of numbers `nums` and returns their sum.",
            'tests': [
                {'input': ([1, 2, 3],), 'output': 6},
                {'input': ([],), 'output': 0},
                {'input': ([-1, 1],), 'output': 0},
            ]
        },
        'HE2': {
            'description': "Create a function `solve(strings)` that takes a list of strings and returns a new list with all strings converted to uppercase.",
            'tests': [
                {'input': (['hello', 'world'],), 'output': ['HELLO', 'WORLD']},
                {'input': ([],), 'output': []},
            ]
        },
        'HE3': {
            'description': "Create a function `solve(n)` that takes an integer `n` and returns `True` if it's a prime number, otherwise `False`.",
            'tests': [
                {'input': (29,), 'output': True},
                {'input': (100,), 'output': False},
                {'input': (1,), 'output': False},
            ]
        },
        'HE4': {
            'description': "Create a function `solve(nums)` that takes a list of numbers where all numbers appear an even number of times except one, and returns that one number.",
            'tests': [
                {'input': ([1, 2, 2, 3, 3],), 'output': 1},
                {'input': ([8, 8, 8],), 'output': 8},
            ]
        },
        'HE5': {
            'description': "Create a function `solve(s)` that takes a string `s` and returns its reverse.",
            'tests': [
                {'input': ("hello",), 'output': "olleh"},
                {'input': ("",), 'output': ""},
            ]
        },
        'MBPP6': {
            'description': "Create a function `solve(radius)` that finds the volume of a sphere given its `radius`.",
            'tests': [
                {'input': (5,), 'output': 523.5987755982989},
                {'input': (0,), 'output': 0},
            ]
        },
        'MBPP7': {
            'description': "Create a function `solve(tuples_list)` that sorts a list of tuples based on the second element of each tuple.",
            'tests': [
                {'input': ([(1, 3), (2, 1), (3, 2)],), 'output': [(2, 1), (3, 2), (1, 3)]},
                {'input': ([],), 'output': []},
            ]
        },
        'MBPP8': {
            'description': "Create a function `solve(s)` that checks if a string `s` is a pangram (contains every letter of the alphabet), case-insensitively.",
            'tests': [
                {'input': ("The quick brown fox jumps over the lazy dog",), 'output': True},
                {'input': ("Hello world",), 'output': False},
            ]
        },
        'MBPP9': {
            'description': "Create a function `solve(n)` that calculates the factorial of a non-negative integer `n`.",
            'tests': [
                {'input': (5,), 'output': 120},
                {'input': (0,), 'output': 1},
            ]
        },
        'MBPP10': {
            'description': "Create a function `solve(nums)` that takes a list of integers `nums` and returns a new list containing only the even numbers.",
            'tests': [
                {'input': ([1, 2, 3, 4, 5, 6],), 'output': [2, 4, 6]},
                {'input': ([],), 'output': []},
            ]
        }
    }