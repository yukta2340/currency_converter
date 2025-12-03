package currencyConverter;

import javax.swing.JDialog;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.WindowConstants;
import java.awt.BorderLayout;

public class AboutWindow extends JDialog {
    private static AboutWindow instance;

    private AboutWindow() {
        setTitle("About");
        setDefaultCloseOperation(WindowConstants.DISPOSE_ON_CLOSE);
        setSize(320, 140);
        setLocationRelativeTo(null);
        setLayout(new BorderLayout());
        add(new JLabel("Currency Converter\n"), BorderLayout.CENTER);
    }

    public static synchronized AboutWindow getInstance() {
        if (instance == null) {
            instance = new AboutWindow();
        }
        return instance;
    }
}
