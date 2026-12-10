import numpy as np

""" Programming language & IDE: Python with Thonny

    Team members: Christopher Brown, Rohan Mathew, Klara Pere, Scott Smith, Jacob Wiley
    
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
