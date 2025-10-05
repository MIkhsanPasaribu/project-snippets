# this is a file about a compound interest and return final amount and total interest
def compund_interest(principal, annual_rate, years, compounds_per_year=1):
    """
    This function calculates compound interest.
    Args:
        principal (float): The initial amount of money.
        annual_rate (float): The annual interest rate (as a decimal), example : 0.05 for 5%.
        years (int): The number of years the money is invested or borrowed for.
        compounds_per_year (int): The number of times that interest is compounded per year. Default is 1 (annually).

    Returns:
        tuple: A tuple containing the final amount and the total interest earned.
    """
    if principal < 0 or annual_rate < 0 or years < 0 or compounds_per_year <= 0:
        raise ValueError("All inputs must be non-negative and compounds_per_year must be positive (> 0).")
    amount = principal * (1 + annual_rate / compounds_per_year) ** (compounds_per_year * years)
    total_interest = amount - principal
    return amount, total_interest

if __name__ == "__main__":
    final, interest = compund_interest(1000, 0.05, 10, 4) #this is an example usage
    print(f"Final Amount: {final: .2f}, Interest earned: {interest: .2f}")