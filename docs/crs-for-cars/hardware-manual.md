> **[Documentation index](../SUMMARY.md)** — full table of contents (this was the wiki sidebar).

# Overview

We have three different models of Wi-Fi enabled RC cars in the lab all of which are from Kyosho. All the models are using the same control PCB (named CRS RC Car PCB) and the same interface method with the RC car actuators.

Please read the [**Manual**](#manual) below on how to set up and use the cars.

**Note** that each time a PCB is placed on a new RC Car a re-calibration of the steering **has** to be made. If this is overlooked the car steering mechanism will be damaged!

# Technical specification

Between the car models there are some parts which are being reused, [drive motor](https://www.brack.ch/kyosho-motor-mini-z-x-speed-v-awd-asf-1036159), steering motor, [steering gears](https://www.hobbyshop.ch/servo-gear-set-kymb010-k.mb010.html), wheels, [screws/nuts](https://www.hobbyshop.ch/schrauben-set-kymb021-k.mb021.html), battery model and differential which makes repairing and system identification easier.

The cars have also been slightly modified to account for the new control PCB and the Vicon markers.

## Mini z Buggy 1:24

![image](../uploads/47ad4afd14cef7366229ddaacde769ac/image.png)

Length: 163 mm Width: 105 mm, height: TBD mm; trace (v) : 86.5 mm; trace (h) : 88.5 mm Wheelbase: 114.5 mm; Tires (v / h): Ø34, 7x16 mm Motor: 130s, [Chassis Type: MB-010](https://www.hobbyshop.ch/mini-z-mb010-4wd-1-24-inferno-mp9-tki3-rtr-k.32091wbk.html)

### Modifications

There are three modifications for the buggy, added wheel encoders (which only exist for the buggy model as of now), <span dir="">reflective marker</span> bracket and helicoil screws for the PCB bracket.

![image](../uploads/d9be06c4657183c8d9278b546d85d2bb/image.png)

The front wheel encoders are mounted using an existing hole on the steering linkage arm where a threaded M2 screw has been added from the bottom. The custom make PCBs are secured with a nut.

The PCB bracket is mounted with two M2.5 screws.

![image](../uploads/d95207a74f4b013ea5573cff49d7132f/image.png)

Remove the back wing, front and back bumper in order to add the <span dir="">reflective marker</span> brackets, the new brackets mount too the existing holes of the car. ![image](../uploads/0a17f4d5fc8dbe057130a37e30a80735/image.png)

## Mini-z AWD

Length: 127.5(M)-135.5mm(L) Width: 65-72mm Height: TBDmm Wheelbase:\
90(M)-98(LL)mm Tread (F/R): 56.5-63.5mm / 56.5-61mm Tire(F/R):\
25.0 (sold separately) Gear Ratio: 7.2, 6.4, 6.0, 5.7, 5.3, 5.0, 4.5 : 1\
Motor: 130-class motor [Chassis Type: <span dir="">Set 32150</span>](https://rc.kyosho.com/en/32150.html)

### Modifications

There are two modifications for the AWD, <span dir="">reflective marker</span> bracket and helicoil screws for the PCB bracket.

The PCB bracket is mounted with four M2 screws.

![image](../uploads/29bc5c1c2eeb73721d10f3174f433eb5/image.png)

Remove the front and back bumper in order to add the <span dir="">reflective marker</span> brackets, the new brackets mount too the existing holes of the car.

![image](../uploads/3fb075967869454046f23e903368430e/image.png)

## Mini-z RWD

### Modifications

There are two modifications for the AWD, Vicon bracket and helicoil screws for the PCB bracket.

The PCB bracket is mounted with two M2.5 screws.

![image](../uploads/95c4a1e848f951cbb6c7dfa65eafb435/image.png)

Remove the front and back bumper in order to add the <span dir="">reflective marker</span> brackets, the new brackets mount too the existing holes of the car.

![image](../uploads/acee69ec46f5d9b64409385519e93ed0/image.png)

## Spare part list

https://www.brack.ch/kyosho-kleinteile-set-mini-z-awd-924936

https://www.brack.ch/kyosho-kleinteile-set-front-suspension-arm-mini-z-mr-03-924947

https://www.brack.ch/kyosho-kleinteile-set-servo-gear-mini-z-mr-03-924946

https://www.brack.ch/kyosho-reifen-mini-z-radial-tire-set-30-1015974

https://www.brack.ch/kyosho-differenzial-mini-z-lm-1015976

https://www.brack.ch/kyosho-abtriebswellen-mini-z-4x4-1171622

https://www.brack.ch/kyosho-kleinteile-set-screw-mini-z-mr-03-924949

AWD Front upper cover

https://www.x24-shop.de/mpower-tuning/alu-front-upper-cover-ma-020-narrow-gunmetal

AWD Rear steering linkage

https://www.x24-shop.de/mini-z-zubehoer/awd-tuning/rear-steering-linkage-1-degree-blau-fuer-mini-z-awd

AWD Front Upper Arm Set

https://www.x24-shop.de/mpower-tuning/alu-front-upper-arm-set-ver.2-gunmetal

AWD original Front Upper Bulk Cover Set

https://www.x24-shop.de/mini-z-zubehoer/awd-ersatzteile/front-upper-bulk-cover-set-for-ma-020-md203

## CRS RC Car PCB

Later version of the PCB: **CRS_RC_Car_v.0.0P3**

Overview of functions:

![image](../uploads/5e70e7be04d3cfae66a3228fc6341318/image.png)

Technical specification:

Max input voltage: **_15V_**, Reveres voltage input protection: **_yes_**_,_ Under voltage protection: **_yes_** now configured at **4V** since the min voltage for the batteries are 1V per cell.

Power consumption: switch in OFF position: **0,0432W**, switch ON position: **0,7056W**. If the actuators are not used, that will give us a an expect life time in idle of around 6h

![image](../uploads/913aefca2c22ca042ab4371bd510d912/image.png)

![image](../uploads/4b8c4840af4320611d0f0640525b0d61/image.png)

### Voltage regulator for actuators

In order to future proof the RC car we opted for an buck/boost converter in the event that the battery topology might change. At the moment we are using 4xAAA battery's with a nominal voltage of 4-6V, If we later want to use a 1C or 2C lipo the circuit can handle it. Furthermore, by using a converter we can assure that the power supply for all the actuators will be keeps constant independent of the charge level of the battery.

### Wheel encoder

The STM32 is doing the work of reading the encoders from each of the wheels. The frequency is stored in a buffer which can be read out via SPI to the ESP32.

Inside each wheel two small magnet has been glued in place. Those magnets are then detected with a hall effect sensor that has been mounted on the inside of each tire rim.

The magnets has been selected for there size and magnetic strength using [this ](https://www.ti.com/product/TMAG5123?bm-verify=AAQAAAAF_____xFjQ3xCj25UK8D5areUt5f8qkuwZocPq1YFboLj9iZ4ywYSqVjXetKoEE9CjMFcTEVct1Vw834-DpvapSa7wskkoO50uk4OIEVz7LK3f7Tddb_ChiXAcZb3Obad78jYB-0_QuzN6iaayt0IYDpT0Eishhs3RbUFdMFbZszJiRKMBmC4XtwCsu_S20yAvgLcrCP46ErTo3qBhR1DBLb-88dzUWZCNySldy6pfhFMf8vxq49IjGgx7OfZryIUTAbb_yObe5BwmeJuo_vflaU2kKruVv-osg)tool to mach them with the appropriate sensor:

![image](../uploads/8d27ac6e5736f4dcbd857f176f6df8ae/image.png)

### STM32

The STM32 is setup with four timers and four input capture interrupts, one for each wheel. Each timer is free running and with each interrupt we store the current counter. When we have captured two falling edges on one channel we can calculate the difference in time and get the current rotational speed.

The system clock is at 2.097MHz, the timers have a clock divider of 16 which means each count is **7,629947544us**.

2.097MHz/16 = **131,0625kHz**

We have a 16bit counter → 65536

1/131,0625kHz \* 65536 = <span dir="">\~</span>0.5 or **2Hz** would be the lowest speed we could capture.

The difference is stored in a 16 bit value which then split up in two bytes and stored in a 8 byte arrary. The difference is the raw count value (0 → 65536 ) of the timer so the conversion to Hz or RPM need to be done elsewhere.

**Front Right** B\[0\]: MSB B\[1\]:LSB

**Front Left** B\[2\]: MSB B\[3\]:LSB

**Back Right** B\[4\]: MSB B\[5\]:LSB

**Back Left** B\[6\]: MSB B\[7\]:LSB

To get the value from the STM32 simply clock out 8x8 clock pulses. It dose not matter if there is data on the MOSI line.

## Battery model

This is the recommended model to use with the cars:

https://www.distrelec.ch/Web/Downloads/\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\_t/ds/Panasonic-ENELOOP%20P%204XAAA_eng_tds.pdf

![image](../uploads/60f1cc879d2fc892b8cc57c54a267c55/image.png)

## Additional Resources

Further design information is maintained internally by the ICS group.

# Handling and care

# Manual

When using your car for the first time pleas follow the steps below in order not to damage the car or minimize any nuisance during operation.

**Precondition:**

Remove the battery from the RC car.

**Initial setup:**

1. Inspect the car for damaged or debris:
   1. The most delicate part of the car is the steering mechanism. \
      with your hand carefully turn the wheels form right to left and make sure the steering arm is not blocked and attached to the motor.
   2. Make sure the PCB is tightly attached to the bracket and that the bracket is attached to the car.
   3. Check that the reflective marker bracket and markers are all secure and not lose. This **will** corrupt your measurements if they are moving during operation.
   4. Check that each of the wheels are spinning freely. If one wheel has a higher spinning resistance the differential will transfer power to another wheel which will alter the dynamics of the car.
   5. Make sure the suspension is not blocked.
2. Make sure that the intended batteries are fully charged.
3. Have the latest firmware flash for your control PCB before using the car. See section "Flashing firmware onto the PCB"
4. Make sure the power cable is connected to the PCB

**Using the car:**

1. Connect the batteries to the car and follow the battery orientation written on each car model.
2. Turn on the car by sliding the switch up, the "Power Good" LED will turn green.![image](../uploads/296c907bb16350f09c78f1cca5973eca/image.png)
3. After 30 seconds connect the car's Wi-Fi (named **crs-car**) from your phone or computer.
4. Open a browser and navigate to [http://192.168.4.1/config](http://192.168.4.1/config). Make sure you use Safari or Firefox for the configuration.
5. Make sure the car is sitting on the ground with nothing blocking the steering and push the "Trim Steering" button. This will reconfigure the range for **this** car, note that each car will have slight differences which means this is important to do each time a new car is setup or a PCB is moved between cars. ![image](../uploads/259ebd0c677bdba0cc9a4e9016346f55/image.png)
6. After the calibration is done test the steering directions by pushing the Steer right and Left button. Note that the toque output for this test is small so a small push might be required to get it to move.
7. Now test the drive motor with the Drive forwards and backwards button.

## Flashing firmware onto the PCB

See the [firmware section](Car-Firmware.md) of the manual.

# Troubleshooting

For any hardware issues, please open an issue on the [CRS repository](https://github.com/IntelligentControlSystems/crs/issues). Members of the ICS group should contact the hardware maintainer directly through the group's internal channels.