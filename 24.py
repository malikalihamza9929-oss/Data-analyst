import pandas as pd

# Original data
data = {
    "name":["ali","hamza","akbar","ahmed","raza","fizan","yaseen","hamad","shahid","hadir","ali","abubaker","rashid","saheeen","baber","rizwan"],
    "age":[21,23,22,24,25,23,21,23,21,21,34,31,33,23,21,33],
    "class":[1,2,3,4,5,1,2,3,4,5,1,2,3,4,5,5],
    "marks":[90,87,88,95,73,67,77,88,55,22,51,55,66,44,66,55]
}

# Series banana
myvar = pd.Series(data["name"])
print("Original Series:")
print(myvar)

# 1) Append (nayi value add karna)
myvar = pd.concat([myvar, pd.Series(["zain"])])
print("\nAfter Append 'zain':.")
print(myvar)

# 2) Remove by index (drop)
myvar = myvar.drop(0)       # 0 index value remove
print("\nAfter Dropping index 0:")
print(myvar)

# 3) Remove by value (filter)
myvar = myvar[myvar != "hamza"]   # 'hamza' remove
print("\nAfter Removing 'hamza':")
print(myvar)

# 4) Replace value
myvar = myvar.replace("ali", "ALI")
print("\nAfter Replacing 'ali' with 'ALI':")
print(myvar)

# 5) Update value using loc
myvar.loc[1] = "NEW NAME"
print("\nAfter Updating index 1:")
print(myvar)
