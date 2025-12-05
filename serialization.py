# Problem:
# We want a function that:
# Takes a Python dictionary and a filename
#
# Saves the dictionary as a JSON file
#
# Reads the JSON file back into a Python dictionary
#
# Returns the deserialized dictionary
import json
def process_json(data: dict, filename: str) ->dict:
    # seriliaze to a Json file
    with open (filename, 'w') as f:
        json.dump(data, f)
    # reads the json file back to a python dictionary
    # returns the deserialized dictionary
    with open (filename,'r') as f:
        deserialized_data = json.load(f)
    return deserialized_data
# test
test_data = {'name':'Alice','age':30,'city':'New York'}
filename = 'test.json'
result = process_json(test_data, filename)
print("Deserialized Data:", result)