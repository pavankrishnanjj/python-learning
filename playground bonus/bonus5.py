"""decoupling is the process of dividing the responsibilities of a function"""

feet_inches = input("Enter feet and inches: ")

def parse(feetinches):
    parts = feetinches.split(" ")
    feet = float(parts[0])
    inches = float(parts[1])
    return {"feet": feet, "inches": inches}

def convert(feet, inches):
    meters = feet * 0.3048 + inches * 0.0254
    return meters
    return f"{feet} feet and {inches} inches is equal to {meters} meters"

f, i = parse(feet_inches)
print("fi", f, i)
result = convert(f, i)
 
if result < 1:
    print("Kid is too small.")
else:
    print("Kid can use the slide.")