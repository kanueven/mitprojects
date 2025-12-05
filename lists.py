# #remove from a list
# L = [2,1,3,6,3,7,0]
# L.remove(2)
# print(L)
# L.remove(3)
# print(L)
# del(L[1])
# print(L)
# print(L.pop())

# This one is similar to remove_elem from lec10 except that remove_elem 
# returns a new list and this one mutates the parameter L (and returns None)
def remove_all(L, e):
    """ 
    L is a list
    Mutates L to remove all elements in L that are equal to e
    Returns None.
    """
    # your code here
    #make a copy
    LNew = L[:]
    #clear the list
    L.clear()
    #add back elements that do not equal e
    for item in LNew:
        if e != item:
            L.append(item)

# Lin = [1,2,2,2]
# remove_all(Lin, 2)
# print(Lin)    # prints [1]

# Lin = [1,2,2,2]
# remove_all(Lin, 1)
# print(Lin)    # prints [2, 2, 2]

# Lin = [1,2,2,2]
# remove_all(Lin, 0)
# print(Lin)    # prints [1, 2, 2, 2]

#######################################
def remove_all(L, e):
    """ 
    L is a list
    Mutates L to remove all elements in L that are equal to e
    Returns None.
    """
    while e in L:
        L.remove(e)

# Lin = [1,2,2,2]
# remove_all(Lin, 2)
# print(Lin)    # prints [1]

## this function does not do the right thing
def remove_all(L, e):
    """ 
    L is a list
    Mutates L to remove all elements in L that are equal to e
    Returns None.
    """
    for elem in L:
        if elem == e:
            L.remove(e)

# Lin = [1,2,2,2]
# remove_all(Lin, 2)
# print(Lin)    # INCORRECTLY prints [1,2]
#############


## TRICKY EXAMPLE 4: removing element as you are mutating a list
#############
## this is an incorrect way to do it
def remove_dups(L1, L2):
    for e in L1:
        if e in L2:
            L1.remove(e)

# L1 = [10, 20, 30, 40]
# L2 = [10, 20, 50, 60]
# remove_dups(L1, L2)
# print(L1)

## this is an incorrect way to do it
def remove_dups(L1, L2):
    L1_copy = L1 # not actually a copy, just an alias!!
    for e in L1:
        if e in L2:
            L1.remove(e)

# L1 = [1, 2, 3, 4]
# L2 = [1, 2, 5, 6]
# remove_dups(L1, L2)
# print(L1)

## this is the CORRECT way to do it
def remove_dups(L1, L2):
    L1_copy = L1[:] # actually a copy aka clone
    for e in L1_copy:
        if e in L2:
            L1.remove(e)

# L1 = [1, 2, 3, 4]
# L2 = [1, 2, 5, 6]
# remove_dups(L1, L2)
# print(L1)


def remove_and_sort(Lin, k):
    """ Lin is a list of ints
        k is an int >= 0
    Mutates Lin to remove the first k elements in Lin and 
    then sorts the remaining elements in ascending order.
    If you run out of items to remove, Lin is mutated to an empty list.
    Does not return anything.
    """
    # Your code here  
    #remove first k elements
    for item in range(k):
        if Lin:   #check if list is not empty
            Lin.pop(0)
    #sort the list
    Lin.sort()
    

# Examples:
L = [1,6,3]
k = 1
remove_and_sort(L, k)
print(L)   # prints the list [3, 6]
