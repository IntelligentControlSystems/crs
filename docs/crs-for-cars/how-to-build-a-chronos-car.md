> **[Documentation index](../SUMMARY.md)** — full table of contents (this was the wiki sidebar).

# What you need

## Material

* Kyosho [Mini-z Buggy MB-010](http://www.kyosho.com/jpn/support/instructionmanual/mini-z/pdf/MINI-Z_Buggy_MB-010_KT-531P_IM.pdf) or [Mini-z AWD MA-020](http://www.kyosho.com/jpn/support/instructionmanual/mini-z/pdf/MINIZAWD-T01_IM.pdf) or [Miniz RWD MR03](http://www.kyosho.com/jpn/support/instructionmanual/mini-z/pdf/MINI-Z_RWD-T01_IM.pdf) version **MM** (mid motor mount, we are missing a 3D printed part which is mounted in the back for the versions RM/HM/LM )

  ![image.png](../uploads/73c4eb8655d74856542bcf207c88e8bf/image.png){width="771" height="274"}

  NOTE: we do not support any Kyosho model with a brushless motor. Only DC motors will work.

  NOTE: if you want to use **wheel encoders** only the buggy is supported right now.
* Bitcraze [Lighthouse V2 base station](https://store.bitcraze.io/collections/positioning/products/lighthouse-v2-base-station) + [Lighthouse positioning deck](https://www.bitcraze.io/products/lighthouse-positioning-deck/) + [Male long deck connector](https://store.bitcraze.io/collections/decks/products/male-long-deck-connector) ( + [Crazyflie](https://www.bitcraze.io/products/crazyflie-2-1/) only used for flashing the Lighthouse deck. We are working on a solution so we don't need the Crazyflie)
![Screenshot_2026-06-12_144213](../uploads/8288f7ffbc7af8908ff4aa7d96adff93/Screenshot_2026-06-12_144213.jpg)
* Programmers and lighthouse interface: https://www.digikey.ch/en/mylists/list/J5SZ37T4HD

  ![image.png](../uploads/c01d5fde8798431fc2044c0fe6a57d71/image.png){width="575" height="192"}

  **Note** that the ST LINK and Tag-Connect need an adapter in between.

  ![image.png](../uploads/38b1d8ed12b64c2fd5644e77ae8876a2/image.png){width="618" height="390"}
* CRS ST Link adapter board: [CRSProgramers.zip](../uploads/c49b3378bd9e84ab934e088430be03f3/CRSProgramers.zip)
* Batteries: 4xAAA we recommend the Panasonic BK-4HCDE/4BE since they are rechargeable and have a short circuit current of \~2A which is what we need when driving the cars.
* CRS PCB
  * Gerber:[CRS_RC_car_v20_with_PAP.zip](../uploads/01f4bc3612be2d639dfbfb0bee2f58ba/CRS_RC_car_v20_with_PAP.zip)
  * BOM:[Bill_of_Materials-CRS_RC_car_PCB_Project_Digikey.xlsx](../uploads/527bd673039a3baec643bc5619669acb/Bill_of_Materials-CRS_RC_car_PCB_Project_Digikey.xlsx)
    * Shopping cart: https://www.digikey.ch/en/mylists/list/IW5FHFMQ9Z
  * Schematic:[Schematics_CRS_RC_car_v2.0.PDF](../uploads/1efa6c4626df640d1e4248324d606808/Schematics_CRS_RC_car_v2.0.PDF)
  * Assembly drawing:[Assembly_drawing_CRS__Car_v2.0.pdf](../uploads/372d19bbac4501c4d63d9ae173329c50/Assembly_drawing_CRS__Car_v2.0.pdf)

### 3D printed part

We recommend using a resin printer for the 3D printed parts.
![Screenshot_2026-06-12_150035](../uploads/6d838bccafbdd5c8a3b8055d2c587157/Screenshot_2026-06-12_150035.jpg)

[3D_printed_parts.zip](../uploads/f4bc305017025615ba9b040fccbe6bd0/3D_printed_parts.zip)

### Encoders

* Buggy wheel encoder
  * PCB
    * Front:
      * Gerber:[CRS encoder front PCB Project Outputs v1.zip](../uploads/056fda088cc71296c5b2e26cc1a5c836/CRS_encoder_front_PCB_Project_Outputs_v1.zip)
      * Schematic:[CRS encoder front v1.PDF](../uploads/a0086e4cd7834da37260aaae98ee17c9/CRS_encoder_front_v1.PDF)
      * BOM:[Bill of Materials-CRS_RC_car_front_Encoder_Project.xlsx](../uploads/46488014c452e8f8e6dfd5a5a3a108f8/Bill_of_Materials-CRS_RC_car_front_Encoder_Project.xlsx)
        * Shopping cart: https://www.digikey.ch/en/mylists/list/Y03682Z5GH
      * Assembly drawing:[Assembly drawing CRS buggy fonrt encoders.PDF](../uploads/9da9616f0998e2b88208bdcd5ddae954/Assembly_drawing_CRS_buggy_fonrt_encoders.PDF)

        ![image.png](../uploads/168f3f6b8e01c234e9400233a2f603b4/image.png){width="478" height="109"}
    * Back:
      * Gerber:[CRS encoder back PCB v1.zip](../uploads/50e1188801ef106af9e0995c2020918b/CRS_encoder_back_PCB_v1.zip)
      * Schematic:[CRS encoder back v1.PDF](../uploads/9049041835e7184cbf36b6497583c205/CRS_encoder_back_v1.PDF)
      * BOM: [Bill of Materials-CRS_RC_car_back_Encoder_Project.xlsx](../uploads/b0b0fc2bdf41906444973214f8dfe780/Bill_of_Materials-CRS_RC_car_back_Encoder_Project.xlsx)
        * Shopping cart: https://www.digikey.ch/en/mylists/list/Y03682Z5GH
      * Assembly drawing:[Assembly drawing CRS buggy back encoders.PDF](../uploads/002246d3f4a36c73c98b8f6d9178a0e8/Assembly_drawing_CRS_buggy_back_encoders.PDF)

        ![image.png](../uploads/224c9cca2ce946fc521d3ca57593e4d4/image.png){width="479" height="111"}
  * Magnets:
    * Front: 16x [Disc magnet Ø 2,5 mm, height 1 mm](https://www.supermagnete.de/eng/disc-magnets-neodymium/disc-magnet-2.5mm-1mm_S-2.5-01-N52N) if you cant buy the round magnets we have a design which can hold square magnets in the front as well. The round just have less weight and performs as well as the square
    * Back: 16x [Block magnet 5 x 2,5 x 1,5 mm](https://www.supermagnete.de/eng/block-magnets-neodymium/block-magnet-5mm-2.5mm-1.5mm_Q-05-2.5-1.5-HN) NB: we tested with round magnets in the back but they did not perform as well as the square.
  * Custom 3D printed wheels, we recommend using a SLA printer with an accuracy of ±0.2mm. We have tested the service from JLCPCB and that works great just select "SLA black resin":
    * Front:[Magnet buggy front wheel - round magnet.STL](../uploads/2597c34e3f8bd2e890fdc5b88f67443a/Magnet_buggy_front_wheel_-_round_magnet.STL) or [Magnet buggy front wheel 5x2.5.STL](../uploads/6f2eedde11bcc7e41333ba1c85382d36/Magnet_buggy_front_wheel_5x2.5.STL)

      ![image.png](../uploads/7dddde7177589cd6fc7e0339b074e0e7/image.png){width="388" height="218"}
    * Back:[Magnet buggy back wheel 5x2.5.STL](../uploads/10d9bf564843b911bba726cc997e573d/Magnet_buggy_back_wheel_5x2.5.STL)

      ![image.png](../uploads/dfea806d625bd27eda7cd377d2c6dc5a/image.png){width="191" height="185"}

### Spare parts and optional upgrades

While performing test things might break, so it would be wise to keep the following spare parts at hand. We have also identified some optional upgrades which should help with the performance and keep your cars running a little bit longer.

Buggy:

* Original part: Mini-z Buggy MB-010 Front Knuckle MB006
  * Upgrade: [Mini-z Buggy MB-010 Kyosho **Aluminum** Knuckle Arm MBW017RB](https://kyoshoamerica.com/mbw017rb-aluminum-knuckle-set-red.html)
* Original part: Mini-z Buggy MB-010 Kyosho Steering Plate MB008
  * Upgrade: [Mini-z Buggy MB-010 Kyosho **Aluminum** Steering Plate MBW027RB](https://kyoshoamerica.com/mbw027rb-setting-steering-plate-set-red.html)
* Original part: Mini-z Buggy MB-010 wheel nut MB009
  * Upgrade: [Mini-z Buggy MB-010 Color Nylon Nut Black MZW13BK](https://rc.kyosho.com/en/mzw13bk.html)

AWD

* Original part: Mini-z AWD MA-020 Front Upper Bulk Cover Set MD203
* Original part: Mini-z AWD MA-020 Universal Swing Shaft MD008 and MD205 (front and rear)
* Original part: Mini-z AWD MA-020 Setting Tie Rod Set MDW003
  * Upgrade: [Mini-z AWD MA-020 **Aluminum** Rear Toe Control Rod MDW015](https://rc.kyosho.com/en/mdw015.html)
* Original part: Mini-z AWD MA-020 wheel nut MD007
  * Upgrade: [Mini-z AWD MA-020 Color Nylon Nut Black MZW13BK](https://rc.kyosho.com/en/mzw13bk.html)
* Original part: Mini-z AWD MA-020 rear suspension
  * Upgrade: [Mini-z AWD MA-020 Suspension Spring Set MDW004](https://rc.kyosho.com/en/mdw004.html)
* Original part: Mini-z AWD MA-020 front suspension
  * Upgrade: [Mini-z AWD MA-020 Suspension Spring Set MDW201](https://rc.kyosho.com/en/mdw201.html)
* Original part: Mini-z AWD MA-020 high grip tires. Note that the front (8.5mm) and back (11mm) has different width Front: MZW2-20/30/40/50/60. Back: MZW**17**-20/30/40/50/60
* Original part: Mini-z AWD MA-020 wheels. The wheels can be bought with different "offsets"

Other optional parts: http://kyosho.com/mini-z-info/products/optional-parts-for-mini-z-awd/

RWD

* Original part: Mini-z RWD MR03 rear suspension MZ403 (this is a set of spare parts for the suspension )
  * There are four sub-models of the RWD, RM/HM and MM/LM. Basic difference between the models are how the motor in the back is mounted, which effects the length of the suspension arm.
    * [Upgrade: Mini-z RWD MR03 Carbon Rear Suspension Plate Set(**RM/HM** MZW40**4**)](https://rc.kyosho.com/en/mini-z-option-parts/rwd-option-parts/mzw404.html)
    * [Upgrade: Mini-z RWD MR03 Carbon Rear Suspension Plate Set(**MM/LM** MZW40**3**)](https://rc.kyosho.com/en/mini-z-option-parts/rwd-option-parts/mzw403.html)
* Original part: Mini-z RWD MR03 front suspension spring
  * Upgrade: [Mini-z RWD MR03 Front Spring Set MZW401](https://rc.kyosho.com/en/mzw401.html)
* Original part: Mini-z RWD MR03 Servo Gear Set MZ404
  * Upgrade: [Mini-z RWD MR03 Metal Servo Gear Set MZW417](https://rc.kyosho.com/en/mzw417.html)
* Original part: Mini-z RWD MR03 Front Knuckle MZ403
  * Upgrade: Note that Kyosho don't supply and upgrade version of this part but there are a lot of other third party suppliers like this [one](https://www.x24-shop.de/xpower-tuning/mini-z-rwd-mr-03/front-steering-knuckle-0-w-pin)
* Original part: Mini-z RWD MR03 wheel nut MZ203B
  * Upgrade: [Mini-z RWD MR03 Color Nylon Nut Black MZW13BK](https://rc.kyosho.com/en/mzw13bk.html)
* Original part: Mini-z RWD MR03 high grip tires. Note that the front (8.5mm) and back (11mm) has different width Front: MZW**2**-20/30/40/50/60. Back: MZW**17**-20/30/40/50/60
* Original part: Mini-z RWD MR03 wheels. The wheels can be bought with different "offsets"

![image.png](../uploads/7b35f4fb8df94bc0e814fc7ce629af09/image.png)

Other optional parts: http://kyosho.com/mini-z-info/products/optional-parts-for-mini-z-racer/

## Tools

* Nut driver：3.5mm, 4.5mm, 5.5mm
* Phillips head screwdriver：＃0, ＃1
* Hexagonal screwdriver：1.5mm
* Small metal file
* Solder iron
* PCB assembly equipment. The PCB need to be assembled which means this tools are needed:
  * Stencil holder
  * Reflow oven or similar
  * Tweezers
  * Microscope

### Optional tools

* Metal thread insert tool like HELICOIL®. We use this so we can screw in standard metric sized bolts into the car chassis

# Assembly guide

If a part of the guide is missing, don't worry, its coming soon!

## Lighthouse deck

We communicate between the Lighthouse deck and the CRS PCB via the same connector as we flash the ESP32, 6 pin "PROG" socket. Make sure to flash your deck before assembling it.

### Flash the deck

The firmware version we have tested is **number 6**

#### With a Crazyflie

1. Installing the CFClient GUI or install from [source](https://github.com/bitcraze/crazyflie-clients-python/blob/master/docs/installation/install.md)
2. Place the Lighthouse deck on the crazyflie and connect to it via a micro USB cable
3. Start CFClient
4. The console output **before** flashing should look like this:

   ![image.png](../uploads/4785180acfbbbd754e8112bcabe9f699/image.png)
5. [how to flash lighthouse deck.zip](../uploads/c3005862d302176a5f949f8b54c15e3e/how_to_flash_lighthouse_deck.zip) (video)
6. The console output **after** flashing should look like this:

   ![image.png](../uploads/3495ffbded2ccbcaab7204285de55648/image.png)

Extra Notes

1. The flashing from **Cold boot (recovery)** part is optional. It’s only needed if the crazyflie’s firmware is unknown and outdated.
2. During the flashing, the “Status” label might show “Identifying deck to be updated” and might be stuck there for a long time.
   1. If it’s stuck for more than 1 minute, it might be because the drone is calibrating the IMU. Try holding it up and help it move in all directions and orientations. The drone should blink and emit a sound when that’s done. After that, the deck flashing should continue.
   2. It’s also fine to unplug/power-off the drone and repeat the whole flashing process, if the step is stuck for more than 3 minutes. The `cfclient` GUI might need to be re-started, too.

#### Via the CRS PCB

TBD

### Assembly

## RC cars

### Mini-z Buggy MB-010

![image.png](../uploads/fd4ef112190b8f1bf340b9d0e509eeb0/image.png){width="402" height="320"}

#### Encoders

**PCB + cable:**

1. Populate the PCBs with the capacitor and hall sensor. Note the side to populate on!

   ![image.png](../uploads/79005d5110a2727221c6b6453222d775/image.png)
2. Assemble the connector (JST SHR-03V-S-B) with the pre-crimped wire (JUMPER SSH-003T-P0.2-H X2 12") as shown below. Note that how you connect the wires don't matter in this step.

   ![image.png](../uploads/9cc7346c925326b32ac164b9f578f91b/image.png){width="620" height="319"}
3. Cut one side to 122mm (incl the connector) and the rest can be cut down to 80mm.

   ![20240422_102710.jpg](../uploads/4b40ad2d25f63c5856c9f2da8684a7f9/20240422_102710.jpg){width="623" height="346"}
4. Solder the wires to the encoder PCB. Below is the pinout of the cable, the 80mm version is used in the front and the 122mm in the back.

   ![image.png](../uploads/f2af2b714cfc2a95f15a2188bd1e08be/image.png){width="259" height="328"}
5. Pleas take note on which side the cables should be attached to the PCB.

   ![image.png](../uploads/e1d2ded2fa34a187c7dbe1a7b27b43f4/image.png)
6. Last step is to add heat shrink which helps with our cable management and directs the cable out of the way from the car chassis

   ![20240422_131829.jpg](../uploads/be6a1e9c6c2265a4eab3707bd3d5518e/20240422_131829.jpg){width="263" height="581"}

**Wheels + magnets:**

We found that super glue is the best adhesion to attach the magnets to the 3D printed wheels. We also recommend to use a rubber band to hold the glued magnets in place while it dry.

![image.png](../uploads/93a5df51a21f67016ea167fec421d564/image.png){width="514" height="248"}

### Mini-z AWD MA-020

![image.png](../uploads/43d64922e6342f6225fb5234c377f9fd/image.png){width="392" height="321"}

1. Start with removing the back and front (front is optional) bumper and replace them with "Mini-z AWD MA-020 rear bottom bracket" and "Mini z AWD ball bracket front M4" (optional)

   ![image.png](../uploads/896b793e7ae4854a1a38aa3459e99a56/image.png){width="451" height="450"}
2. Next remove the plastic top cover, PCB, motor fuse (the yellow part mounted to the motor) and battery cables

   ![image.png](../uploads/02174a269499ea7ed4e56bcef9a945a0/image.png)
3. Solder the CLIK-MATE wire ([2157111121](https://www.digikey.ch/en/products/detail/molex/2157111121/12352981) and [2157112121](https://www.digikey.ch/en/products/detail/molex/2157112121/12353012)) according to the wire schematic below. Note that the direction of both the drive and steer motor can be configure in software later if the wires are swapped around.

   ![image.png](../uploads/7db295ac5307ed334738df421908fc33/image.png){width="559" height="446"}
4. Connect the wires to the connector ([5025780900](https://www.digikey.ch/en/products/detail/molex/5025780900/2819005)) and attach the PCB to the "CRS PCB top bracket" which can be clued to the "Mini-z AWD MA-020 PCB bracket interface". Optional is to use a HELICOILM2 threaded insert or just thread directly into the plastic of the car.

   ![image.png](../uploads/f276a5daf2c27fd1771e22ac18c65ac3/image.png){width="713" height="483"}

### Miniz RWD MR03

![image.png](../uploads/402a8d9a1057bdfdfc3ae5b572687e65/image.png){width="390" height="327"}

1. Remove the suspension, top cover, PCB, motor fuse (yellow part attached to the motor), battery cables and on/off switch.

   (optional) Remove the front bumper and replace it with the 3D printed part "Mini z AWD ball bracket front M4" (same part for both RWD and AWD)

   ![image.png](../uploads/ba19d5c8c225c2bd5678700f461e0d8a/image.png)
2. Solder the CLIK-MATE wire ([2157111121](https://www.digikey.ch/en/products/detail/molex/2157111121/12352981) and [2157112121](https://www.digikey.ch/en/products/detail/molex/2157112121/12353012)) according to the wire schematic below. Note that the direction of both the drive and steer motor can be configure in software later if the wires are swapped around.

   ![image.png](../uploads/0fa361db12e81cd5cbe226fd71b1d097/image.png){width="684" height="466"}
3. Screw back the suspension and connect the wires to the connector ([5025780900](https://www.digikey.ch/en/products/detail/molex/5025780900/2819005)) and attach the PCB to the "CRS PCB top bracket" which can be clued to the "Mini z RWD MR03 PCB bracket interface". Optional is to use a HELICOIL M2.5 threaded insert or just thread directly into the plastic of the car. Add the 3D printer part "Mini z RWD MR03 rear bottom bracket" in the back of the car.

   ![image.png](../uploads/42d664feadbec61a5bfc7e601c083d1e/image.png)