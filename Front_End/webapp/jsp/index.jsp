<%@ page import="StockSite.StockInfo, StockSite.WebsiteImplementation" %>
<%@ page contentType="text/html;charset=UTF-8" language="java" %>
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Simple Stock Info Getter</title>
    <link rel="stylesheet" href="css/styles.css">
</head>
<body>

<h2>Welcome to my first website project</h2>

<!-- Stock search form -->
<form method="get" action="${pageContext.request.contextPath}/jsp/index.jsp">
    <input type="text" name="symbol" placeholder="Enter Stock Symbol">
    <button type="submit">Get Stock Info</button>
</form>

<%
    // Get the stock symbol from request parameter
    String symbol = request.getParameter("symbol");
    StockInfo stock = null;

    if (symbol != null && !symbol.isEmpty()) {
        try {
            WebsiteImplementation impl = new WebsiteImplementation();
            stock = impl.getStockInfo(symbol);
        } catch (Exception e) {
            out.println("<p style='color:red'>Error fetching stock data: " + e.getMessage() + "</p>");
        }
    }
%>

<!-- Display stock info if available -->
<% if (stock != null) { %>
    <div style="border: 3px solid white; padding: 20px; margin: 20px; background-color: lightblue; width: 300px; text-align: center;">
        <h3>Stock Info for <%= stock.symbol %></h3>
        <p>Predicted Price: $<%= stock.predicted_price %></p>
        <p>Daily High: $<%= stock.daily_high %></p>
        <p>Daily Low: $<%= stock.daily_low %></p>
        <p>Total Volume: <%= stock.total_volume %></p>
            <p>Open Price: $<%= stock.open_price %></p>
            <p>52-Week High: $<%= stock.fifty_two_week_high %></p>
            <p>52-Week Low: $<%= stock.fifty_two_week_low %></p>
    </div>
<% } else if (symbol != null) { %>
    <p>No data found for symbol "<%= symbol %>".</p>
<% } %>

</body>
</html>