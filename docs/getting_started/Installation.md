## For new users

Before installing the framework, you should make yourself familiar with ROS and how it works. A good starting point is the [official ROS tutorials](http://wiki.ros.org/ROS/Tutorials).

## Prerequisites

The CRS environment uses [Docker](https://www.docker.com) to allow cross-platform compatibility. The only requirement you have is to run an up-to-date operating system and up to 16 GB of free storage (some of it is only required during the setup). Below you find the install instructions for Ubuntu, macOS and Windows. For other operating systems, please contact the principal developers.

## Install Instructions

<details>
<summary>Ubuntu (recommended)</summary>
These instructions were tested on the following Ubuntu versions:

- 18.04 LTS
- 20.04 LTS

However, the instructions should apply to all recent Ubuntu versions.

#### Steps

1. Install Docker using the [offical install instructions](https://docs.docker.com/install/)   _Note: The install instructions list Ubuntu in the server section!_
2. Allow Docker execution as a non-root user; follow [these instructions](https://docs.docker.com/install/linux/linux-postinstall/#manage-docker-as-a-non-root-user)   _Note: Only do the first section "Manage Docker as a non-root user"_
3. Test your Docker installation with the following command   _Note: You might want to restart your computer at this point._

   ```sh
   docker run hello-world
   ```
4. Clone the git repository   _Note: to clone over SSH instead, make sure you have an _[_SSH key_](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)_ set up._

   ```sh
   git clone --recursive https://github.com/IntelligentControlSystems/crs.git
   ```
5. Navigate to the Ubuntu setup folder

   ```sh
   cd crs-2.0/.setup/ubuntu
   ```
6. Execute the setup script

   ```sh
   ./setup.sh
   ```

</details>

<details>
<summary>MacOS</summary>

These instructions were tested on **macOS Sonoma (14.4)**. However, the instructions should apply to all recent macOS versions.

#### Steps

1. Install Docker using the [offical install instructions](https://docs.docker.com/install/)
2. Test your Docker installation with the following command

   ```sh
   docker run hello-world
   ```
3. Clone the git repository   _Note: Make sure you have a SSH key set up, otherwise this doesn't work._

   ```sh
   git clone --recursive https://github.com/IntelligentControlSystems/crs.git
   ```
4. Navigate to the MacOS setup folder

   ```sh
   cd crs-2.0/.setup/macos
   ```
5. Execute the setup script

   ```sh
   ./setup.sh
   ```

</details>

<details>
<summary>Windows</summary>
These instructions were tested on the following Windows versions:

- Windows 11

Windows 10 should work as well, but might need some slight modifications.

#### Steps

1. Install Docker using the [official install instructions](https://docs.docker.com/desktop/install/windows-install/)
2. Make sure to run Docker on WSL 2 (see [Docker Desktop WSL 2 backend on Windows](https://docs.docker.com/desktop/wsl/))
   1. Make sure you have WSL 2 installed and set Ubuntu as the default distro.
   2. Make sure to tick the boxes in the Docker Desktop as in the screenshots below.

      ![image.png](../uploads/e1e86bcc006aff072295e4f96584b879/image.png){width="840" height="440"}

      ![Screenshot 2024-08-30 103945.png](../uploads/94fe1a22e216189487109c874848ff56/Screenshot_2024-08-30_103945.png){width="1440" height="759"}
3. Open a PowerShell Terminal and get into your default WSL with:

   ```bash
   wsl
   ```
4. Test your Docker installation with the following command   _Note: You might want to restart your computer at this point._

   ```sh
   docker run hello-world
   ```
5. Clone the git repository _Note: to clone over SSH instead, make sure you have an _[_SSH key_](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)_ set up._

   ```sh
   git clone --recursive https://github.com/IntelligentControlSystems/crs.git
   ```
6. Navigate to the Ubuntu setup folder

   ```sh
   cd crs-2.0/.setup/ubuntu
   ```
7. Execute the setup script

   ```sh
   ./setup.sh
   ```

</details>

<details>
<summary>Manual Installation</summary>

To install the CRS platform without Docker use the following instructions. **This only works with Ubuntu 18.04!**

#### Steps

1. Install ROS Melodic using [these instructions](http://wiki.ros.org/melodic/Installation)
2. Clone the git repository   _Note: Make sure you have a SSH key set up, otherwise this doesn't work._

   ```sh
   git clone --recursive https://github.com/IntelligentControlSystems/crs.git
   ```
3. Navigate to the parent folder

   ```sh
   cd crs/
   ```
4. Execute the setup script

   ```sh
   ./.crs/setup-crs.sh
   ```

### Arch Linux

The Installation does not differ too much from the Ubuntu installation. There is however one caveat on Arch Linux: Running Docker containers might fill up your memory and crash your system. To prevent this, add following lines to the file `/etc/docker/daemon.json` :

```sh
{
  "default-ulimits": {
    "nofile": {
      "Name": "nofile",
      "Soft": 1024,
      "Hard": 524288
    }
  }
}
```

Do not forget to restart the docker service with `sudo systemctl restart docker`.

Alternatively, one can specify these limits in the `docker-compose.yaml` file:

```sh
version: '3'
name: "crs"
services:
  crs:

    ...

    # ADD THESE 4 LINES
    ulimits:
      nofile:
        soft: 1024
        hard: 524288

    ...
```

</details>

## Next

1. After the setup script has finished, you should log out of your terminal and open a new one. This step ensures the terminal environment is reloaded with all the changes.
2. In the crs folder, get familiar with the crs-docker tool by running

   ```sh
   crs-docker --help
   ```
3. Initialize the CRS Docker environment with

   ```sh
   crs-docker up
   ```

**Note:** The first time, the last command might take a while to execute. Additionally, make sure you are not connected to a mobile network, since the first execution of the command above will download large amounts of data.

**Sources:**

* https://answers.ros.org/question/336963/rosout-high-memory-usage/
* https://unix.stackexchange.com/questions/359189/fixing-ulimit-open-files-cannot-modify-limit-operation-not-permitted
* https://wiki.archlinux.org/title/Docker#Slow_golang_compilation
* https://stackoverflow.com/questions/54387308/docker-compose-yaml-option-to-pass-the-ulimit-parameters-rtprio-and-memlo