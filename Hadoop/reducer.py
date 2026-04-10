#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys

HEADER="timestamp,meter_id,location,energy_consumption_kWh,voltage_V,current_A,power_factor,temperature_C,humidity_pct,rainfall_mm,day_of_week,hour"

def main():
    wrote=False
    for line in sys.stdin:
        if not line.strip(): continue
        if not wrote:
            print(HEADER)
            wrote=True
        print(line.rstrip("\n"))

if __name__=="__main__": main()
