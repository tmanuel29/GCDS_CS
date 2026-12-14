def get_zones(zip_code):

    zip_code = int(zip_code)

    if 1 <= zip_code <= 6999:
        return 1
    elif 7000 <= zip_code <= 19999:
        return 2
    elif 20000 <= zip_code <= 35999:
        return 3
    elif 36000 <= zip_code <= 62999:
        return 4
    elif 63000 <= zip_code <= 84999:
        return 5
    elif 85000 <= zip_code <= 99999:
        return 6
    else:
        return -1


def get_package_type(package_type, zone):
    if package_type == "Post_Card":
        return .2 + (.03 * zone)
    elif package_type == "Large_Post_Card":
        return .37 + (.03 * zone)
    elif package_type == "Envelope":
        return .37 + (.04 * zone)
    elif package_type == "Large_Envelope":
        return .60 + (.05 * zone)
    elif package_type == "Package":
        return 2.95 + (.25 * zone)
    elif package_type == "Large_Package":
        return 3.95 + (.35 * zone)


def define_package_type(length, height, width):
    size = length + 2 * (height + width)
    if (3.5 <= length <= 4.25) and (3.5 <= height <= 6) and (0.007 <= width <= .016):
        return "Post_Card"
    elif (4.25 < length < 6) and (6 < height < 11.5) and (.007 <= width <= .015):
        return "Large_Post_Card"
    elif (3.5 <= length <= 6.125) and (5 <= height <= 11.5) and (.016 < width < .25):
        return "Envelope"
    elif (6.125 < length < 24) and (11 <= height <= 18) and (.25 <= width <= .5):
        return "Large_Envelope"
    elif (length > 24 or height > 18 or width > .5) and size <= 84:
        return "Package"
    elif 84 < size <= 130:
        return "Large_Package"
    else:
        return "UNMAILABLE"


def main():
    count = 0
    while count < 5:
        data = input("Enter the length, height, width, starting zip code and ending zip code: ")
        data = data.split(",")

        if len(data) != 5:
            print("Please enter exactly 5 values separated by commas. Try again.")
            continue

        try:
            length = float(data[0])
            height = float(data[1])
            width = float(data[2])
            start_zone = get_zones(data[3])
            end_zone = get_zones(data[4])
        except ValueError:
            print("Length, height and width must be numbers and zip codes must be whole numbers. Try again.")
            continue

        if start_zone == -1 or end_zone == -1:
            print("Zip codes must be between 00001 and 99999. Try again.")
            continue

        count = count + 1

        package_type = define_package_type(length, height, width)
        if package_type == "UNMAILABLE":
            print("UNMAILABLE")
        else:
            zones = abs(end_zone - start_zone)
            cost = get_package_type(package_type, zones)
            cost = round(cost, 2)
            cost = str(cost)
            if cost[-2] == ".":
                cost = cost + "0"
            if cost[0] == "0":
                cost = cost[1:]
            print(cost)


main()