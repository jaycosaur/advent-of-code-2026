from math import ceil

barcode = ""
with open("data.txt", "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        barcode += line

barcodes = [barcode]

def chunk(array, chunk_length):
    chunks = []
    for i in range(ceil(len(array)/chunk_length)):
        chunks.append(array[i*chunk_length:(i+1)*chunk_length])
    return chunks

def row2col(matrix):
    number_cols = len(matrix[0])
    cols = []
    for i in range(number_cols):
        col = []
        for x in matrix:
            try:
                value = x[i]
                col.append(value)
            except IndexError:
                ...
        cols.append(col)
    return cols

def is_pass(instructions, barcode_to_test):
    rows = chunk([*barcode_to_test], len(instructions))
    columns = row2col(rows)
    mutated_instructions = instructions
    for ic, column in enumerate(columns):
        instruction = instructions[ic]
        col_pass = True
        for row_value in column:
            if row_value == "?":
                continue
            if instruction == "?":
                instruction = row_value
                mutated_instructions[ic] = instruction
                continue
            if instruction == row_value:
                continue
            col_pass = False
            break

        if col_pass == False:
            return False, None
    return True, mutated_instructions

total_instruction_length = 0
for barcode in barcodes:
    chunk_length = 1
    while True:
        test_instructions = barcode[:chunk_length]
        did_pass, new_instruction = is_pass([*test_instructions], barcode)
        if not did_pass:
            chunk_length += 1 
            continue
        print(barcode, test_instructions, new_instruction, len(new_instruction))
        total_instruction_length +=len(new_instruction)
        break
    
print(total_instruction_length)
