import os
import sys
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from agent.drone import RescueDrone
from world.desert_map import DesertMap

drone = RescueDrone(DesertMap.generate(1019))
result=drone.search()
print(result)

drone2=RescueDrone(DesertMap.generate(1019))
drone2.risk_aware=True
result2=drone2.search()
print(result2)