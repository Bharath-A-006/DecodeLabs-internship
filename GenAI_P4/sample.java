public class Sample {

    public static void main(String[] args) {

        int[] numbers = {10, 20, 30};

        // Bug: index 5 does not exist
        System.out.println(numbers[5]);

        // Bug: division by zero
        int result = 10 / 0;

        System.out.println("Result: " + result);
    }
}