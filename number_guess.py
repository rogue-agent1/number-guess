#!/usr/bin/env python3
"""number_guess - Number guessing game."""
import sys,argparse,json,random,math
def binary_search_game(low,high,target):
    guesses=[];lo,hi=low,high
    while lo<=hi:
        mid=(lo+hi)//2;guesses.append(mid)
        if mid==target:break
        elif mid<target:lo=mid+1
        else:hi=mid-1
    return guesses
def main():
    p=argparse.ArgumentParser(description="Number guess")
    p.add_argument("--min",type=int,default=1);p.add_argument("--max",type=int,default=100)
    p.add_argument("--games",type=int,default=100);p.add_argument("--strategy",choices=["binary","random"],default="binary")
    args=p.parse_args()
    optimal=math.ceil(math.log2(args.max-args.min+1))
    results=[]
    for _ in range(args.games):
        target=random.randint(args.min,args.max)
        if args.strategy=="binary":guesses=binary_search_game(args.min,args.max,target)
        else:
            guesses=[];pool=list(range(args.min,args.max+1));random.shuffle(pool)
            for g in pool:
                guesses.append(g)
                if g==target:break
        results.append(len(guesses))
    print(json.dumps({"range":f"{args.min}-{args.max}","strategy":args.strategy,"optimal":optimal,"avg_guesses":round(sum(results)/len(results),2),"max_guesses":max(results)},indent=2))
if __name__=="__main__":main()
