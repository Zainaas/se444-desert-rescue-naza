import os
import sys
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from agent.drone import RescueDrone
from world.desert_map import DesertMap

for seed in range(1000, 1020):
    drone = RescueDrone(DesertMap.generate(seed))
    result=drone.search()

    drone2=RescueDrone(DesertMap.generate(seed))
    drone2.risk_aware=True
    result2=drone2.search()

    print(seed, "| baseline:", result, "| bonus:", result2)