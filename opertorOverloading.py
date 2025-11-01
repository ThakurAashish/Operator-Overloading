class vector:
    def __init__(self ,i,j,k) -> None:
        self.i = i
        self.j = j
        self.k = k

    def __str__(self) -> str:
        return f"{self.i}i + {self.j}j+ {self.k}"
    def __add__(self,x):
        return f"{self.i + x.i}i + {self.j + x.j}j+ {self.k + x.k}"
    
v1 = vector(3,5,8)
print(v1)

v2 = vector(5,3,1)
print(v2)

print(v1 + v2)
print(type(v1+v2))
