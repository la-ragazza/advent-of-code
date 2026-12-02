from collections import Counter

with open("inputs/day_1_input.txt", "r", encoding="utf-8") as file:
    ids = file.read().strip().split("\n")
    for c, i in enumerate(ids):
        ids[c] = int(i)

# Function that returns product of 3 provided positional indices
def get_id_products(pos_1, pos_2, pos_3):

    counted_ids = Counter(ids)
    set_len = len(counted_ids)

    id_a = counted_ids.most_common(set_len)[pos_1][0]
    id_b = counted_ids.most_common(set_len)[pos_2][0]
    id_c = counted_ids.most_common(set_len)[pos_3][0]

    return id_a * id_b * id_c

# Part 1
print(get_id_products(0, 1, 2))

# Part 2
print(get_id_products(-1, -2, -3))