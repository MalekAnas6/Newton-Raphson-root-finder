# Newton–Raphson Root Finder

This Python script computes an approximate root of a function \( f(x) \) using the Newton–Raphson method. The program uses SymPy to automatically calculate the symbolic derivative of the function, requiring only the function expression and an initial guess from the user.

## Features

- **Symbolic Differentiation:** Automatically computes the derivative \( f'(x) \) using SymPy.
- **Iterative Root Solving:** Applies the Newton–Raphson update formula  
  \[
  x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}
  \]
  to approximate the root.
- **Interactive Input:** Prompts the user for the function and the initial guess.
- **Iteration Table:** Displays each iteration to show the convergence process.

## Requirements

Install SymPy using:

```bash
pip install sympy
```

## How to Use

1. Save the script (e.g., `newton_raphson.py`).
2. Run the program:

    ```bash
    python newton_raphson.py
    ```

3. When prompted:

Enter the function using Python syntax (e.g., x**3 - 2*x**2 + 0.25*x + 0.75).

Enter the initial guess for the root.

## Example
**Input:**

Welcome to the Newton-Raphson Root Finder.
Just tell me your equation and a starting point.

Enter f(x): x**3 - 2*x**2 + 0.25*x + 0.75
Enter initial guess x0: -1

**Output:**

```text
Newton-Raphson Iteration Table
-------------------------------
 n         x
-------------------------------
 1     -1.000000
 2     -0.655172
 3     -0.522063
 4     -0.500547
 5     -0.500000
 6     -0.500000

The approximate root is x = -0.500000
Derivative used: f'(x) = 3*x**2 - 4*x + 0.25
Computation complete.