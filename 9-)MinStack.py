class MinStack(object):

    def __init__(self):
        self.stack = [] # Initialize Stack
        self.minStack = [] #Initialize miniStakc

    def push(self, val):
        self.stack.append(val) #just push

        if self.minStack:  #If one value is at least already in min stack
            val = min(val, self.minStack[-1]) #gives the minimun value between val and the last value in mini stack
                                              #that means that if the last element in the min stack is lower, it will append itself again in the min stack=
        self.minStack.append(val)

    def pop(self):
        self.stack.pop()
        self.minStack.pop()

    def top(self):
        return self.stack[-1]  #GEtting top of stack

    def getMin(self):
        return self.minStack[-1]  #Minimun of min stack will always be the top