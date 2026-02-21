nhap_so = input("Nhập số của bạn:")
with open("luu_tru.txt", "w") as f:
	while int(nhap_so) > 0:
		f.write(str(nhap_so) + "\n")
		nhap_so = int(nhap_so) - 1
with open("luu_tru.txt", "r") as f:
	content = f.read()
	nums = content.strip().split("\n")
numbers = []
for add in nums:
	numbers.append(add)
print(numbers)
#for i in numbers:
#	print(i)




