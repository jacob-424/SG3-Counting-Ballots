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

def validate_votes(votes):
    """ Determines whether a combination of votes follows the ballot voting rules.
        Voting rules:
            1. Only one column may be filled out, either the left or the right.
            2. Only mark up to two choices on the first two questions.
            3. Only mark up to one choice on the third question.
            4. If none of the above is marked, it should be the only choice marked.

    Args:
        votes (list): Names of marked voting boxes.
        
    Returns:
        validation result (string): Returns "VALID" or "INVALID" followed by a reason why it is invalid.
    
    Sources:
        https://docs.python.org/3/builtins/stdtypes.html#types-set
    """
    # Left answers
    colors = ["Red", "Green", "Blue", "Indigo", "Violet", "None of the above (Colors)"]
    artists = ["Degas", "Manet", "Monet", "Pissaro (Artists)", "Renoir", "None of the above (Artists)"]
    candid_left = ["Yes (Left)", "No (Left)"]
    # Right answers
    fruits = ["Apple", "Banana", "Orange", "Pear", "Watermelon", "None of the above (Fruits)"]
    pasta = ["Angel Hair", "Farfalle", "Fettuccini", "Pissaro (Pasta)", "Orzo", "None of the above (Pasta)"]
    candid_right = ["Yes (Right)", "No (Right)"]
    
    votes_set = set(votes) # Convert to hash table for fast lookup
    
    def check_votes(question_votes, max_choices):
        """ Determines whether voting rules 2, 3 and 4 are followed.

        Args:
            question_votes (tuple): Contains the number of votes for a question and whether none of the above was marked.
            max_choices (data type): The max number of votes allowed for the question.
        
        Returns:
            invalid result (string): The reason it is invalid.
        """
        count, none_of_the_above = question_votes
        
        if none_of_the_above and count > 1:
            return "INVALID: A question had more than one choice marked with \"None of the above\" marked."
        elif count > max_choices:
            return "INVALID: A question had too many choices marked."
        
        return None
    
    def count_votes(question_answers):
        """ Counts the number of votes for a question and determines whether none of the above was marked.

        Args:
            question_answers (list[string]): Contains all possible choices for a question.
        
        Returns:
            question votes (tuple): Contains the number of votes for a question and whether none of the above was marked.
        """
        count = 0 # Total number of votes in the question
        none_of_the_above = False # True if none_of_the_above is marked
        
        for ans in question_answers:
            if ans in votes_set:
                count += 1
                if "None of the above" in ans:
                    none_of_the_above = True
                    
        return (count, none_of_the_above)
    
    # Count the votes for questions in the left column
    colors_votes = count_votes(colors)
    artists_votes = count_votes(artists)
    candid_left_votes = count_votes(candid_left)
    
    # Count the votes for questions in the right column
    fruits_votes = count_votes(fruits)
    pasta_votes = count_votes(pasta)
    candid_right_votes = count_votes(candid_right)
    
    # Add up the total votes in each column
    left_votes = colors_votes[0] + artists_votes[0] + candid_left_votes[0]
    right_votes = fruits_votes[0] + pasta_votes[0] + candid_right_votes[0]
    
    # Check if there are votes in both columns
    if left_votes > 0 and right_votes > 0:
        return "INVALID: Votes were found in both columns."
    
    # Check that the votes for each question follow rules 2, 3, and 4
    for question_votes, max_choices in [
        (colors_votes, 2),
        (artists_votes, 2),
        (candid_left_votes, 1),
        (fruits_votes, 2),
        (pasta_votes, 2),
        (candid_right_votes, 1)]:
        
        invalid = check_votes(question_votes, max_choices)
        if invalid:
            return invalid
    
    return "VALID"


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



# Task 5: Estimated relative voting box coordinates.
# Full-resolution ballot verification is still required.

BOX_OFFSETS = {}

rows = [38, 122, 206, 289, 373, 457,
        727, 811, 895, 980, 1064, 1146,
        1368, 1452]

left = [
    "Red", "Green", "Blue", "Indigo", "Violet",
    "None of the above (Colors)",
    "Degas", "Manet", "Monet",
    "Pissaro (Artists)", "Renoir",
    "None of the above (Artists)",
    "Yes (Left)", "No (Left)"
]

right = [
    "Apple", "Banana", "Orange", "Pear",
    "Watermelon", "None of the above (Fruits)",
    "Angel Hair", "Farfalle", "Fettuccini",
    "Pissaro (Pasta)", "Orzo",
    "None of the above (Pasta)",
    "Yes (Right)", "No (Right)"
]

for name, row in zip(left, rows):
    BOX_OFFSETS[name] = (row, 40)

for name, row in zip(right, rows):
    BOX_OFFSETS[name] = (row, 841)


def process_votes(image, filename, top_left, box_offsets, output_file):
    """ Identify marked voting boxes and report the results.

        Args:
            image (ndarray): Black and white ballot image.
            filename (str): Name of the ballot file.
            top_left (tuple): Row and column of the top-left pattern.
            box_offsets (dict): Voting box names and relative
                interior pixel locations.
            output_file: Open ballot output file.

        Returns:
            votes (list): Names of marked voting boxes.

        Globals:
            None.

        Sources:
            SG3 assignment specification and ChatGPT.
    """

    votes = []
    row, col = top_left

    # Check an interior pixel of each voting box.
    for name, (row_offset, col_offset) in box_offsets.items():
        if image[row + row_offset, col + col_offset] == 0:
            votes.append(name)

    # Get the ballot number from the filename.
    ballot_number = filename[6:-4]

    lines = [
        "-----------------------------------",
        "BALLOT NUMBER: " + ballot_number,
        "Voted boxes:"
    ]

    if votes:
        lines.extend(vote.split(" (")[0] for vote in votes)
    else:
        lines.append("No votes recorded")

    # Send results to the screen and output file.
    for line in lines:
        print(line)
        output_file.write(line + "\n")

    return votes
def main():
    ...

if __name__ == "__main__":
    main()
