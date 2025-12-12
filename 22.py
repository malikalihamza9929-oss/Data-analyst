import pandas as pd

data={

    "name":["ali","hamza","akbar","ahmed","raza","fizan","yaseen","hamad","shahid","hadir","ali","abubaker","rashid","saheeen","baber","rizwan"],
    "age":[21,23,22,24,25,23,21,23,21,21,34,31,33,23,21,33],
    "class":[1,2,3,4,5,1,2,3,4,5,1,2,3,4,5,5],
    "marks":[90,87,88,95,73,67,77,88,55,22,51,55,66,44,66,55]

}
myvar=pd.Series(data["name"])

print(myvar)

