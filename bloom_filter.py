import mmh3


class BloomFilter:
    def __init__(self, size, num_hashes):
        self.size = size
        self.num_hashes = num_hashes
        self.bit_array = [0] * size

    def add(self, item):
        for i in range(self.num_hashes):
            index = mmh3.hash(item, i) % self.size
            self.bit_array[index] = 1

    def contains(self, item):
        for i in range(self.num_hashes):
            index = mmh3.hash(item, i) % self.size
            if self.bit_array[index] == 0:
                return False
        return True


def check_password_uniqueness(bloom: BloomFilter, passwords: list):
    """Check whether each password in a given list is already present in the Bloom filter."""
    if not isinstance(passwords, list) or not passwords:
        raise TypeError(
            f"Invalid passwords. Passwords must be a non-empty list.")

    results = {}

    for new_password in passwords:
        if not isinstance(new_password, str) or not new_password:
            print(
                f"Invalid password {new_password}. Password must be a non-empty string.")
            continue

        if bloom.contains(new_password):
            results[new_password] = "already exists"
        else:
            results[new_password] = "unique"

    return results


if __name__ == "__main__":
    bloom = BloomFilter(size=1000, num_hashes=3)

    # Add existing passwords
    existing_passwords = ["password123", "admin123", "qwerty123"]
    for password in existing_passwords:
        bloom.add(password)

    # Check new passwords
    new_passwords_to_check = ["password123",
                              "newpassword", "admin123", "guest"]
    results = check_password_uniqueness(bloom, new_passwords_to_check)

    # Print results
    for password, status in results.items():
        print(f"Password '{password}' - {status}.")
