"""Rebuild monthly returns from the package sample. No network calls."""
import csv, hashlib, math, statistics as st
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

def read_prices():
    source = Path(mpl.get_data_path())/'sample_data'/'Stocks.csv'
    if hashlib.sha256(source.read_bytes()).hexdigest() != 'ef6f3bf1a64d5c6c5de702ef154c3fae78fe9df83882ab6bb9c6638bec3cdf47':
        raise ValueError('Different snapshot. Check requirements.txt.')
    with source.open() as f:
        rows = [r for r in csv.DictReader(line for line in f if not line.startswith('#'))
                if r['Date'].endswith('-01') and r['Date'] < '2022-06-01']
    prices = []
    for i,r in enumerate(rows):
        assert r['Date'] == f'{1990+i//12}-{i%12+1:02}-01'
        p = [float(r[k]) for k in ('AAPL','MSFT','ADBE','^GSPC')]
        assert min(p)>0 and all(map(math.isfinite,p))
        prices.append((r['Date'][:7],p))
    return [(date,*[v/u-1 for u,v in zip(prev,cur)]) for (_,prev),(date,cur) in zip(prices,prices[1:])]

def hedge(data):
    market = [r[-1] for r in data]
    basket = [st.mean(r[1:4]) for r in data]
    prior = 0
    losses = []
    for i in range(60,len(data)):
        beta = st.linear_regression(market[i-60:i],basket[i-60:i]).slope
        short = -beta*market[i]
        cost = -0.0005*abs(beta-prior)
        net = basket[i]+short+cost
        var = sorted(losses[-60:])[56] if len(losses)>=60 else None
        flag = int(-net>var) if var is not None else None
        yield (*data[i],beta,basket[i],short,cost,net,-net,var,flag)
        losses.append(-net)
        prior = beta

def summary(rows):
    with open('summary.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['strategy','annual_vol','market_beta','monthly_VaR95','monthly_ES95','worst_return'])
        for name,col in [('Unhedged',6),('Hedged',9)]:
            r=[x[col] for x in rows]
            losses=sorted(-v for v in r)
            out.writerow([name,st.stdev(r)*math.sqrt(12),st.linear_regression([x[4] for x in rows],r).slope,
                          losses[math.ceil(.95*(len(r)-1))],st.mean(losses[-math.ceil(.05*len(r)):]),min(r)])

def attribution(rows):
    worst=min(rows,key=lambda r:r[9])
    print('Worst month',worst[0],'Exceptions',sum(r[-1] or 0 for r in rows),'of',len(rows)-60)
    fig,ax=plt.subplots(figsize=(9,4.9))
    fig.subplots_adjust(left=.21,right=.93,top=.76,bottom=.22)
    values=[v/3 for v in worst[1:4]]+[worst[7],worst[8],worst[9]]
    ax.barh(range(6),values,color=['#257875','#257875','#257875','#cb592e','#cb592e','#152e46'],height=.58)
    ax.set_yticks(range(6),['Apple','Microsoft','Adobe','Index hedge','Cost','Net return'])
    ax.invert_yaxis()
    ax.axvline(0,color='#82919e',lw=.8)
    for i,v in enumerate(values):
        ax.text(v+(.004 if v>=0 else -.004),i,f'{v:+.4%}' if i==4 else f'{v:+.2%}',ha='left' if v>=0 else 'right',va='center')
    ax.set_xlim(-.29,.065)
    ax.xaxis.set_major_formatter(PercentFormatter(1,0))
    ax.spines[:].set_visible(False)
    fig.text(.055,.89,'Why did the hedge add to the loss?',fontsize=19,weight='bold',color='#152e46')
    fig.text(.055,.818,f'{worst[0]}   /   Contributions as % of long capital     •     Equal-weight basket {worst[6]:.2%}     •     S&P 500 {worst[4]:+.2%}')
    fig.text(.055,.065,'Matplotlib Stocks.csv (Yahoo Finance)   /   Worst hedged month, Feb 1995 – May 2022\nSimulated short index exposure. Costs cover hedge turnover only.',fontsize=9,color='#475c6c')
    fig.savefig('attribution.png',dpi=160)
    plt.close(fig)

def exceptions(rows):
    fig,ax=plt.subplots(figsize=(9,4.6))
    fig.subplots_adjust(left=.10,right=.96,top=.76,bottom=.24)
    sample=rows[60:]
    ax.plot([r[10] for r in sample],lw=.85,color='#94abba')
    ax.plot([r[11] for r in sample],lw=1.6,color='#136761')
    points=[i for i,r in enumerate(sample) if r[-1]]
    ax.scatter(points,[sample[i][10] for i in points],s=20,color='#c44e23',zorder=4)
    ax.set_xticks(range(0,len(sample),48),[r[0][:4] for r in sample[::48]])
    ax.yaxis.set_major_formatter(PercentFormatter(1,0))
    ax.spines[:].set_visible(False)
    fig.text(.055,.89,f'Losses crossed the VaR estimate in {len(points)} of {len(sample)} months',fontsize=18,weight='bold',color='#152e46')
    fig.text(.055,.81,'Monthly loss (% of long capital, grey)    /    Prior 60-month 95% VaR (teal)    /    Exceptions (orange)')
    fig.text(.055,.055,'Feb 2000 – May 2022   /   Matplotlib Stocks.csv (Yahoo Finance)   /   Rolling index hedge after costs\nA 5% reference rate is a benchmark. Overlapping estimation windows limit inference.',fontsize=9,color='#475c6c')
    fig.savefig('exceptions.png',dpi=160)
    plt.close(fig)

if __name__=='__main__':
    rows = list(hedge(read_prices()))
    summary(rows)
    attribution(rows)
    exceptions(rows)
