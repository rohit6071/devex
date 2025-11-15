fruits=["apple","banana"]
print("fruits: ",fruits)
#append(): add single item
fruits.append("orange")
print("after append:",fruits)
#extend(): add multiple items
fruits.extend(["kiwi","pineapple"])
print("after extend:",fruits)
#insert(): insert at index
fruits.insert(1,"guava")
print("after insert at given index:",fruits)
#remove: remove an item by value
fruits.remove("banana")
print("after remove:",fruits)
#pop:pop last or given index
popped=fruits.pop()
print("pop:",popped)
print("after pop:",fruits)
#slicing
print("slicing:",fruits[1:4])
#sort: alphabetically
fruits.sort()
print("sorting:",fruits)

