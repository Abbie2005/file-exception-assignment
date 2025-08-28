# File Handling and Exception Handling Assignment

# Function to read from a file and write a modified version to a new file
def modify_file(input_file, output_file):
    try:
        with open(input_file, "r") as infile:
            content = infile.read()

        # Change the content to uppercase (you can modify this any way you like)
        modified_content = content.upper()

        with open(output_file, "w") as outfile:
            outfile.write(modified_content)

        print("Modified file has been saved as", output_file)

    except FileNotFoundError:
        print("The file", input_file, "was not found.")
    except Exception as e:
        print("An error occurred:", e)


# Function to safely read a file given by the user
def safe_file_reader():
    filename = input("Enter the filename you want to read: ")

    try:
        with open(filename, "r") as file:
            print("\nFile content:\n")
            print(file.read())
    except FileNotFoundError:
        print("File not found. Please check the name and try again.")
    except PermissionError:
        print("You don’t have permission to open this file.")
    except Exception as e:
        print("An error occurred:", e)


# Main program
if __name__ == "__main__":
    # Part 1: File modification
    modify_file("input.txt", "output.txt")

    # Part 2: Safe file reading
    safe_file_reader()

