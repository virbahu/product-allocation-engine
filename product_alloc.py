import numpy as np
def allocate(total_supply, channels, method="proportional"):
    n=len(channels)
    demands=[c["forecast"] for c in channels]
    total_demand=sum(demands)
    if total_supply>=total_demand:
        return {c["name"]:c["forecast"] for c in channels}
    if method=="proportional":
        ratio=total_supply/total_demand
        alloc={c["name"]:round(c["forecast"]*ratio) for c in channels}
    elif method=="priority":
        channels_sorted=sorted(channels,key=lambda c:-c.get("priority",0))
        alloc={}; remaining=total_supply
        for c in channels_sorted:
            qty=min(c["forecast"],remaining); alloc[c["name"]]=qty; remaining-=qty
    elif method=="margin_weighted":
        weights=[c["forecast"]*c.get("margin",1) for c in channels]
        total_w=sum(weights)
        alloc={channels[i]["name"]:round(total_supply*weights[i]/total_w) for i in range(n)}
    else:
        alloc={c["name"]:total_supply//n for c in channels}
    diff=total_supply-sum(alloc.values())
    if diff!=0: alloc[channels[0]["name"]]+=diff
    return alloc
if __name__=="__main__":
    channels=[{"name":"Retail","forecast":500,"priority":2,"margin":15},
              {"name":"Online","forecast":300,"priority":3,"margin":20},
              {"name":"Wholesale","forecast":400,"priority":1,"margin":8}]
    for method in ["proportional","priority","margin_weighted"]:
        print(f"{method}: {allocate(800,channels,method)}")
