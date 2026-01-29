import numpy as np


def main():
    n = 1000
    x = np.linspace(0.0, 2.0 * np.pi, n)
    y = np.sin(x)

    out_name = "sin_table.txt"
    with open(out_name, "w", encoding="utf-8") as f:
        f.write("# x\t sin(x)\n")
        for xi, yi in zip(x, y):
            f.write(f"{xi:.8f}\t{yi:.8f}\n")

    print(f"Wrote {n} rows to {out_name}")
    print("First 10 rows:")
    for i in range(10):
        print(f"{x[i]:.8f}\t{y[i]:.8f}")


if __name__ == "__main__":
    main()