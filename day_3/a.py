dict = {}

input_map = []
BOX_EDGE = "#"
with open("data.txt", "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        input_map.append([x for x in line])

# they are squares so unless there is a grid below or to the left of it exit


def get_row_nodes(ir, ic):
    return [
        ix + ic + 1 for ix, x in enumerate(input_map[ir][ic + 1 :]) if x == BOX_EDGE
    ]


def get_col_nodes(ir, ic):
    col = [row[ic] for row in input_map][ir + 1 :]
    return [iy + ir + 1 for iy, y in enumerate(col) if y == BOX_EDGE]


def check_if_node(ir, ic):
    return input_map[ir][ic] == BOX_EDGE


def print_map_with_highlight(tl, br):
    clone_map = [r.copy() for r in input_map]
    clone_map[tl[0]][tl[1]] = "X"
    clone_map[br[0]][br[1]] = "X"
    for r in clone_map:
        print(r)


# print(get_row_nodes(2, 0))
# print(get_col_nodes(2, 0))


total_boxes = 0
for ir, row in enumerate(input_map):
    for ic, cell_value in enumerate(row):
        if cell_value != BOX_EDGE:
            continue
        row_nodes = get_row_nodes(ir, ic)
        col_nodes = get_col_nodes(ir, ic)
        for sc in row_nodes:
            for sr in col_nodes:
                if check_if_node(sr, sc):
                    len_top = sc - ic
                    len_bottom = sr - ir
                    # print(ir, ic, row_nodes, col_nodes)
                    # print(
                    #     len_top == len_bottom, [ir, ic], [sr, sc], len_top, len_bottom
                    # )
                    # print_map_with_highlight([ir, ic], [sr, sc])
                    if len_top == len_bottom:
                        # print([ir, ic], [sr, sc])
                        total_boxes += 1

print(total_boxes)
exit()


for ir, row in enumerate(input_map):
    for ic, col in enumerate(row):
        print(ir, ic, col)
