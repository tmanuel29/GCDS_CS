#   Program: Post Office
#   Author: Thomas Manuel
#   Date: 12/15/26
#   Description: The user enters the length, height, and width of the item they want to mail,
#                plus the starting and ending zip codes. The program finds what type of mail
#                it is and prints the type and how much it costs to mail. This repeats 5 times.



def get_zones(zip_code):

    """
    Description: By using zip codes, this function gets the zone that zip code is in.
    Parameters: zip_code: the zip code as a string
    Returns: int: the zone (1 to 6), or -1 if the zip code is not in the table
    """

    zip_code = int(zip_code)                      # turn the zip code from text into a number

    if 1 <= zip_code <= 6999:                     # check which range the zip code is in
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
        return -1                                 # the zip code is not in the table


def get_package_type(package_type, zone):
    """
    Description: Finds how much it costs to mail something. The cost is a
    starting price for the type of mail plus a little more for each zone.
    Parameters: package_type: the type of mail, like "Post_Card" or "Envelope"
    zone: how many zones the mail travels through
    Returns: float: the cost to mail it in dollars
    """

    if package_type == "Post_Card":               # starting price plus price per zone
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
    """
    Description: Uses the size of the item to find what type of mail it is.
    Parameters:length: the side the address is written along, in inches
    height: the height in inches
    width: the thickness in inches
    Returns: str: the type of mail, like "Post_Card", or "UNMAILABLE" if it fits no type
    """

    size = length + 2 * (height + width)          # length plus the distance around the other sides
    if (3.5 <= length <= 4.25) and (3.5 <= height <= 6) and (0.007 <= width <= .016):
        return "Post_Card"                        # checks smallest to largest, first one that fits
    elif (4.25 < length < 6) and (6 < height < 11.5) and (.007 <= width <= .015):
        return "Large_Post_Card"
    elif (3.5 <= length <= 6.125) and (5 <= height <= 11.5) and (.016 < width < .25):
        return "Envelope"
    elif (6.125 < length < 24) and (11 <= height <= 18) and (.25 <= width <= .5):
        return "Large_Envelope"
    elif (length > 24 or height > 18 or width > .5) and size <= 84:
        return "Package"                          # bigger than a large envelope, size 84 or less
    elif 84 < size <= 130:
        return "Large_Package"
    else:
        return "UNMAILABLE"                       # it does not fit any type


def main():
    """
    Description: Asks the user for 5 pieces of mail and prints the type of
    mail and the cost for each one. If the user types bad data, it asks
    for that line again instead of stopping.
    Parameters: none
    Returns: nothing (the type and cost are printed)
    """

    count = 0                                     # counts how many good lines have been entered
    while count < 5:
        data = input("Enter the length, height, width, starting zip code and ending zip code: ")
        data = data.split(",")                    # split the line at each comma into a list

        if len(data) != 5:                        # not exactly 5 values, so ask again
            print("Please enter exactly 5 values separated by commas. Try again.")
            continue

        try:                                      # turn the values into numbers, ask again if one is not a number
            length = float(data[0])
            height = float(data[1])
            width = float(data[2])
            start_zone = get_zones(data[3])
            end_zone = get_zones(data[4])
        except ValueError:
            print("Length, height and width must be numbers and zip codes must be whole numbers. Try again.")
            continue

        if start_zone == -1 or end_zone == -1:    # zip code not in the table, so ask again
            print("Zip codes must be between 00001 and 99999. Try again.")
            continue

        count = count + 1                         # the line was good, so count it

        package_type = define_package_type(length, height, width)
        if package_type == "UNMAILABLE":
            print("UNMAILABLE")
        else:
            zones = abs(end_zone - start_zone)    # difference between the two zones
            cost = get_package_type(package_type, zones)
            cost = round(cost, 2)                 # round to 2 decimal places
            cost = str(cost)                      # turn the number into text
            if cost[-2] == ".":                   # add a 0 if needed (0.8 -> 0.80)
                cost = cost + "0"
            if cost[0] == "0":                    # remove the 0 in front (0.23 -> .23)
                cost = cost[1:]
            print(package_type)                   # print the type of mail
            print(cost)                           # print the cost


main()
