from selection_sort import selection_sort
from bubble_sort import bubble_sort
from insertion_sort import insertion_sort
import random
import time
list_sizes=[1000,10000,15000]
for size in list_sizes:
    list_insertion=[]
    for x in range(size):
        list_insertion.append(random.randint(1,10000000))
    list_selection=list(list_insertion)
    list_bubble=list(list_insertion)
    selection_sort_start_time=time.time()
    selection_sort(list_selection)
    selection_sort_end_time=time.time()
    print("Time taken by selection sort for size %d is=%.6f"%(size,selection_sort_end_time-selection_sort_start_time),"seconds")
    insertion_sort_start_time=time.time()
    insertion_sort(list_insertion)
    insertion_sort_end_time=time.time()
    print("Time taken by insertion sort size %d is=%.6f"%(size,insertion_sort_end_time-insertion_sort_start_time),"seconds")
    bubble_sort_start_time=time.time()
    bubble_sort(list_bubble)
    bubble_sort_end_time=time.time()
    print("Time taken by bubble sort for size %d is=%.6f"%(size,bubble_sort_end_time-bubble_sort_start_time),"seconds")
    print("\n")