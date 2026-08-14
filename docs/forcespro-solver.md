# FORCESPRO
## Installation
1. Download the FORCESPRO fingerprinter for your platform from [embotech](https://my.embotech.com) (`FORCES_PRO_Fingerprinter_linux_x86_64` or `FORCES_PRO_Fingerprinter_mac_x86_64`); it is licensed software, so it is not redistributed here. Open a terminal, navigate to the folder where the file is saved, and run the following command to obtain the system ID fingerprint:
````console
./FORCES_PRO_Fingerprinter_linux_x86_64
````
2. Run the following command to obtain the username of your local machine:
````console
whoami
````
3. Request a FORCESPRO license for your username and fingerprint. FORCESPRO is commercial software from [embotech](https://www.embotech.com/products/forcespro/); licenses are issued through them, and academic licenses are available. Members of a group that already holds a licence should ask their own license administrator instead.
4. Download the FORCESPRO client folder provided with your license and save it at a location of your choice.<br />(Example: `/home/username/Desktop/forces_pro_client`)
5. Open `.bashrc` in the terminal:
```console
gedit ~/.bashrc
```
6. Paste the following two lines at the end of the file (**IMPORTANT**: Replace the path with your path). Note that only Python 3.6 - 3.9 are currently supported. Save and close the file.
```
# Add FORCES to path
export PYTHONPATH=/home/username/Desktop/forces_pro_client
```
7. Test if the license works and everything is working correctly. For this open a new terminal and navigate to the following folder (Remember to use replace `path_to_forces` with your individual path: 
```command
cd path_to_forces/examples/Python/HighLevelInterface/RobotArmRTI/
```
8. Execute the python file to test the solver generation. If 3 plots appear, the installation and setup was successful:
```command
python3 robot_sim.py
```
## Proxy Server
To run FORCES within a docker container the use of a proxy server is necessary. The solver sends the request to the floating license proxy, which forwards the request to embotech's online servers and returns a temporary floating license to the solver. The following steps describe how to setup said proxy correctly:
1. Download the floating-license proxy (`FORCESPRO_Floating_Licenses_Proxy_Standalone_Linux.zip`) from your own [embotech account](https://my.embotech.com) and save it at a location of your choice. It is licensed software, so it is not redistributed here.
2. Navigate to the `FORCESPRO_Floating_Licenses_Proxy_Server_Linux` folder and open `forcespro_floating_licenses_proxy.py` (for example in Visual Studio Code)
3. Go to line 37 and change the default port to 53135

## Running a FORCES experiment
1. Open a terminal and navigate to your proxy server folder. Activate the proxy server by running the python file:
```command
python3 forcespro_floating_licenses_proxy.py
```
2. Open a new terminal and navigate to your FORCES folder. Run the following command outside of docker to generate a solver:
```command
bash src/crs/controls/car/mpc_solvers/forces/forces_pacejka_mpcc_solver/script/create_solver.sh
```
3. Enter the docker environment as usual and include FORCES in the build:
```command
crs enable_forces
crs build
```
4. Run the desired experiment (in this case an example). Make sure the used solver is FORCES in the respective experiment file:
```command
roslaunch crs_launch sim_single_car.launch experiment_name:=pacejka_mpc_forces
```

## Additional Material
- [FORCESPRO user manual](https://forces.embotech.com/Documentation/)