amount=int(input("please put the amount of withdraw:"))
note_1=amount//100
note_2=(amount%100)//20
note_3=((amount%100)%50)//10
print("note of 100rs", note_1)
print("note of 20rs", note_2)
print("note of 10rs", note_3)