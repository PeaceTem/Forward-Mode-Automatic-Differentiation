# Forward Mode Automatic Differentiation

class Dual:
    def __init__(self, real, dual):
        self.real = real
        self.dual = dual

    def __add__(self, other):
        if isinstance(other, Dual):
            return Dual(self.real + other.real, self.dual + other.dual)
        else:
            return Dual(self.real + other, self.dual)

    def __radd__(self, other):
        return self + other

    def __sub__(self, other):
        if isinstance(other, Dual):
            return Dual(self.real - other.real, self.dual - other.dual)
        else:
            return Dual(self.real - other, self.dual)

    def __rsub__(self, other):
        if isinstance(other, Dual):
            return Dual(other.real - self.real, other.dual - self.dual)
        else:
            return Dual(other - self.real, -self.dual)

    def __mul__(self, other):
        if isinstance(other, Dual):
            return Dual(self.real * other.real,
                        self.real * other.dual + self.dual * other.real)
        else:
            return Dual(self.real * other, self.dual * other)

    def __rmul__(self, other):
        return self * other

    def __truediv__(self, other):
        if isinstance(other, Dual):
            return Dual(self.real / other.real,
                        (self.dual * other.real - self.real * other.dual) / (other.real ** 2))
        else:
            return Dual(self.real / other, self.dual / other)


    def __rtruediv__(self, other):
        if isinstance(other, Dual):
            return Dual(other.real / self.real,
                        (other.dual * self.real - other.real * self.dual) / (self.real ** 2))
        else:
            return Dual(other / self.real, -other * self.dual / (self.real ** 2))


    def __pow__(self, power):
        if isinstance(power, Dual):
            return Dual(self.real ** power.real,
                        self.real ** power.real * (power.dual * (self.dual / self.real) + power.real * (self.dual / self.real)))
        else:
            return Dual(self.real ** power,
                        power * self.real ** (power - 1) * self.dual)

    def __rpow__(self, base):
        if isinstance(base, Dual):
            return Dual(base.real ** self.real,
                        base.real ** self.real * (self.dual * (base.dual / base.real) + self.real * (base.dual / base.real)))
        else:
            return Dual(base ** self.real,
                        base ** self.real * self.dual * (math.log(base)))   

    def __repr__(self):
        return f"Dual({self.real}, {self.dual})"


def diff(f, x):
    dual_x = Dual(x, 1.0)
    dual_f = f(dual_x)
    return dual_f.dual