class Bar:
    def __init__(self,name, value, category):
        if name is None:
            raise ValueError("name cannot be None")
        if category is None:
            raise ValueError("category cannot be None")
        if value < 0:
            raise ValueError("value cannot be negative")
        
        
        
        self.name = name
        self.value = value
        self.category = category
    def get_name(self):
        return self.name
    def get_value(self):
        return self.value
    def get_category(self):
        return self.category
    
    def __lt__(self, other):
        return self.value < other.value



if __name__ == "__main__":
    b = Bar("Apex Arena", 1200, "Action")
    print(b.get_name())
    print(b.get_value())
    print(b.get_category())

    first = Bar("Apex Arena", 1200, "Action")
    second = Bar("Space Builders", 1500, "Sandbox")
    print(first < second)
    print(second < first)

    bars = [first, second]
    bars.sort(reverse=True)
    for bar in bars:
        print(bar.get_name(), bar.get_value())

    tie_a = Bar("Tie A", 1000, "Action")
    tie_b = Bar('Tie B', 1000, "Sandbox")
    print(tie_a < tie_b)
    print(tie_b < tie_a)

    tied = [tie_a,tie_b]
    tied.sort(reverse=True)
    for bar in tied:
        print(bar.get_name())

    try:
        Bar(None, 10, "X")
        print("FAIL: no error raised")
    except ValueError:
        print("caught bad name")
    
    try:
        Bar("A",-1,"X")
        print("FAIL: no error raised")
    except ValueError:
        print("caught a bad value")

    try:
        zero=Bar("Zero", 0,"x")
        print(zero.get_value())
    except ValueError:
        print("FAIL: zero was rejected")

    try:
        Bar("A",10,None)
        print("FAIL: no error raised")
    except ValueError:
        print("caught bad category")