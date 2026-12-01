def read_file():
    return open("day1.txt", "r").read().splitlines()
    # return open("help.txt", "r").read().splitlines()

def ex1():
    id_list = read_file()
    id_dict = {}

    # Create the dict
    for x in id_list:
        if x in id_dict:
            id_dict[x] += 1
        else:
            id_dict[x] = 1

    top = []
    for id_, count in id_dict.items():
        if len(top) < 3 or count > top[-1][0]:
            top.append((count, id_))
            top.sort(reverse=True)
            del top[3:]
            
    print("Result ex1: ", int(top[0][1]) * int(top[1][1]) * int(top[2][1]))

def ex2():
    id_list = read_file()
    id_dict = {}

    # Create the dict
    for x in id_list:
        if x in id_dict:
            id_dict[x] += 1
        else:
            id_dict[x] = 1

    top = []
    for id_, count in id_dict.items():
        if len(top) < 3 or count < top[-1][0]:
            top.append((count, id_))
            top.sort()
            del top[3:]
            
    print("Result ex2: ", int(top[0][1]) * int(top[1][1]) * int(top[2][1]))

def main():
    ex1()
    ex2()

if __name__ == "__main__":
    main()
    