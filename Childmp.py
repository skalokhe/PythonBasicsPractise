from OopsDemo import Calculator


class Childmp(Calculator):
    childnum=400

    def __init__(self):
        Calculator.__init__(self,3,9) # first step if parent has constructor defined to call parent constructor

    def getCompleteData(self):
        return self.num + self.childnum + self.add()


obj=Childmp()
print(obj.getCompleteData())
## here the firstnum and second num is not known therefore missing requirement args
#therefore invoke parent constructor from child constructor
obj.add()
print(obj.getCompleteData())


