class Box:
    solinganNarsalar = []
    def __init__(self, qutiHajmi):
        self.hajmi = qutiHajmi
        
    def push(self,buyum):
        if self.hajmi >= buyum.hajmi:
            self.hajmi = self.hajmi - buyum.hajmi
            self.solinganNarsalar.append(buyum)
        else:
            print('False')
            print(buyum.nomi,  " qutiga sig`maydi chunki uning olchami: ", buyum.hajmi)
    def showInput(self):
        for x in self.solinganNarsalar:
            print(x)
    
class Thing:
    rangi = 'qizil'
    def __init__(self,narsaNomi, narsaHajmi):
        self.nomi = narsaNomi
        self.hajmi = narsaHajmi
    def __str__(self):
        return "nomi:" + self.nomi + " hajmi:" + str(self.hajmi)
        
thing1 = Thing('Cola' , 2)   
thing2 = Thing('Pepsi', 3) 
print(thing1.nomi)

        
box1 = Box(5)
print(box1.hajmi)
box1.push(thing1)
box1.push(thing2)
print(box1.hajmi)

box1.showInput()
        
        
        