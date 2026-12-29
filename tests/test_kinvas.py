import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import unittest
from fractions import Fraction as F
from kinvas_lab import *

class T(unittest.TestCase):
    def test_episodes(self): self.assertEqual(episodes(),1200)
    def test_only_both_integer(self):
        ints=[k for k,v in SIM.items() if is_integer(implied_successes(v,1200))]
        self.assertEqual(ints,["both"]); self.assertEqual(implied_successes(SIM["both"],1200),534)
    def test_sim_gain(self):
        self.assertEqual(gain_points(SIM["both"],SIM["rgb"]),F(168,10))
        self.assertEqual(relative_gain(SIM["both"],SIM["rgb"]),F(168,277))
        self.assertEqual(failure_cut(SIM["both"],SIM["rgb"]),F(168,723))
    def test_ablation_subadditive(self):
        self.assertEqual(SIM["condition"]-SIM["rgb"],F(101,10))
        self.assertEqual(SIM["predict"]-SIM["rgb"],F(71,10))
        self.assertEqual(ablation_overlap(),F(2,5))
    def test_real_gain(self):
        self.assertEqual(gain_points(REAL["kinvas"],REAL["rgb"]),F(427,10))
        self.assertEqual(REAL["kinvas"]/REAL["rgb"],F(820,393))
        self.assertEqual(failure_cut(REAL["kinvas"],REAL["rgb"]),F(427,607))
    def test_real_27_not_integer(self):
        self.assertFalse(is_integer(implied_successes(REAL["kinvas"],27)))
        self.assertFalse(is_integer(implied_successes(REAL["rgb"],27)))
    def test_cube_apple(self):
        k,r=cube_apple_equal_weight(); self.assertEqual((k,r),(F(90),F(55)))
    def test_per_token(self):
        self.assertLess(per_token(SIM["both"],2), SIM["rgb"])
        self.assertEqual(per_token(SIM["both"],2),F(445,20))
    def test_wilson_overlap_real_toy(self):
        # toy n=27 nearest counts 22 vs 11
        a=wilson(22,27); b=wilson(11,27); self.assertGreater(a[0],b[1]-30)  # sanity bounds
        self.assertTrue(0<=b[0]<b[1]<=100)
    def test_gain_ratio_real_sim(self):
        self.assertEqual(F(427,10)/F(168,10),F(427,168))
    def test_remaining_mean_toy(self):
        # if cube+apple were 2 of 5 equal tasks (w=2/5) at 90, rest mean:
        self.assertEqual(remaining_task_mean(F(82),F(90),F(2,5)),F(230,3))
    def test_rounding_interval(self):
        # 44.5 one decimal -> [44.45,44.55); successes in [533.4,534.6) only 534
        lo=F(4445,100)*12; hi=F(4455,100)*12
        self.assertEqual([n for n in range(530,540) if lo<=n<hi],[534])
if __name__=="__main__": unittest.main()
