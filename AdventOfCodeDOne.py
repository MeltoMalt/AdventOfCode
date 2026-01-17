current_dial_num = 50
number_of_zeros = 0
dial_list = []

# Function that takes a number and adds it to current_dial_num.
# If number goes under 0 or over 99, rollover the number and continue until it no longer goes over or under
def dial_turn(number):
    global current_dial_num
    global number_of_zeros
    current_dial_num += number

    while current_dial_num < 0 or current_dial_num > 99:
        if current_dial_num < 0:
            number = current_dial_num + 1
            current_dial_num = 99
            current_dial_num += number

        elif current_dial_num > 99:
            number = current_dial_num - 100
            current_dial_num = 0
            current_dial_num += number

    # counts how many times current_dial_num goes to 0
    if current_dial_num == 0:
        number_of_zeros += 1

# Reads each line and appends it to a list while as well as getting rid of 'L' or 'R'
# Multiplies the end result by -1 if it starts with 'L'
with open('list') as file:
    current_index = 0
    for line in file:
        line = line.strip()
        dial_list.append(line)
        if 'L' in line:
            dial_number = dial_list[current_index].replace('L', '')
            dial_number = int(dial_number) * -1
            dial_turn(dial_number)
        else:
            dial_number = dial_list[current_index].replace('R', '')
            dial_number = int(dial_number)
            dial_turn(dial_number)
        current_index += 1
    print("Current dial number: ", current_dial_num)
    print("Amount of zeros: ", number_of_zeros)