"""Exact-arithmetic census of Kinvas-WAM reported numbers (arXiv:2612.44926).

The arXiv abstract contains no numerical results. Figures below come from a
secondary summary of the full text (alphaXiv) and are treated as reported
inputs to audit for arithmetic consistency, not as independently verified.
All toy models are labelled as toys.
"""
from fractions import Fraction as F
import math

# RoboLab-120: 120 tasks x 10 episodes (secondary summary)
TASKS, EPS = 120, 10
SIM = {"rgb": F(277,10), "condition": F(378,10), "predict": F(348,10), "both": F(445,10)}  # %
REAL = {"kinvas": F(82), "rgb": F(393,10)}  # % over 5 real tasks
REAL_TRIALS_REPORTED = 27  # per method, secondary summary

def episodes(): return TASKS*EPS
def implied_successes(pct, n): return F(pct)*n/100
def is_integer(fr): return fr.denominator == 1
def gain_points(a,b): return a-b
def relative_gain(a,b): return (a-b)/b
def failure_cut(a,b): return (a-b)/(100-b)
def ablation_overlap():
    return (SIM["condition"]-SIM["rgb"])+(SIM["predict"]-SIM["rgb"])-(SIM["both"]-SIM["rgb"])
def wilson(k,n,z=1.96):
    if n==0: raise ValueError
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d
    h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return (max(0.0,c-h)*100, min(1.0,c+h)*100)
def per_token(pct, token_multiple): return F(pct)/token_multiple
def cube_apple_equal_weight():
    # subtask % from secondary summary, equal weight toy
    kinvas=[F(100),F(100),F(80),F(80)]; rgb=[F(80),F(40),F(80),F(20)]
    return sum(kinvas)/4, sum(rgb)/4
def remaining_task_mean(reported_mean, known_subtask_mean, known_weight):
    """Toy: reported = w*known + (1-w)*rest  -> rest."""
    w=F(known_weight); return (F(reported_mean)-w*F(known_subtask_mean))/(1-w)
