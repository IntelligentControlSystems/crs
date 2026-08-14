In order to use MPC, fast and embedded solvers for (nonlinear) optimization problems are required. As of today, a variety of different solvers exists with different license requirements. 

The goal of the MPC Solver class is to create a generic interface which can be used in any mpc controller. The respective implementation of the interface can then easily be changed (e.g. swapping ACADOS for another solver) without introducing breaking changes in the generic controller.

As of right now, there exists two solver implementations namely [Acados Pacejka MPCC](acados-solver.md) and [Acados Pacejka Tracking MPC](acados-tracking-mpc-solver.md).

![image](uploads/be210385f98d93f2ab3f46e9f4e0ee5e/image.png)