The following contains a list of __necessary__ and _optional_ recommended tools to improve your CRS development experience. Make sure you first [install CRS on your machine](../getting_started/Installation.md).

> **[Documentation index](../SUMMARY.md)** — full table of contents (this was the wiki sidebar).

## Necessary Tools

### pre-commit

While it is possible to run this in the container itself, you should perform the following actions in your host shell.

1. Change to the root folder
```bash 
cd crs-2.0
```
2. Install pre-commit
```bash
pip install pre-commit
```
3. Configure pre-commit to run on this repo:
```bash
pre-commit install
```
4. Running the hooks (note: `git commit` will also invoke the hooks for you so no need to run them manually each time):
```bash
pre-commit run -a
```

### Setting up VSCode
You are of course free to use any text editor of your choosing but most guides here focus on VSCode.

#### Installation (Ubuntu)
Either using snap:
1. `sudo snap install --classic code`
or downloading the deb:
1. Download the VS-Code Binaries [here](https://code.visualstudio.com/).
2. Install it by running `sudo dpkg -i <downloaded_file.deb>`

#### Installation (macOS)
Either install using homebrew:
1. `brew install visual-studio-code`
or download the app:
1. Download the VS-Code Binaries [here](https://code.visualstudio.com/).
2. Follow the installer instructions

#### Setting up the local installation.
Once installed, you can start vs-code by executing `code` in the Terminal. This will start a VS-Code session on your local computer (NOT the docker session!).
We recommend to install the following plugins locally:
1. C/C++, C/C++ Extension Pack
2. Python
3. Clang-Format 
4. Docker
5. Dev Containers

To install the plugins, select the <Extension> tab (ctrl+shift+x) in vs-code and search for the names.


#### Fixing Include Path Issues
Sometimes, certain files are missing in the c++ include path for vs-code. To fix this, however over the error message and select: `Quick Fix`, `Edit Include Path Settings`. Then scroll down to `Include Path` and add the required files in each line. 

For a new installation, make sure that the following is in the include path:
```
${workspaceFolder}/**
/usr/include/**
/acados/**
/opt/ros/noetic/include/**
```

## Optional Tools

### Setting up ZSH with Autocomplete on your development Machine 

1. Install zsh
```bash
sudo apt-get install zsh
```
2. Change zsh to the default shell
```bash
chsh -s $(which zsh)
```
3. Run zsh to set up initial config
```bash
zsh
```
Enter (2) for the default setup.

4. Install oh-my-zsh

```bash
sh -c "$(curl -fsSL https://raw.github.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"
```

4. Install the auto-completion plugin

```bash
git clone https://github.com/zsh-users/zsh-autosuggestions ${ZSH_CUSTOM:-~/.oh-my-zsh/custom}/plugins/zsh-autosuggestions
```

5. Enable the Plugin

```bash
nano +73 ~/.zshrc
```

Change `plugins=(git)` to `plugins=(git zsh-autosuggestions)`

6. Restart the terminal

### Install Terminator (ubuntu only)

Terminator allows you to have multiple terminal tabs open in the same window.

```bash
sudo apt-get install terminator
```

__macOS:__ On mac there is an abundance of available terminal emulators. While there is nothing wrong with using the provided terminal, if you want pane splitting you can use `tmux` or look into iTerm2, kitty, etc.
