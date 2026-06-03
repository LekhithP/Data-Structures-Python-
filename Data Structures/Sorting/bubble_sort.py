def bubble_sort(arr): 
    n = len(arr) # number of values in list
  
    # Traverse through all array elements 
    for i in range(n-1): 
    # range(n) also work but outer loop will repeat one time more than needed. 
  
        # Last i elements are already in place 
        for j in range(0, n-i-1): #0, n-1 
  
            # traverse the array from 0 to n-i-1 
            # Swap if the element found is greater 
            # than the next element 
            if arr[j] > arr[j+1] : 
                arr[j], arr[j+1] = arr[j+1], arr[j] 

list1 = [8, 2, 6, 9, 1]
print(list1)
bubble_sort(list1)
print(list1)

a=[4,5,1,7,2,3,6]
print(a)
bubble_sort(a)
print(a)
