import java.util.Scanner;

public class TaxCalculator{
    public static void main(String[] args){
        Scanner scanner = new Scanner(System.in);
        double tax = 0;

        System.out.println("\nWelcome. Please enter your taxable income: \n");
        double income = scanner.nextDouble();

        if (income <= 13000){
            tax = 0;
            System.out.println("\nYou are not eligible to pay tax.\n");
        }
        else if (income <= 17000){
            tax = (income-13000) * 0.15;
            System.out.println("You're tax total amount is " +tax);
        }
        else if (income <=40000){
            tax = (income-1700) * 0.265 + 2381;
            System.out.println("You're tax total amount is " +tax);
        }
        else if (income <=120000){
            tax = (income-40000) * 0.32 + 18067;
            System.out.println("You're tax total amount is " +tax);
        }
        else{
            tax = (income-120000) * 0.39 + 46067;
        }
        scanner.close();
    }
}