def combinations(data):
    main_list = []
    sub_list = []
    for d in data:
        if d[2] >= 0.65:
            main_list.append(d[0])
        elif main_list == [] and d[2] < 0.40:
            main_list.append("大荒")
        elif main_list == [] and d[2] < 0.50:
            main_list.append("荒")
        elif d[2] >= 0.20:
            sub_list.append(d[0])
    result = [main_list, sub_list]
    return result

def make_data(file):
    with open(file, "r", encoding = "utf-8") as f:
        race = None
        data = []
        result = []

        for line in f:
            text = line.split(":")
            tag = text[0]
            
            if tag == "レース":
                if race != None:
                    combination = combinations(data)
                    result.append([race, combination])
                    data = []
                race = text[1]
            if tag == "予測":
                number = text[1]
                name = text[2]
                score = float(text[3])
                data.append((number, name, score))
        return result

if __name__ == "__main__":
    file = "result.txt"
    main_list = make_data(file)

    for data in main_list:
        print(f'{data[0]}{data[1][0]}==={data[1][1]}\n')