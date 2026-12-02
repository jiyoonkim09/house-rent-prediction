def is_prime(number: int) -> bool:
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False

    divisor = 3
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 2
    return True


def main() -> None:
    try:
        limit = int(input("몇까지의 소수를 구할까요? "))
    except ValueError:
        print("정수를 입력해주세요.")
        return

    primes = [str(number) for number in range(2, limit + 1) if is_prime(number)]
    if primes:
        print("소수:", ", ".join(primes))
    else:
        print(f"{limit} 이하의 소수가 없습니다.")


if __name__ == "__main__":
    main()
