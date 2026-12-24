import random
def simulate(questions,options_left,correct=4,wrong=-1,trials=4000,seed=42):
    rng=random.Random(seed); p=1/options_left; totals=[]
    for _ in range(trials):
        totals.append(sum(correct if rng.random()<p else wrong for _ in range(questions)))
    mean=sum(totals)/trials
    return {"mean_score":round(mean,2),"p_net_gain_pct":round(100*sum(t>0 for t in totals)/trials,1),
            "analytical_ev_per_q":round(p*correct+(1-p)*wrong,3)}
def main():
    for label,opts in [("blind guess (4 options)",4),("eliminate 1 (3 left)",3),("eliminate 2 (2 left)",2)]:
        print(label,"20 questions:",simulate(20,opts))
    assert simulate(20,2)["mean_score"]>simulate(20,4)["mean_score"]
    assert simulate(20,4)["analytical_ev_per_q"]==0.25
    print("Self-check passed.")
if __name__=="__main__": main()
