def vested(total, cliff, elapsed):
    return total if elapsed >= cliff else 0
