def hash_function(word, table_size):
    return sum(ord(char) for char in word) % table_size

def read_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        text = f.read()
    words = text.split()
    return words

def create_hash_table(words, table_size):
    hash_table = [[] for i in range(table_size)]
    for word in words:
        index = hash_function(word, table_size)
        hash_table[index].append(word)
    return hash_table

def write_hash_table_to_file(hash_table, output_file):
    with open(output_file, 'w', encoding='utf-8') as f:
        for index, bucket in enumerate(hash_table):
            if bucket:
                f.write(f"Index {index}: {', '.join(bucket)}\n")



def main(input_file, output_file, table_size=5):
    words = read_file(input_file)
    hash_table = create_hash_table(words, table_size)
    write_hash_table_to_file(hash_table, output_file)


input_file = 'input.txt'
output_file = 'output.txt'
print('Выполнено')
main(input_file, output_file)


