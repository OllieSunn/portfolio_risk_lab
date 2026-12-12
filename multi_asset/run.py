import csv
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from inputs import prices
from risk import ASSETS,fake_returns,backtest,simulate,measures

def chart(losses,label):
    var,_,es = measures(losses)
    fig,ax = plt.subplots(figsize=(9,4.7))
    fig.subplots_adjust(top=.76,bottom=.24)
    ax.hist(losses/1000,bins=70,color='#86adba')
    ax.axvline(var/1000,color='#10685f',lw=2,label=f'95% VaR   ${var:,.0f}')
    ax.axvline(es/1000,color='#be4d27',lw=2,label=f'97.5% ES   ${es:,.0f}')
    ax.legend(frameon=False)
    ax.set_xlabel('One-day loss ($ thousands)  /  negative values are gains')
    ax.set_ylabel('Draws')
    ax.spines[:].set_visible(False)
    fig.text(.055,.89,'How large are the losses in the tail?',fontsize=18,weight='bold',color='#152e46')
    fig.text(.055,.81,label+'  /  $1m equal-weight portfolio  /  final 252 daily returns')
    fig.text(.055,.045,'10,000 Gaussian draws, zero drift. The tail mean uses the worst 250 draws. No liquidity adjustment.',fontsize=9)
    fig.savefig('tail.png',dpi=160)

if __name__ == '__main__':
    returns,label = fake_returns(),'Synthetic returns (seed 52)'
    if len(sys.argv)>1:
        p = prices(sys.argv[1], ASSETS, 353)
        returns,label = p[1:]/p[:-1]-1,'Local input'
    with open('summary.csv','w',newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['source','days','VaR95_USD','VaR99_USD','ES975_USD'])
        for days in [1,10]:
            losses = simulate(returns[-252:],np.random.default_rng(90),days)
            writer.writerow([label,days,*measures(losses)])
            if days==1:
                chart(losses,label)
    limit,actual = backtest(returns).T
    print(label,'One-day exceptions:',sum(actual>limit),'of 100')
