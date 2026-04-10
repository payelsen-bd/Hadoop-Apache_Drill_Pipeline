#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys, math
from datetime import datetime, timedelta
from random import Random

LOCATIONS = ["Dhaka","Chattogram","Sylhet","Rajshahi","Khulna","Barishal","Rangpur","Mymensingh"]
MONTH_FACTOR = [0.95,0.92,0.90,0.93,1.00,1.05,1.08,1.10,1.03,0.98,0.96,0.94]
BASE_TEMP = [19,21,25,28,30,31,32,32,31,29,25,21]

def clamp(v, lo, hi): return lo if v < lo else hi if v > hi else v
def next_normal(r, mu=0, sigma=1):
    u1, u2 = r.random(), r.random()
    return mu + sigma*((-2*math.log(u1))**0.5)*math.cos(2*math.pi*u2)
def gamma_sample(r, k=1.0, theta=1.0):
    if k < 1: return gamma_sample(r,k+1,theta)*r.random()**(1/k)
    d, c = k-1/3, 1/math.sqrt(9*k-3)
    while True:
        z = next_normal(r)
        if z > -1/c:
            v=(1+c*z)**3
            u=r.random()
            if u<1-0.0331*z**4 or math.log(u)<0.5*z*z+d*(1-v+math.log(v)):
                return d*v*theta

def gen(rows, meters, start, freq, seed):
    r=Random(seed)
    meters_id=[f"MTR{str(i).zfill(6)}" for i in range(meters)]
    ts=start
    out=sys.stdout
    wrote=0
    while wrote<rows:
        m_i=ts.month-1
        hod=ts.hour; dow=ts.weekday()
        diurnal=0.7+0.6*math.sin((hod-14)*math.pi/12)+0.15*next_normal(r,0,1)
        temp=BASE_TEMP[m_i]+next_normal(r,0,1.2)
        hum=clamp(60+15*next_normal(r,0,1),35,98)
        rain=0.0
        if m_i in [5,6,7,8] and r.random()<0.25:
            rain=max(0.0,gamma_sample(r,1.2,MONTH_FACTOR[m_i]*0.8)-0.6)
        for mid in meters_id:
            loc=r.choice(LOCATIONS)
            base=0.4+0.2*r.random()+0.3*MONTH_FACTOR[m_i]
            weather=0.02*max(0,temp-26)+0.004*(hum-60)+0.01*rain
            kwh=max(0.02,base+diurnal*0.25+weather+next_normal(r,0,0.05))
            volt=230+next_normal(r,0,4)
            pf=clamp(0.85+0.1*next_normal(r,0,1),0.6,1.0)
            kw=kwh*(60/freq)
            cur=max(0.1,(kw*1000)/(clamp(volt,180,260)*pf))
            out.write(f"{ts:%Y-%m-%d %H:%M:%S},{mid},{loc},{kwh:.4f},{volt:.1f},{cur:.2f},{pf:.3f},{temp:.1f},{int(hum)},{rain:.2f},{dow},{hod}\n")
            wrote+=1
            if wrote>=rows: break
        ts+=timedelta(minutes=freq)

def main():
    for line in sys.stdin:
        if not line.strip(): continue
        sdt, rows, meters, freq, seed=line.strip().split("\t")
        gen(int(rows),int(meters),datetime.strptime(sdt,"%Y-%m-%d %H:%M:%S"),int(freq),int(seed))

if __name__=="__main__": main()
