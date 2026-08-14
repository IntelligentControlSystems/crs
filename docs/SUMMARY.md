# Documentation Index

This page is the former GitLab wiki sidebar, kept as the table of contents for the exported documentation.

The pages below were exported from the CRS wiki at `https://gitlab.ethz.ch/ics/crs/-/wikis/home` (August 2026). Wiki links were rewritten to relative paths; a handful of links that were already dead in the wiki are left untouched.

[Home](README.md)

##### Getting Started

- [Installation](getting_started/Installation.md)
- [First Steps](getting_started/First-Steps.md)
- [Folder Structure](getting_started/Folder-Structure.md)
- [Experiments](getting_started/experiments.md)
- [Overview](getting_started/Overview.md)

---

##### CRS

- [Dynamic Models](Dynamic-Models.md)
  - [Pacejka Model](pacejka-model.md)
  - [Kinematic Model](kinematic-model.md)
  - [Parafoil 4-DoF Model](Parafoil-4-Dof-Model.md)
  - [Rocket 6-DoF Model](Rocket-6-Dof-Model.md)
- [Sensor Models](Sensor-Models.md)
  - [Vicon Sensor Model](vicon-sensor-model.md)
  - [IMU Sensor Model](imu-sensor-model.md)
  - [Wheel Encoders](Wheel-Encoders.md)
  - [Lighthouse](lighthouse-sensor-model.md)
- [Estimators](Estimators.md)
  - [Lowpass Filter](lowpass-filter.md)
  - [EKF](ekf.md)
  - [Square Root EKF](sqrt-ekf.md)
  - [MHE](MHE.md)
- [Controllers](Controllers.md)
  - [PID](PID-controller.md)
  - [Feedforward Feedback](FF_FB-controller.md)
  - [MPCC](Pacejka-MPCC-controller.md)
  - [Safety Filter](Safety-Filter.md)
  - [Rocket Controller](Rocket-Controller.md)
  - [Joystick](Joystick.md)
  - [Solvers](MPC_Solvers.md)

##### ROS4CRS

- [Structure](Ros-Structure.md)
- [Dependency Reduction](dependency-reduction.md)
- [Estimators](Ros-Estimators.md)
  - [EKF](ROS-EKF.md)
  - [Square Root EKF](ROS-SQRT-EKF.md)
  - [MHE](ROS-MHE.md)
- [Controllers](Ros-Controllers.md)
  - [Directory Structure](ros_controllers-dir-struct.md)
  - [MPC](ROS-MPC.md)
  - [Last Reference Point](last_reference_point_visualizer.md)
  - [Safety Filter](ROS-Safety-Filter.md)
  - [Python Controllers](Ros-Controllers-Python.md)
    - [Zero-order GP-MPC](Ros-Controllers-Python-zoGPMPC.md)
- [Simulators](ros-simulators.md)
- [MPC Autotuner](MPC-Autotuner.md)
- [Wi-Fi Communication](Wi-Fi-Communication.md)
- [Track Manager](track-manager.md)
- [Backtrackers](backtrackers.md)
  - [Linear Backtracker](linear-backtracker.md)
- [Configuration Overview](configuration_overview.md)

##### ROS_IO

- [Qualisys Car State Converter](ros_io/Qualisys-Car-State-Converter.md)

##### Scripts

- [System Identification](scripts/System-Identification.md)
- [Track Generation](track-generation.md)
- [Estimator Evaluation](estimator-evaluation.md)

---

##### [Development](development/Development-Setup.md)

- [Coding Guidelines](development/Guidelines.md)
- [Visualization](development/Visualization.md)
- [Debugging C/C++ code in ROS](development/Debugging-C-and-C++-ROS-Code.md)
- [Development Container](development/Development-Container.md)
- [Tools for ROS bags](development/Tools-for-ROS-bags.md)
- [Adapting the clock rate](development/Adapting-the-clock-rate.md)
- [A Guide to CMakeLists](development/How-to-write-a-CMakeLists.txt.md)
- [Tuning](development/Tuning.md)
  - [Controller Tuning GUI](development/Controller-tuning-using-rqt_reconfigure.md)
  - [Controller Parameters](development/Controller-Parameters.md)
  - [Model Parameters](development/Model-Parameters.md)

---

##### Hardware Documentation

- [Car Manual](crs-for-cars/Car-Manual.md)
  - [How to build Chronos](crs-for-cars/how-to-build-a-chronos-car.md)
  - [Hardware Manual](crs-for-cars/hardware-manual.md)
  - [Firmware](crs-for-cars/Car-Firmware.md)
  - [Low-level Controllers](crs-for-cars/Lowlevel-Controllers.md)
  - [Steer Calibration](Steer-Calibration.md)
  - [Steer Controller Tuning](crs-for-cars/Steer-Controller-Tuning.md)
  - [Configuration Interface](crs-for-cars/Car-Configuration-Interface.md)
  - [Time Synchronization](Time-Synchronization.md)
  - [Troubleshooting](crs-for-cars/Car-Troubleshooting.md)
- [Motion Capture Systems](Motion-Capture-Systems.md)
  - [Qualisys System](qualisys/Qualisys-Overview.md)
  - [Lighthouse System](lighthouse/Lighthouse-Overview.md)
    - [Calibration](lighthouse/Lighthouse-Calibration.md)
- Rocket
  - [Rocket Qualisys Configuration](Rocket-Setup.md)
  - [Rocket Host/GCS Laptop setup](Rocket-GCS/Host-Laptop-Setup.md)
  - [Launching the Rocket](Rocket-Startup.md)
  - [Multi-arch Docker building and Deployment](Multi-arch-Docker-build-and-image-transfer-via-on-robot-registry.md)
  - [Time Sync with Internet or local NTP](Time-Synchronization-with-Internet-or-a-local-NTP-server.md)

---

##### [Tutorials](Tutorials.md)

- [Adding a new Model](adding-new-model.md)
- [Ros Parameters](ros-parameters.md)
- [Register a component in the ros wrapper](register-component.md)
- [Adding a new Estimator](Tutorials/Adding-a-new-Estimator.md)

1. Adding New Models to CRS
   1. [Adding a Dynamic Model](Tutorials/adding_new_models_to_crs/Adding-a-Dynamic-Model.md)
   2. [Adding a Sensor model](Tutorials/adding_new_models_to_crs/Adding-Sensor-Models.md)
   3. [Adding Messages for our Models](Tutorials/adding_new_models_to_crs/Adding-Messages-for-our-Models.md)
2. Creating a ROS Simulator
   1. [Creating a barebones ROS simulator](Tutorials/creating_a_ros_simulator/Creating-a-Barebones-ROS-Simulator.md)
   2. [Adding a state publisher](Tutorials/creating_a_ros_simulator/Adding-a-State-Publisher.md)
   3. [Adding a controller that pub'n'subs](Tutorials/creating_a_ros_simulator/Controller-that-Pubs-and-Subs.md)
   4. [Upgrading simulator to pub'n'sub](Tutorials/creating_a_ros_simulator/Simulator-that-Pubs-and-Subs.md)
3. Using the Built in Simulator of CRS **WORK IN PROGRESS**
