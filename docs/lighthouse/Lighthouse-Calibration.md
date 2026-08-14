This page outlines how to calibrate the Lighthouse positioning system. _Calibration_ in this context means finding the pose of the base station(s) relative to the track and the intrinsic parameters of the base station(s).

Calibration can be performed using the `ros_lighthouse_calibration` package. The package contains a launch file that starts the calibration node.

> **[Documentation index](../SUMMARY.md)** — full table of contents (this was the wiki sidebar).

## Understanding Calibration

The calibration of the Lighthouse system consists of the position and rotation of the base station, , $p_{\text{bs}}$ and $R_{\text{bs}}$, with respect to the world reference frame. Further, two factory-calibrated offsets of the light planes $\delta t_1, \delta t_2$ are received from the base station's data stream.

Lighthouse angles received at $n_\text{cal}$ static known positions $p_i \in \mathbb R^2$, $i = 1, \ldots, n_\text{cal}$, are recorded and averaged over the four photodiode sensors $\bar \alpha_{i,l} = (\sum_{k} \alpha_{i,k,l})/k$, for both light planes $l \in \{ 1, 2 \}$.

Then, we solve the optimization problem minimizing the mean squared error between the angle measurements $\bar \alpha_i = \left[ \bar \alpha_{i, 1}, \bar \alpha_{i, 2} \right]^\top$ and the expected measurements from the [Lighthouse sensor model](../lighthouse-sensor-model.md):

$`
\min_{(\Phi, p_{\mathrm{bs}})} \sum_{i = 1}^{n_\text{cal}} \left\|\left\|\bar \alpha_i - \alpha_i(\Phi, p_{\mathrm{bs}}, p_i)\right\|\right\|^2
`$,

where $\Phi = (\varphi_1, \varphi_2, \varphi_3)^\top$ as $R_{\mathrm{bs}} = R_z(\varphi_3) R_y (\varphi_2) R_x (\varphi_1)$.

## Methods to Calibrate

There are three methods to calibrate the system:

- **[Fully manual](#fully-manual-calibration)**: The user enters the coordinates of the points on the fly. This is the most tedious method and can be error-prone, but it is the most flexible.
- **[Track coordinates from a YAML](#track-coordinates-from-a-yaml)**: The coordinates are loaded from a YAML file and the ROS parameter server. The user only needs to confirm the start of each measurement.
- **[Full measurements from a YAML](#full-measurements-from-a-yaml)**: If calibration has been performed, but for some reason the solver did not succeed, a full measurement can be loaded from a YAML file and the solver is invoked again.

**It is recommended to use method 2**

### Prerequisites

1. Power on the base station(s) and the place the Lighthouse deck inside the calibration tool. A car must be connected to the Lighthouse deck to provide power. Make sure that the red LED on the Lighthouse positioning deck turns **off** when turning on the power on the PCB.
2. Make sure that you have a connection to the car. Use the car's web interface to set the correct IP and port of your host computer.
3. Move the car into the field of view of all base stations. For best results, place the car in the center of the field of view.

### Fully Manual Calibration

1. Make sure you followed the [prerequisites](#prerequisites).
2. Launch the calibration node using the launch file, overriding the default arguments:
```console
roslaunch ros_lighthouse_calibration lighthouse_calib.launch use_config:=false
```
3. Wait for the intrinsic parameters of the base station to be received. This can take up to a minute. For this step, the calibration tool can be placed arbitrarily in the field of view of the base stations, but for best results, place it in the center of the field of view.
4. Once finished, the calibration node will ask for the number of points. Enter the number of points you want to use for calibration.
5. For each point:
  - Move the calibration tool to the desired position, such that the center of the tool is at the desired position. The orientation does not matter.
  - Enter the $x$ coordinate in the track frame, press _Enter_.
  - Enter the $y$ coordinate in the track frame, press _Enter_.
  - Wait for the measurements to be taken. Repeat with the next point as soon as the calibration node moves on.
6. The calibration node will output the calibration data and the measurement model.
7. Copy the [measurement model](#example-measurement-model) to `estimator.yaml` under the list of sensors.


### Track Coordinates from a YAML

1. Make sure you followed the [prerequisites](#prerequisites).
2. Open the `lighthouse_calibration.yaml` file and edit the `lighthouse_calibration/points` list. Add the coordinates of the points you want to use for calibration. For the DEMO_TRACK, the a [grid with coordinates](#known-calibration-positions) is available.
3. Specify the base station(s) IDs you want to receive data from in `lighthouse_calibration/base_stations`.
```yaml
lighthouse_calibration:
  base_stations: ["bs0", "bs1"]
  bs0:
    id: 0
  bs1:
    id: 1
```
4. Make sure to have the `id` field set correctly to the _channel number_ of the base station. If you are not sure which channels to use, leave `base_stations` empty (`base_stations: []`) and the calibration node will auto-detect the base stations.
5. Make sure that the base stations you want to calibrate have no `angles` field in the YAML. If there is an `angles` field, the calibration node will skip directly to the solver.
6. Launch the calibration node using the launch file:
```console
roslaunch ros_lighthouse_calibration lighthouse_calib.launch
```
7. Wait for the intrinsic parameters of the base station(s) to be received. This can take up to a minute. For this step, the calibration tool can be placed arbitrarily in the field of view of the base stations, but for best results, place it in the center of the field of view.
8. Follow the instructions on the screen. Move the car in-between positions and confirm the start of each measurement with `Enter`.
9. The calibration node will output the calibration data and the measurement model.
10. Copy the [measurement model](#example-measurement-model) to `estimator.yaml` under the list of sensors.

### Full Measurements from a YAML

This method is useful if the calibration node failed to solve the optimization problem. In that case, the calibration node will output a YAML file with the full measurements.

1. Copy the YAML data from the terminal output into `lighthouse_calibration.yaml`.
2. Run the calibration node using the launch file:
```console
roslaunch ros_lighthouse_calibration calibrate.launch
```
3. If the solver fails again, consider changing the initial conditions in the YAML file.
```yaml
lighthouse_calibration_node:
  [...]
  initial_condition:
    [...] # modify the position and rotation angles
```

## Troubleshooting

### "Receiving Calibration Bit Stream" is Taking Too Long

In the beginning, the calibration node will wait for the base station(s) to send the _intrinsic_ calibration data, that is the factory calibrated offsets of the light planes.

This is performed by parsing the additional bits modulated on the bit stream. Currently, **each bit needs to be received**, which means that each dropped Lighthouse frame will mean that the parsing needs to start over.

To resolve this issue:

* Receive the bit stream from each base station separately: unplug all base stations but one after the detection phase.
* Place the calibration tool so that the received rate of frames is 100Hz (perfect visiblity for that base station).
* Wait for the intrinsics to be received for that base station.
* Repeat for the other base stations.

After all the intrinsics have been received, plug all base stations back in. For the calibration points, not all frames need to be received and lower rates are acceptable.


## Example Measurement Model

The following is an example of what the output measurement model of the calibration node looks like. Copy the model to `estimator.yaml` under the list of sensors.

```yaml
  lighthouse:
    sensor_pos:
      value: [[0.035, 0.02, 0.035, 0.02], [0.015, 0.015, -0.015, -0.015]]
    key: lighthouse
    base_stations: ["bs0"]
    bs0:
      bs_ID: 0
      R:
        value: [[0.000101, 0.0001, 0.0001, 0.0001], [0.0001, 0.000101, 0.0001, 0.0001], [0.0001, 0.0001, 0.000101, 0.0001], [0.0001, 0.0001, 0.0001, 0.000101]]
      P_bs:
        value: [[0.423652], [0.449405], [1.99268]]
      R_bs:
        value: [[-0.0939952, 0.993122, -0.0698045], [-0.0609725, -0.0757257, -0.995263], [-0.993704, -0.0892937, 0.067671]]
      dt1: -0.0508728
      dt2: 0.0464478
```

## Known Calibration Positions

### DEMO_TRACK

![DEMO_TRACK](../img/lighthouse/demo_track_grid.png)
