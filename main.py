
def calculate_monthly_payment(credit, annual_rate, months):
    """Calculate monthly loan payment."""

    if credit <= 0:
        raise ValueError("Credit amount must be positive.")

    if annual_rate < 0:
        raise ValueError("Interest rate cannot be negative.")

    if months <= 0:
        raise ValueError("Loan term must be positive.")

    monthly_rate = annual_rate / 12 / 100

    if monthly_rate == 0:
        return credit / months

    payment = credit * (
        monthly_rate * (1 + monthly_rate) ** months
    ) / ((1 + monthly_rate) ** months - 1)

    return payment


def main():
    try:
        credit = float(input("Enter credit amount: "))
        annual_rate = float(input("Enter annual interest rate (%): "))
        months = int(input("Enter loan term (months): "))

        monthly_payment = calculate_monthly_payment(
            credit,
            annual_rate,
            months
        )

        total_payment = monthly_payment * months
        overpayment = total_payment - credit

        print("\n--- Loan Calculation ---")
        print(f"Credit amount: {credit:.2f}")
        print(f"Annual interest rate: {annual_rate:.2f}%")
        print(f"Loan term: {months} months")
        print(f"Monthly payment: {monthly_payment:.2f}")
        print(f"Total payment: {total_payment:.2f}")
        print(f"Overpayment: {overpayment:.2f}")

    except ValueError as error:
        print(f"Input error: {error}")


if __name__ == "__main__":
    main()
