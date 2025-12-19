from coloraide import Color

print(
    """
**Hex to OKLCH Converter**

Welcome to the HEX to OKLCH Converter programme!

OKLCH is a newer colour model that is designed to be perceptually uniform. 
This means that colours are much more accurate in terms of how humans perceive 
them and it makes working with them much easier.

It consists of three values:
Lightness - Controls colour brightness. Measured in values between 0 and 1 or percentage ranging from 0% to 100%.
Chroma - Controls intensity of the colour, similar to saturation.
Hue - Controls the hue, measured in degrees ranging from 0 to 360.

To get started, enter the HEX code that you wish to convert to OKLCH format.
    """
)

continue_programme = True

while continue_programme == True:

    hex_code = input("Enter your HEX code: ")
    is_valid = True

    if hex_code.startswith("#"):
        hex_code = hex_code[1:]

    # Check if the code provided is valid

    if len(hex_code) != 6:
        print("Error: Hex code must be exactly 6 characters, please try again")
        print("")
        continue

    for character in hex_code:
        if character not in "0123456789ABCDEFabcdef":
            print("Error: Invalid character(s), please try again")
            print("")
            is_valid = False
            break

    if not is_valid:
        continue

    # Converting the code to OKLCH format

    hex_code = "#" + hex_code
    color = Color(hex_code) 
    oklch = color.convert("oklch")

    # Formatting the output

    lightness = round(oklch[0], 3)
    chroma = round(oklch[1], 3)
    hue = round(oklch[2], 1)

    print("")
    print("Hex Value [{}] → OKLCH Value [oklch({} {} {})]".format(hex_code, lightness, chroma, hue))

    # Check if user wants to convert another code or end the programme

    convert_again = input("Do you want to convert another HEX code? (Y/N): ").upper()
    print("")

    if convert_again == "N":
        print("Thank you for using the Hex to OKLCH Converter!")
        continue_programme = False
    elif convert_again != "Y":
        print("Invalid input, programme ending.")
        continue_programme = False