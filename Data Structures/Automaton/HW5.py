# HW5, 1D
class Edge:
    def __init__(self,symbol,destination):
        self.symbol=symbol
        self.destination=destination
    def __str__(self):
        return f"Edge(symbol={self.symbol},destination={self.destination})"
    
#HW5, 1E
class Vertex:
    def __init__(self,n):
        self.number=n
        self.edgeList=[]
        self.isAcceptingState=False
    def setAcceptingState(self):
        self.isAcceptingState=True
    def addEdge(self,edge):
        self.edgeList.append(edge)
    def followEdge(self,symbol):
        for edge in self.edgeList:
            if edge.symbol==symbol:
                return edge.destination
        return None