class fruit:
    def __init__(self,color1,size,taste,preference):
        self.color = color1
        self.size = size    
        self.taste = taste
        self.preference = preference
    def display(self):
        print(self.color,self.size,self.taste,self.preference)
    def changetaste(self):
        a = input("what dous it taste like ??")
        self.taste = a
    def lespreference(self):
        self.preference -= 1 
    def incpref(self):
        self.preference += 1 
        



strawberry = fruit("red","smol","jumsourandsweet",8)

strawberry.incpref()
strawberry.display()
strawberry.lespreference()
strawberry.changetaste()
strawberry.display()
print(strawberry)


apple = fruit("red","mediumsize","sweetandalittlebitsour",7)

apple.display()

