import java.util.Scanner;

public class CreditCardValidator {
    public static boolean isValidCreditCard(String cardNum){
        int nDigits = cardNum.length();
        int sum = 0;
        boolean isSecond = false;

        for (int i = nDigits - 1; i >= 0; i--){
            int digit = cardNum.charAt(i) - '0';

            if(isSecond) {
                digit *= 2;
                if (digit > 9) {
                    digit -= 9;
                }
            }

            sum += digit;
            isSecond = !isSecond;
        }

        return (sum % 10 == 0);
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        System.out.println("Enter a credit card number: ");
        String cardNum = scanner.nextLine();

        if(!cardNum.matches("\\d+")) {
            System.out.println("Invalid input. Credit card number must contain only digits.");
        } else {
            boolean isValid = isValidCreditCard(cardNum);
            if (isValid) {
                System.out.println("The credit card number is valid.");
            } else {
                System.out.println("The credit card number is invalid.");
            }
        }
        scanner.close();
    }
}