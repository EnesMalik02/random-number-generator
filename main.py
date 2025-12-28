import lcg_twisted_rng

if __name__ == "__main__":
    rng = lcg_twisted_rng.LCGTwistedRNG(seed=123456)

    print("Generated numbers:")
    for _ in range(5):
        print(rng.next())
    
    print("\nRandom float:")
    print(rng.random_float())