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


def main():
    ...

if __name__ == "__main__":
    main()