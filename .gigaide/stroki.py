def get_line_count(file_name):
    with open(file_name) as f:
        line_count = sum(1 for line in f)
    return line_count


def unite_files_in_line(file_list, out_file_name):
    files_info = []
    for file_name in file_list:
        line_count = get_line_count(file_name)
        files_info.append((file_name, line_count))
    files_info.sort(key=lambda x: x[1])

    with open(out_file_name, 'w') as out_f:
        for file_name, line_count in files_info:
            out_f.write(f"{file_name}\n")
            out_f.write(f"{line_count}\n")

            with open(file_name) as in_f:
                out_f.write(in_f.read())
                out_f.write('\n')

in_file = ['1.txt', '2.txt', '3.txt']
out_file = 'unite.txt'

unite_files_in_line(in_file, out_file)

with open(out_file) as f:
    print(f.read())