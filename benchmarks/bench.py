import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fractions import Fraction as F
from kinvas_lab import *
print("episodes",episodes())
for k,v in SIM.items(): print(k,float(v),float(implied_successes(v,1200)),is_integer(implied_successes(v,1200)))
print("sim gain pts",float(gain_points(SIM["both"],SIM["rgb"])),"rel",float(relative_gain(SIM["both"],SIM["rgb"])*100),"failcut",float(failure_cut(SIM["both"],SIM["rgb"])*100))
print("ablation overlap pts",float(ablation_overlap()))
print("real gain",float(gain_points(REAL["kinvas"],REAL["rgb"])),"ratio",float(REAL["kinvas"]/REAL["rgb"]),"failcut",float(failure_cut(REAL["kinvas"],REAL["rgb"])*100))
print("real implied /27",float(implied_successes(REAL["kinvas"],27)),float(implied_successes(REAL["rgb"],27)))
print("cube/apple equal",cube_apple_equal_weight())
print("per-token both/2 vs rgb",float(per_token(SIM["both"],2)),float(SIM["rgb"]))
print("wilson toy 22/27",wilson(22,27),"11/27",wilson(11,27))
print("wilson sim 534/1200",wilson(534,1200),"332/1200",wilson(332,1200))
