def output(core_temp, efficiency=0.42):
    """Power in made-up gigajoules."""
    return round(core_temp * efficiency / 100, 2)


if __name__ == "__main__":
    for t in range(1000, 6000, 1000):
        print(t, output(t))
