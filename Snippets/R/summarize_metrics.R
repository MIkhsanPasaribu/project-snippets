# this code summarize numeric financial metrics for a vector of prices or a data.frame with Price column
summarize_metrics <- function(data) {
    if (is.data.frame(prices)) {
        if (!("Price" %in% names(data))) stop("Data frame must contain a 'Price' column.")
        prices <- data$Price
    }
    if (!is.numeric(prices) || length(prices) == 0) stop("Input must be a numeric vector or a data frame with a 'Price' column.")
    mean_price <- mean(prices)
    median_price <- median(prices)
    sd_price <- sd(prices)
    cumulative_return <- (tail(prices, 1) / head(prices, 1)) - 1
    simple_returns <- c(NA, diff(prices) / head(prices, -1))
    return(list(mean = mean_price, median = median_price, sd = sd_price, cumulative_return = cumulative_return, simple_returns = simple_returns))
}

# This is the example usage
if (sys.nframe() == 0){
    prices <- c(100.0, 102.5, 101.0, 105.0)
    print(summarize_metrics(prices))
}