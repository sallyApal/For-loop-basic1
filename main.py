#1.Basic - Print all integers from 0 to 150.
#Because range stops BEFORE the end number, so I use 151 to include 150
for i in range(0, 151):
    print(i)

#2.Multiples of Five - Print all the multiples of 5 from 5 to 1,000
#I start at 5, step by 5, and use 1001 to include 1000
for i in range(5, 1001, 5):
    print(i)

#3.Counting, the Dojo Way - Print integers 1 to 100. 
for i in range(1, 101):
    #Rule order: Check 10 first because anything divisible by 10 is also divisible by 5!
    if i % 10 == 0:
        print("Coding Dojo")
    elif i % 5 == 0:
        print("Coding")
    else:
        print(i)

#4.Add odd integers from 0 to 500,000, and print the final sum.
final_sum = 0
#I start at 1 (first odd number) and skip by 2s to look ONLY at odd numbers
for i in range(1, 500000, 2):
    final_sum += i
print(f"The final sum of odd numbers is: {final_sum}")

#5.Print positive numbers starting at 2018, counting down by fours.
#I step backward by -4, and stop right before 0 to keep numbers strictly positive
for i in range(2018, 0, -4):
    print(i)


#6.LowNum to HighNum checking for multiples of mult
lowNum = 2
highNum = 9
mult = 3

# Loop through from lowNum to highNum (inclusive, hence + 1)
for i in range(lowNum, highNum + 1):
    if i % mult == 0:
        print(i)