### Simulation Setup  
![uml.svg](uploads/2d3e040da07c81d4212c692376902329/uml.svg)

-------------  

### Real World Setup (Vicon)  
![uml2.svg](uploads/7e4b359beea024b5b63a7f9545ee39ef/uml2.svg)

------------

### Simulation with Backtracker 
![plantuml_1_.svg](uploads/6bbc9758ed1f769436a359518cfc05af/plantuml_1_.svg)


<details><summary>Plantuml</summary>

```plantuml

@startuml


object ros_simulator { 
 package: ros_simulators
}

object controller_node {
 package: ros_estimators
}

object car_track_visualizer_node {
 package: car_track_visualizer
}

object estimation_node {
 package: estimation_node
}

object crash_detector_node {
 package: crash_detector_node
}
object backtracker_node {
 package: backtracker_node
}
object input_filter_node {
 package: input_filter_node
}

object estimation_node {
 package: estimation_node
}
ros_simulator -> estimation_node: ros_simulator/vicon
estimation_node -> controller_node: estimation_node/best_state

ros_simulator ..> car_track_visualizer_node: ros_simulator/gt_state
estimation_node ..> car_track_visualizer_node: estimation_node/best_state

estimation_node -> crash_detector_node: estimation_node/best_state
estimation_node -> backtracker_node: estimation_node/best_state

controller_node -> input_filter_node: control_input
crash_detector_node --> backtracker_node: collision

backtracker_node --> input_filter_node: emergency_input
input_filter_node -> ros_simulator: ros_simulator/control_input

@enduml
```

```plantuml
mainframe Car Namespace

object ros_simulator { 
 package: ros_simulators
}

object controller_node {
 package: ros_estimators
}

object car_track_visualizer_node {
 package: car_track_visualizer
}

object estimation_node {
 package: estimation_node
}

ros_simulator --> estimation_node: ros_simulator/vicon
controller_node --> ros_simulator: ros_simulator/control_input
estimation_node --> controller_node: estimation_node/best_state

ros_simulator --> car_track_visualizer_node: ros_simulator/gt_state
estimation_node --> car_track_visualizer_node: estimation_node/best_state
```



<!-- 
```plantuml
@startuml


object ros_simulator { 
 package: ros_simulators
}

object controller_node {
 package: ros_estimators
}

object car_track_visualizer_node {
 package: car_track_visualizer
}

object estimation_node {
 package: estimation_node
}

ros_simulator --> estimation_node: ros_simulator/vicon
controller_node --> ros_simulator: ros_simulator/control_input
estimation_node --> controller_node: estimation_node/best_state

ros_simulator --> car_track_visualizer_node: ros_simulator/gt_state
estimation_node --> car_track_visualizer_node: estimation_node/best_state


@enduml
```





</details>
-->
