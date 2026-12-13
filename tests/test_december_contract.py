import unittest
from unittest.mock import patch
from robot_crash.harness import resume
class Contract(unittest.TestCase):
    def test_smaller_resume_target_is_reported_without_mutation(self):
        with patch('robot_crash.harness.inspect',return_value={'valid':True,'visible_episodes':3}), patch('robot_crash.harness.write_episode') as write:
            for target in (2,True,3.0):
                with self.assertRaisesRegex(ValueError,'Invalid target episode count'):
                    resume('synthetic',target)
            write.assert_not_called()
