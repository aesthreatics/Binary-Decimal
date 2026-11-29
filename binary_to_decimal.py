binary=input("Enter binary value : ")

equation = ""
value = 0

for index,content in enumerate(binary):
    remainingPosition = len(binary)-index-1
    number_content = int(content)
    equation+= f"{number_content}x2^{remainingPosition}{"+" if remainingPosition>=1 else ""}"
    value+= number_content*(2**remainingPosition)

print(f"Equation : {equation}")
print(f"Value : {value}")

    
