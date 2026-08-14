The supported way to run CRS is in a Docker container. The container is created and run through the user of the `crs-docker` command:
```console
$ crs-docker up     # build the container and start network & VNC
$ crs-docker run    # run the container and access a shell inside
```

As listed in the [First Steps section](../getting_started/First-Steps.md), it is possible to edit the code in your local cloned CRS directory and then run the code inside the container.

However, it is also possible to **directly attach Visual Studio Code to the container** and edit the code in the same environment it is run. This gives you the advantage of automatically configured IntelliSense, correct Python versions and debugging capabilities!

1. Open the CRS folder in Visual Studio Code.
2. When prompted with the following message, choose _Reopen in Container_.  
> "Folder contains a Dev Container configuration file. Reopen folder to develop in a container (learn more)."
![prompt-reopen-in-container](../uploads/837c324b6ee4810c4d27ee3cdf53c4fc/prompt-reopen-in-container.png){width=50%}
3. **If the prompt does not show up:** Open the command palette (_View > Command Palette…_) and enter _Dev Containers: Rebuild and Reopen in Container_.
4. Visual Studio Code now spins up the CRS container for you!

Note that when you work inside the container, you don't have to run `crs-docker up` or `crs-docker run` anymore. Visual Studio Code now manages the life cycle of the container.

#### Interactive debugging in a Development Container

An advantage of working directly in a Development Container is that it is possible to [debug ROS nodes interactively](Debugging-C-and-C++-ROS-Code.md)!

#### Recommended Extensions for the Development Container

Some recommended extensions should be installed automatically in the development container. Verify in the _Extensions_ tab (ctrl+shift+x on Ubuntu, ⇧⌘X on macOS) that the following are installed or install them manually:

1. C/C++, C/C++ Extension Pack
2. Python
3. Clang-Format
4. ROS