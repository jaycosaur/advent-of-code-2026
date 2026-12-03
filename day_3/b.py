dict = {}

input_map = []
BOX_EDGE = "#"
with open("data.txt", "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        input_map.append([x for x in line])

num_rows = len(input_map)
num_cols = len(input_map[0])


def check_if_node(ir, ic):
    return input_map[ir][ic] == BOX_EDGE


def print_map_with_highlight(nodes):
    clone_map = [r.copy() for r in input_map]
    for node in nodes:
        clone_map[node[0]][node[1]] = "X"
        clone_map[node[0]][node[1]] = "X"
    for r in clone_map:
        print("".join(r))


def find_possible_top_rights(tr, tc):
    other_corners = []
    for ir, row in enumerate(input_map):
        if ir < tr:
            continue
        for ic, value in enumerate(row):
            if ir == tr and tc == ic:
                continue
            if ic < tc:
                continue
            if value == BOX_EDGE:
                other_corners.append([ir, ic])

    # so per possible corner found flip the abs math
    # if 1 down and 5 across - check for 5 down and 1 across in all directions
    boxes = []
    for other_corner in other_corners:
        dr = abs(other_corner[0] - tr)
        dc = abs(other_corner[1] - tc)
        if dc == 0:
            continue
        bottom_left = [tr + dc, tc - dr]
        bottom_right = [other_corner[0] + dc, other_corner[1] - dr]
        if len([x for x in [*bottom_left, *bottom_right] if x < 0]) > 0:
            continue
        # assume map is square
        if any(x for x in [*bottom_left, *bottom_right] if x >= num_cols):
            continue
        if not check_if_node(*bottom_left):
            continue
        if not check_if_node(*bottom_right):
            continue
        boxes.append([[tr, tc], other_corner, bottom_left, bottom_right])

    return boxes


def get_row_nodes(ir, ic):
    return [
        ix + ic + 1 for ix, x in enumerate(input_map[ir][ic + 1 :]) if x == BOX_EDGE
    ]


def get_col_nodes(ir, ic):
    col = [row[ic] for row in input_map][ir + 1 :]
    return [iy + ir + 1 for iy, y in enumerate(col) if y == BOX_EDGE]


total_boxes = 0
for ir, row in enumerate(input_map):
    for ic, cell_value in enumerate(row):
        if cell_value != BOX_EDGE:
            continue
        boxes = find_possible_top_rights(ir, ic)
        total_boxes += len(boxes)
        # for box in boxes:
        #     print_map_with_highlight(box)
        #     print("")

print(total_boxes)
exit()
