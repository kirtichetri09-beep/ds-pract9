def linear_probing_insert(hash_size, data):
    hash_table = [None] * hash_size

    for value in data:
        hash_index = value % hash_size
        start_index = hash_index

#find an empty position
        while hash_table[hash_index] is not None:
            hash_index = (hash_index + 1) % hash_size

#check if the table is full
            if hash_index == start_index:
                print(f"cannot insert {value}: hash table is full!")
                return hash_table

        hash_table[hash_index] = value
        print(f"inserted {value} at index {hash_index}")

    return hash_table


def main():
    try:
        hash_size = int(input("enter size of hash table: "))

#check for valid table size
        if hash_size <= 0:
            print("hash table size must be greater than 0.")
            return

        data_input = input("enter data (space-separated numbers): ")
        data = list(map(int, data_input.split()))

#check if data is entered
        if not data:
            print("no data entered.")
            return

        final_table = linear_probing_insert(hash_size, data)

        print("\nfinal hash table:")
        for index, value in enumerate(final_table):
            print(f"index {index}: {value}")

    except ValueError:
        print("please enter valid integer values.")


if __name__ == "__main__":
    main()
