# 🧮 Dual Numbers — Automatic Differentiation in Python

This mini project demonstrates **automatic differentiation** using **Dual Numbers**.  
It provides a simple `diff(f, x)` function that computes the derivative of a function `f` at point `x`.

---

## ⚙️ Installation

Clone or download this repository, then open your terminal in the project folder.

---

## 🚀 Usage with IPython

To launch an **interactive session** with everything preloaded, run:

```bash
ipython -i diff.py
```

## Define your function

```python
def f(x): return x*x + 3*x + 5
```

## Call the 'diff' function

```python
diff(f, 2)
```

## Output

```bash
7.0
```

# 📈 Derivative computed successfully — thanks! 🙌

## 🔧 Further Adjustments

At the moment, this implementation supports **basic arithmetic operations**:

- Addition (`+`)  
- Subtraction (`-`)  
- Multiplication (`*`)

You can extend it later to include **more advanced mathematical operations**, such as:

- `sin(x)`, `cos(x)`, `tan(x)`  
- `exp(x)`, `log(x)`  
- Power and division operations  
