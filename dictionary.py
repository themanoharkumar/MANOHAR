dictionary = {
    "name": "jhon",
    "age": 30,
    "city": "Bihar",
    "class": "B.tech",
}
print(dictionary)
# dict doesn't support slicing directly; convert to a list of items/keys/values first.
print('first 3 items:', list(dictionary.items())[:3])
print('items[1:3]:', list(dictionary.items())[1:3])
print('items from index 3:', list(dictionary.items())[3:])
