import random

def bubbleSort(numbers):
  isSorted = False
  swaps = 0
  total_swaps = 0
  total_comparisons = 0
  while not isSorted:
    swaps = 0
    for i in range(0, len(numbers) - 1):
      if numbers[i] > numbers[i + 1]:
        temp_number = numbers[i]
        numbers[i] = numbers[i + 1]
        numbers[i + 1] = temp_number
        swaps += 1
        total_swaps += 1
        total_comparisons += 1
      else:
        total_comparisons += 1
    if swaps == 0:
      isSorted = True
  return numbers

code = []
for i in range(4):
  code.append(str(random.randint(1,6)))
guess = []
turn = 0
grade = []
guess_to_compare = []
code_to_compare = []

while guess != code and turn < 10:
  guess = []
  grade = []
  guess_to_compare = []
  code_to_compare = []
  turn += 1
  str_guess = input("Please enter your guess (1111):")
  for chr in str_guess:
    guess.append(chr)
  for i in range(4):
    if guess[i] == code[i]:
      grade.append("B")
    else:
      guess_to_compare.append(guess[i])
      code_to_compare.append(code[i])
  guess_to_compare = bubbleSort(guess_to_compare)
  code_to_compare = bubbleSort(code_to_compare)
  for i in range(len(guess_to_compare)):
    if guess_to_compare[i] == code_to_compare[i]:
      grade.append("W")
    else:
      grade.append("")
  print(grade)
print(code)
