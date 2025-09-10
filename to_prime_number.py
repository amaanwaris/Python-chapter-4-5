num=int(input("Enter your limit :- "))
print(f"your limit is {num}")
for i in range(2,num+1):
	if num % i == 0:
		print(f"not a prime number{num}")
	else:
		print(f"prime number{num}")
