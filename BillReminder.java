import java.util.Timer;
import java.util.TimerTask;

public class BillReminder{
    public static void main(String[] args){
        Timer timer = new Timer();

        TimerTask task = new TimerTask() {
            @Override
            public void run() {
                System.out.println("Reminder: Your bill is due today!");
            }
        };
        timer.schedule(task, 5000);
        System.out.println("Reminder set!");
    }
}