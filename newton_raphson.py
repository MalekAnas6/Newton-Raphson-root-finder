import sympy as sp

def newton_raphson(f_str, x0, tol=1e-6, max_iter=20):
    # Create symbolic variable
    x = sp.symbols('x')

    # Convert user string to symbolic expression
    f_sym = sp.sympify(f_str)

    # Compute derivative symbolically
    fp_sym = sp.diff(f_sym, x)

    # Convert both to numerical functions
    f = sp.lambdify(x, f_sym, "math")
    fp = sp.lambdify(x, fp_sym, "math")

    print("\nNewton–Raphson Iteration Table")
    print("--------------------------------")
    print(" n       x")
    print("--------------------------------")

    xi = x0

    for n in range(1, max_iter + 1):
        print(f"{n:<2d}   {xi:.6f}")

        fx = f(xi)
        fpx = fp(xi)
        x_next = xi - fx / fpx

        if abs(x_next - xi) < tol:
            print(f"{n+1:<2d}   {x_next:.6f}")
            xi = x_next
            break

        xi = x_next

    print("\nThe approximate root is x = {:.6f}".format(xi))
    print("Derivative used: f'(x) = {}".format(fp_sym))
    print("Computation complete.\n")

    return xi


# ---------------------
# User Interaction
# ---------------------
print("Welcome to the Newton–Raphson Root Finder.")
print("Just tell me your equation and a starting point.\n")

f_input = input("Enter f(x): ")
x0 = float(input("Enter initial guess x0: "))

newton_raphson(f_input, x0)