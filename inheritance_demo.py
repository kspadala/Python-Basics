from oop_demo import Calculator


class ChildImp1(Calculator):
    num2 = 200

    def __init__(self):
        Calculator.__init__(self, 2, 10)

    def getCompleteData(self):
        return self.num2 + self.num + self.add()

obj = ChildImp1()
print(obj.getCompleteData())


