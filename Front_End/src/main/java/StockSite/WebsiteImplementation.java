package StockSite;
import jakarta.servlet.RequestDispatcher;
import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import java.io.IOException;
import com.google.gson.Gson;

/**
 * Servlet implementation class WebsiteImplementation
 */
@WebServlet("/WebsiteImplementation")
public class WebsiteImplementation extends HttpServlet {
	private static final long serialVersionUID = 1L;
       
    /**
     * @see HttpServlet#HttpServlet()
     */
    public WebsiteImplementation() {
        super();
        // TODO Auto-generated constructor stub
    }
    public StockInfo getStockInfo(String symbol) {
        try {
            // Call your Python FastAPI backend
            String json = StockAPIClient.getStockJson(symbol);

            // Convert JSON string to StockInfo object
            Gson gson = new Gson();
            return gson.fromJson(json, StockInfo.class);

        } catch (Exception e) {
            e.printStackTrace();
            return null;
        }
    }

	/**
	 * @see HttpServlet#doGet(HttpServletRequest request, HttpServletResponse response)
	 */

	/**
	 * @see HttpServlet#doPost(HttpServletRequest request, HttpServletResponse response)
	 */
	protected void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
		// TODO Auto-generated method stub
		doGet(request, response);
	}
	protected void doGet(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
		//response.getWriter().println("Welcome to my AI powered Stock Trading Website");
		
		RequestDispatcher dispatcher = request.getRequestDispatcher("jsp/index.jsp");
		dispatcher.forward(request, response);
		
		String name = request.getParameter("username");
		System.out.println("User typed: " + name);
		
		 String symbol = request.getParameter("symbol"); // e.g., ?symbol=AAPL
	        WebsiteImplementation websiteImpl = new WebsiteImplementation();
	        StockInfo info = websiteImpl.getStockInfo(symbol);

	        request.setAttribute("stock", info); // pass to JSP
	        request.getRequestDispatcher("/stock.jsp").forward(request, response);
	}
	
	public void onSearchButtonClick(String symbol) {
        try {
            // Get JSON from Python API
            String json = StockAPIClient.getStockJson(symbol);

            // Parse JSON into Java object
            Gson gson = new Gson();
            StockInfo info = gson.fromJson(json, StockInfo.class);

            // Update your labels or JSP variables
            System.out.println("Predicted Price: " + info.predicted_price);
            // example: priceLabel.setText("$" + info.predicted_price);

        } catch (Exception e) {
            e.printStackTrace();
        }
    }
	
}
