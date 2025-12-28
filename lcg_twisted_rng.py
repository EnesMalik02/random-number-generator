class LCGTwistedRNG:
    """
    Linear Congruential Generator with a simple output twist.

    This RNG is deterministic and NOT cryptographically secure.
    It is designed for educational purposes in cryptography.
    """

    def __init__(self, seed: int):
        # 64-bit modulus
        self.modulus = 2**64

        # LCG parameters (well-known constants)
        self.a = 6364136223846793005
        self.c = 1442695040888963407

        self.state = seed & (self.modulus - 1)

        # Warm-up phase: Discard first 20 generated numbers to mix the seed
        for _ in range(20):
            self.next()

    def next(self) -> int:
        # Update internal state using LCG
        self.state = (self.a * self.state + self.c) % self.modulus

        # State mixing (XOR + Multiply) to break linearity
        # This makes the generator much harder to reverse-engineer
        self.state ^= (self.state >> 29)
        self.state = (self.state * 0xBF58476D1CE4E5B9) & (self.modulus - 1)
        self.state ^= (self.state << 4) & (self.modulus - 1)
        self.state = (self.state * 0x9E3779B97F4A7C15) & (self.modulus - 1)

        # Output twist (whitening)
        output = self.state ^ (self.state >> 17)

        return output

    def random_float(self) -> float:
        """
        Returns a float in [0, 1)
        """
        return self.next() / self.modulus


