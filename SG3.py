import numpy as np
import sys
from pathlib import Path
import re
from PIL import Image

""" Programming language & IDE: Python with Thonny

    Team members: Rohan Mathew, Klara Pere, Scott Smith, Jacob Wiley
    
    Date started: 12/03/26
    
    Major revision dates:
    
        * 12/03/26: Project Started
        * 12/10/26: Main Integration
        * 12/11/26: Finalized Documentation
                          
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
           is output to both the screen and a log file.
        6. Ballot Rule Validation: Verifies and outputs whether each ballot correctly follows the rules for
           voting. Correct ballots are labeled VALID and incorrect ones are labeled INVALID.
        7. Final Report: Ouputs statistics on how many files were processed and how many were valid ballots.
    
    External Sources Used:
        retrieve_ballots():
            * https://www.geeksforgeeks.org/python/python-list-files-in-a-directory/#using-the-glob-method-to-get-all-files-in-a-directory
            * https://www.geeksforgeeks.org/python/how-to-use-glob-function-to-find-files-recursively-in-python/
            
        validate_votes(votes):
            * https://docs.python.org/3/builtins/stdtypes.html#types-set
        
        find_plus_patterns(image):
            * https://stackoverflow.com/questions/21338431/finding-the-position-of-an-object-in-an-image
            * https://pillow.readthedocs.io/en/stable/reference/Image.html?utm_source
            * https://docs.python.org/3/howto/sorting.html?utm_source
            * Reuses SG2's (x, y) upper-left pixel coordinate convention.
        
    Central Data Structures:
        ballot_paths (list[Path]): The paths of each ballot found with a valid name in the directory.
        locations (list[(x,y)]): The coordinate locations of the four patterns aligned to form a square. The order
                                 is top-left, top-right, bottom-left, bottom-right.
        ballot_array (ndarray): The pixels of the black and white ballot.
        
        Global Data Structures:
            * BOX_OFFSETS (dict[str, tuple[int, int]]): Maps each ballot answer to its (row, column) pixel offset.
            * rows (list[int]): The row pixel offsets of each answer on both the left and right column.
            * left (list[str]): Each answer in the left column of the ballot.
            * right (list[str]): Each answer in the right column of the ballot.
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

    # Convert the paths returned by glob into a sorted list.
    temp = []
    for p in program_directory.glob(
        "BALLOT[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9].[Pp][Nn][Gg]",
        case_sensitive=True
    ):
        if p.is_file():
            temp.append(p)

    ballot_paths = sorted(temp)

    # Check if any ballot files were found
    if not ballot_paths:
        end_sequence("No ballot files were found.")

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
        output_file (file): Open .txt file.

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
            SG3 assignment specification.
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

def report_to_both(message, output_file):
    """Print the same text to screen and .txt.

    Args:
        message (str): The text to report.
        output_file (file): Open output file.
    Returns:
        None.
    Globals:
        None.
    """
    print(message)
    print(message, file=output_file)


def prepare_ballot_image(image, filename, output_file):
    """Check actual 0/255 pixel values and supply a Pillow L image to Step 3.

    Args:
        image (PIL.Image): Image read from the ballot PNG.
        filename (str): Source file name for error reporting.
        output_file (file): Open .txt.
    Returns:
        Pillow L image if entirely black and white with proper dimensions;
        otherwise None after reporting an error.
    Globals:
        np, validate_grayscale, report_to_both.
    Notes:
        RGBA, RGB, P, and 1 images are checked BEFORE grayscale conversion;
        RGBA pixels must be fully opaque. The original PNG is never modified.
    """
    if image.mode == "L":
        pixels = np.asarray(image)
        black_mask = pixels == 0
        white_mask = pixels == 255
    elif image.mode in ("RGB", "RGBA", "P", "1"):
        # Read visible pixel colors; reject transparent and intermediate colors.
        rgba = np.asarray(image.convert("RGBA"))
        colors = rgba[:, :, :3]
        opaque = rgba[:, :, 3] == 255
        black_mask = np.all(colors == 0, axis=2) & opaque
        white_mask = np.all(colors == 255, axis=2) & opaque
    else:
        report_to_both(f"{filename}: Unsupported image mode {image.mode}.",
                       output_file)
        return None

    black_count = int(np.count_nonzero(black_mask))
    white_count = int(np.count_nonzero(white_mask))
    other_count = image.width * image.height - black_count - white_count

    if other_count != 0:
        report_to_both(f"{filename}: Is NOT completely black and white.",
                       output_file)
        report_to_both(
            f"Black (0): {black_count}; White (255): {white_count}; "
            f"Other: {other_count}", output_file
        )
        return None

    if image.size != (1700, 2200):
        report_to_both(f"{filename}: Image size {image.size} is invalid; "
                       "expected (1700, 2200).", output_file)
        return None

    grayscale = image.convert("L")
    if not validate_grayscale(np.asarray(grayscale)):
        report_to_both(f"{filename}: Image failed grayscale verification.",
                       output_file)
        return None
    return grayscale


# Scott Smith - Boxed-plus detection and alignment.
# Boxed-plus search adapted from Cody Wille's SG2 pattern-detection code.
PATTERN_SIZE = 13
BLACK = 0
WHITE = 255


def find_plus_patterns(image):
    """ Find all exact 13 x 13 boxed-plus patterns, including matches
        that touch an edge of the image, without changing the image.
        
    Args:
        image (PIL image): Image of black and white ballot.
    Returns:
        locations (list[(x,y)]): List of (x, y) upper-left coordinates for every exact match.
    Globals:
        Image, PATTERN_SIZE, BLACK, WHITE.
    Sources:
        https://stackoverflow.com/questions/21338431/finding-the-position-of-an-object-in-an-image
        https://pillow.readthedocs.io/en/stable/reference/Image.html?utm_source
        https://docs.python.org/3/howto/sorting.html?utm_source
        Reuses SG2's (x, y) upper-left pixel coordinate convention.
    """
    
    width, height = image.size
    locations = []

    # Pattern adapted from Cody Wille's SG2 boxed-plus search.
    #  Every black and white pixel
    with Image.new("L", (PATTERN_SIZE, PATTERN_SIZE), WHITE) as pattern:
        pixels = pattern.load()
        middle = PATTERN_SIZE // 2
        last = PATTERN_SIZE - 1

        for i in range(PATTERN_SIZE):
            # Black border of the box.
            pixels[i, 0] = BLACK
            pixels[i, last] = BLACK
            pixels[0, i] = BLACK
            pixels[last, i] = BLACK

            # Black horizontal and vertical arms of the plus sign.
            pixels[middle, i] = BLACK
            pixels[i, middle] = BLACK

        expected_pixels = pattern.tobytes()

    # Check every position where the full pattern fits, including boundaries.
    image_pixels = image.load()
    for y in range(height - PATTERN_SIZE + 1):
        for x in range(width - PATTERN_SIZE + 1):
            # Five required black pixels provide a quick early rejection.
            if (image_pixels[x, y] != BLACK or
                    image_pixels[x + last, y] != BLACK or
                    image_pixels[x, y + last] != BLACK or
                    image_pixels[x + last, y + last] != BLACK or
                    image_pixels[x + middle, y + middle] != BLACK):
                continue

            with image.crop((x, y, x + PATTERN_SIZE,
                             y + PATTERN_SIZE)) as section:
                if section.tobytes() == expected_pixels:
                    locations.append((x, y))

    return locations


def patterns_form_square(locations):
    """ Check that four boxed-plus patterns make two horizontal rows
        and two vertical columns, as SG3 Step 4 describes.
    Args:
        locations (list[(x,y)]): list of (x, y) upper-left pattern coordinates.
    Returns:
        True if all four positions are aligned correctly; else False.
    """
   
    # Alignment is checked.
    # As two rows and two columns; equal side lengths are not specified.
    if len(locations) != 4:
        return False

    ordered = sorted(locations, key=lambda position: (position[1], position[0]))
    top_left, top_right, bottom_left, bottom_right = ordered

    return (top_left[1] == top_right[1] and
            bottom_left[1] == bottom_right[1] and
            top_left[0] == bottom_left[0] and
            top_right[0] == bottom_right[0] and
            top_left[0] < top_right[0] and
            top_left[1] < bottom_left[1])


def check_ballot_patterns(image, filename, output_file):
    """ Finds the locations of the four plus patterns arranged in a square. If none
        are found, failures are reported. Does not end SG3 or close the output
        file; main() handles that.
        
    Args:
        image (PIL image): Image of black and white ballot.
        filename (string): name of this ballot file (for error messages).
        output_file (file): open, writable .txt file object.
    Returns:
        locations (list[(x,y)]): The coordinate locations of the four patterns aligned to form a square. The order
                                 is top-left, top-right, bottom-left, bottom-right.
        None: Returned if patterns are invalid.
    Globals:
        PATTERN_SIZE; find_plus_patterns, patterns_form_square.
    """
    
    locations = find_plus_patterns(image)
    count = len(locations)

    if count != 4:
        messages = [
            f"{filename}: Expected exactly 4 boxed-plus patterns; found {count}.",
            f"Pattern upper-left positions (each {PATTERN_SIZE} x "
            f"{PATTERN_SIZE} pixels): {locations if locations else 'none'}"
        ]
    elif not patterns_form_square(locations):
        messages = [
            f"{filename}: Four boxed-plus patterns are NOT aligned in two "
            "horizontal rows and two vertical columns.",
            f"Pattern upper-left positions (each {PATTERN_SIZE} x "
            f"{PATTERN_SIZE} pixels): {locations}"
        ]
    else:
        # Can use the first position as the upper-left reference point.
        return sorted(locations, key=lambda position: (position[1], position[0]))

    # Failure : both the screen and the text file must say why.
    for message in messages:
        print(message)
        print(message, file=output_file)
    return None


def main():
    """ This program searches the current directory for BALLOT########.PNG
        files, checks black-and-white pixels, finds four boxed-plus markers,
        checks marker alignment, reads marked choices, validates ballots,
        and saves results to BallotOutput.txt.
        
    Globals:
        Calls each step's helper functions and reads BOX_OFFSETS.
    """
    print("SG3 - Counting Ballots (CS 4500)")
    print("This program searches the current directory for BALLOT########.PNG")
    print("files, checks black-and-white pixels, finds four boxed-plus markers,")
    print("checks marker alignment, reads marked choices, validates ballots,")
    print("and saves results to BallotToOutput.txt.\n")

    ballot_paths = retrieve_ballots()
    total_processed = 0
    valid_ballots = 0

    # Open the output file once, and keep it open until the end sequence.
    with open("BallotOutput.txt", "w", encoding="utf-8") as output_file:
        for index, path in enumerate(ballot_paths):
            filename = path.name
            last_ballot = index == len(ballot_paths) - 1
            total_processed += 1
            print(f"\nProcessing {filename}...")

            try:
                with Image.open(path) as image:
                    # Step 2: Check pixel values before changing image mode.
                    gray_image = prepare_ballot_image(image, filename,
                                                      output_file)
                    if gray_image is None:
                        if last_ballot:
                            input("Press ENTER to end the program.")
                            return
                        continue

                    # Scott's :Reject wrong count or alignment.
                    locations = check_ballot_patterns(gray_image, filename,
                                                      output_file)
                    if locations is None:
                        if last_ballot:
                            input("Press ENTER to end the program.")
                            return
                        continue

                    # Step 5: Scott uses (x,y); Klara expects (row,column).
                    upper_left_x, upper_left_y = locations[0]
                    top_left_row_col = (upper_left_y, upper_left_x)
                    ballot_array = np.asarray(gray_image)

                    # Reject impossible sample locations rather than crashing.
                    if any(not (0 <= upper_left_y + dr < ballot_array.shape[0]
                                and 0 <= upper_left_x + dc < ballot_array.shape[1])
                           for dr, dc in BOX_OFFSETS.values()):
                        report_to_both(
                            f"{filename}: Voting box coordinates fall outside "
                            "the image; ballot cannot be counted.", output_file
                        )
                        if last_ballot:
                            input("Press ENTER to end the program.")
                            return
                        continue

                    votes = process_votes(ballot_array, filename,
                                          top_left_row_col, BOX_OFFSETS,
                                          output_file)

                    #  Vote-rule result 
                    validation = validate_votes(votes)
                    report_to_both(validation, output_file)
                    if validation == "VALID":
                        valid_ballots += 1

            except (OSError, ValueError) as error:
                report_to_both(f"{filename}: Could not process ballot: {error}",
                               output_file)
                if last_ballot:
                    input("Press ENTER to end the program.")
                    return

        #  ENTER and close with final report
        final_report(total_processed, valid_ballots, output_file)


if __name__ == "__main__":
    main()
