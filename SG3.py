import numpy as np
import sys
from pathlib import Path

""" Programming language & IDE: Python with Thonny

    Team members: Rohan Mathew, Klara Pere, Scott Smith, Jacob Wiley
    
    Date started: 12/03/26
    
    Major revision dates:
    
        * 12/03/26: Project Started
                          
    Class: Introduction to the Software Profession
    
    Class number: CS 4500-001
    
    Program description:
    SG3: Ballot Processor.
    This program processes grayscale ballot images and outputs their votes.
    The program performs the following operations:
        1. File Input Validation: Verifies the names and existence of ballot image files in the program's
           directory. A valid ballot name follows the format of BALLOTX.png where X is eight digits.
        2. Grayscale Validation: Verifies that each ballot image contains black and white pixels only.
        3. Pattern Count Validation: Verifies that each ballot has exactly four plus patterns.
        4. Pattern Alignment Validation: Verifies that the four plus patterns are aligned to form a square.
        5. Vote Processsing: Identifies which boxes have been marked in each ballot. This information
           is output to both the screen and the file BALLOToutput.txt.
        6. Ballot Rule Validation: Verifies and outputs whether each ballot correctly follows the rules for
           voting. Correct ballots are labeled VALID and incorrect ones are labeled INVALID.
        7. Final Report: Ouputs statistics on how many files were processed and how many were valid ballots.
    
    External Files Used:
        
    Central Data Structures:
    
    Sources:
"""

### Function documentation format.
""" Description of what the function does.

    Args:
        arg name (data type): Description of arg name.
        
    Returns:
        return name (data type): Description of what the function returns.
    
    Globals:
        global name (data type): Description of any global variables used.
    
    Sources:
        Add links to any outside sources used
"""

def end_sequence(error_msg):
    """ Outputs an error message and instructs the user to press enter to end the program.

    Args:
        error_msg (string): The error message to be displayed to the user.
    """
    print(f"ERROR: {error_msg}")
    input("Press ENTER to end the program.")
    sys.exit(1)
    
def retrieve_ballots():
    """ Searches the program's directory for ballot files matching the format BALLOTX.PNG where X is
        an eight-digit integer. If none are found, an error message is output.
        
    Returns:
        ballot_paths (list[Path]): The paths of each ballot found in the directory.
    
    Sources:
        https://www.geeksforgeeks.org/python/python-list-files-in-a-directory/#using-the-glob-method-to-get-all-files-in-a-directory
        https://www.geeksforgeeks.org/python/how-to-use-glob-function-to-find-files-recursively-in-python/
    """
    print("Searching for ballots...")
    
    program_directory = Path(__file__).resolve().parent
    # Converts the paths returned by glob into a sorted list
    ballot_paths = sorted(program_directory.glob("BALLOT[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9].[Pp][Nn][Gg]", case_sensitive=True))
    
    # Check if any ballot files were found
    if not ballot_paths:
        end_sequence("Ballot(s) not found. Ballot files must be located in the program directory and have the format BALLOTX.PNG where X is an eight-digit integer.")
    else:
        num_of_ballots = len(ballot_paths)
        print(f"{num_of_ballots} ballot(s) found. Processing...")
    
    return ballot_paths    


def validate_grayscale(ballot_image):
    """ Verifies that a ballot contains only black and white pixels.

    Args:
        ballot_image (numpy.ndarray): Array containing ballot pixels.

    Returns:
        bool: True if all pixels are black or white, otherwise False.
    """

    # Check that the image is a nonempty two-dimensional array.
    if ballot_image.ndim != 2 or ballot_image.size == 0:
        return False

    # Verify that every pixel is either black (0) or white (255).
    return bool(np.all((ballot_image == 0) | (ballot_image == 255)))


def final_report(total_processed, valid_ballots, output_file):
    """ Reports the total number of processed files and valid ballots.

    Args:
        total_processed (int): Total number of files processed.
        valid_ballots (int): Total number of valid ballots.
        output_file (file): Open BALLOToutput.txt file.

    Returns:
        None.
    """

    report = (
        "\n-----------------------------------\n"
        "FINAL REPORT\n"
        f"Total files processed: {total_processed}\n"
        f"Total valid ballots: {valid_ballots}\n"
    )

    # Display the final report on the screen.
    print(report)

    # Write the final report to the output file.
    output_file.write(report)
    output_file.flush()

    # Wait for the user before closing the file.
    input("Press ENTER to end the program.")
    output_file.close()


def main():
    ...

if __name__ == "__main__":
    main()
