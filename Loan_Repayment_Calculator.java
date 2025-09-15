import java.util.Scanner;

public class Loan_Repayment_Calculator{

    public static void main(String[] args){

    
        Scanner scanner = new Scanner(System.in);

        try{
            //Prompt user for the years of loan
            System.out.println("\nPlease input years of Loan\n");
            double n1 = scanner.nextDouble();
            double np_var = n1 *12;

            //Prompt user for the annual interest rate of loan
            System.out.println("\nPlease enter annual Interest Rate\n");
            double n2 = scanner.nextDouble();
            double rate_var = (n2 / 100) / 12;

            //Prompt user for the loan amount
            System.out.println("\nPlease amount of Loan\n");
            double principal = scanner.nextDouble();
            double monthly_Payment = (rate_var * principal * Math.pow((1 + rate_var), np_var)) / (Math.pow((1 + rate_var), np_var) - 1);

            //Loan Calculator
            System.out.println("\nThe Monthly Payment: " + monthly_Payment );

        } catch (Exception e){
            System.out.println("Invalid input. Please enter numerical values only.");
        } finally{
            scanner.close();//Close the scanner to release the resources
        }

    }



}