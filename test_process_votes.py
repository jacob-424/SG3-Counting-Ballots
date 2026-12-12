import unittest
import io
from contextlib import redirect_stdout
import numpy as np
from SG3 import process_votes, BOX_OFFSETS


class TestProcessVotes(unittest.TestCase):

    def check_ballot(self, marked, top_left=(10, 20)):
        image = np.full((2200, 1700), 255, dtype=np.uint8)
        row, col = top_left

        for name in marked:
            r, c = BOX_OFFSETS[name]
            image[row + r, col + c] = 0

        output = io.StringIO()
        screen = io.StringIO()

        with redirect_stdout(screen):
            votes = process_votes(
                image, 'BALLOT00000001.png',
                top_left, BOX_OFFSETS, output
            )

        self.assertEqual(screen.getvalue(), output.getvalue())
        self.assertIn('BALLOT NUMBER: 00000001', output.getvalue())
        return votes, output.getvalue()

    def test_blank_ballot(self):
        votes, output = self.check_ballot([])
        self.assertEqual(votes, [])
        self.assertIn('No votes recorded', output)

    def test_single_vote(self):
        votes, output = self.check_ballot(['Red'])
        self.assertEqual(votes, ['Red'])
        self.assertIn('Voted boxes:\nRed\n', output)

    def test_multiple_votes(self):
        votes, _ = self.check_ballot(['Red', 'Blue', 'Monet'])
        self.assertEqual(votes, ['Red', 'Blue', 'Monet'])

    def test_right_column(self):
        votes, _ = self.check_ballot(['Apple', 'Orzo', 'Yes (Right)'])
        self.assertEqual(votes, ['Apple', 'Orzo', 'Yes (Right)'])

    def test_output_labels(self):
        votes, output = self.check_ballot(['Yes (Left)'])
        self.assertEqual(votes, ['Yes (Left)'])
        self.assertIn('Voted boxes:\nYes\n', output)

    def test_shifted_ballot(self):
        votes, _ = self.check_ballot(['Green'], (100, 150))
        self.assertEqual(votes, ['Green'])


if __name__ == '__main__':
    unittest.main()
