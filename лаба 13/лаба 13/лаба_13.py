
def hash_function(word, table_size):
    return sum(ord(char) for char in word) % table_size

def read_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        text = f.read()
    return text.split()

def create_hash_table(words, table_size):
    hash_table = [None] * table_size

    for word in words:
        index = hash_function(word, table_size)
        first_index = index
        while hash_table[index] is not None:
            index = (index + 1) % table_size
            if index == first_index:
                print(f"Места не хватило для '{word}'")
                break
        else:
            hash_table[index] = word

    return hash_table

def write_hash_table_to_file(hash_table, output_file):
    with open(output_file, 'w', encoding='utf-8') as f:
        for index, word in enumerate(hash_table):
            if word is not None:
                f.write(f"{index}: {word}\n")

def main(input_file, output_file, table_size=30):
    words = read_file(input_file)
    hash_table = create_hash_table(words, table_size)
    write_hash_table_to_file(hash_table, output_file)

input_file = 'text.txt'
output_file = 'output.txt'
print('Выполнено')
main(input_file, output_file)




