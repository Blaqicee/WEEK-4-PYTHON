def read_and_modify_file():
    # Ask the user for the input filename
    input_file = input("Enter the filename to read: ")
    
    try:
        # Open and read the file
        with open(input_file, "r") as file:
            content = file.read()
            print("\nOriginal Content:\n")
            print(content)

        # Modify the content (convert to uppercase as an example)
        modified_content = content.upper()

        # Ask for the output filename
        output_file = input("\nEnter the new filename to save modified content: ")

        # Write modified content to the new file
        with open(output_file, "w") as file:
            file.write(modified_content)

        print(f"\n✅ Modified content saved successfully to '{output_file}'.")
    
    except FileNotFoundError:
        print(f"\n❌ Error: The file '{input_file}' was not found.")
    except PermissionError:
        print(f"\n❌ Error: You don’t have permission to read '{input_file}'.")
    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {e}")


# Run the program
read_and_modify_file()
