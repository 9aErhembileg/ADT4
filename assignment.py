# You can remove 'pass' if you written code in the function
# Do NOT use .append() or .pop() inside Enqueue() and Dequeue() - move the pointers yourself.

Queue = []
HeadPointer = -1
TailPointer = -1
NumberItems = 0
for x in range(5):
    Queue.append(-1)

Queue = []
HeadPointer = -1
TailPointer = -1
NumberItems = 0
for x in range(5):
    Queue.append(-1)

#1
def IsEmpty():
    return NumberItems == 0

def IsFull():
    return NumberItems == 5

#2
def Enqueue(Data):
    global Queue, HeadPointer, TailPointer, NumberItems
    if NumberItems == 5:
        return False
    if NumberItems == 0:
        HeadPointer = 0
        TailPointer = 0
    else:
        TailPointer = TailPointer + 1
        if TailPointer == 5:
            TailPointer = 0
    Queue[TailPointer] = Data
    NumberItems = NumberItems + 1
    return True

#3
def Dequeue():
    global Queue, HeadPointer, TailPointer, NumberItems
    if NumberItems == 0:
	    return -1
    DataToReturn = Queue[HeadPointer]
    HeadPointer = HeadPointer + 1
    if HeadPointer == 5:
	    HeadPointer = 0
    NumberItems = NumberItems - 1
    if NumberItems == 0:
	    HeadPointer = -1
	    TailPointer = -1
    return DataToReturn

#4
def Peek():
    if IsEmpty():
        return -1
    return Queue[HeadPointer]

def ShowQueue():
    items = ""
    if IsEmpty():
        return ""
    count = HeadPointer 
    for I in range(NumberItems):
        items = items + str(Queue[count]) + " "
        count = count + 1
        if count == 5:
            count = 0
    return items.strip()

#5
def Playlist(Songs, Plays):
    global Queue, HeadPointer, TailPointer, NumberItems
    Queue = []
    for x in range(5):
        Queue.append(-1)
    HeadPointer = -1
    TailPointer = -1
    NumberItems = 0
    for I in range(len(Songs)):
        Enqueue(Songs[I])
    played = []
    for I in range(Plays):
        song = Dequeue()
        if song != -1:
            played.append(song)
            Enqueue(song)
    return played
