# this code is to clean and enrich data.frame with Date and price columns
# it will clean date to date class , sorts by date, and compute returns
# it will return the cleaned data.frame with a new column with returns
clean_financial_data <- function(df) {
    if (!("Date" %in% names(df)) || !("Price" %in% names(df))) {
        stop("Data frame must contain a 'Date' and 'Price' column.")
    }
    df$Date <- as.Date(df$Date)
    df <- df[order(df$Date), ]
    df$Return <- c(NA, diff(df$Price) / head(df$Price, -1))
    return(df)
}

# This is the example usage
if (sys.nframe() == 0){
    df <- data.frame(Date = c("2025-10-05", "2025-10-06", "2025-10-07", "2025-10-08"),
                     Price = c(100.0, 102.5, 101.0, 105.0))
    print(clean_financial_data(df))
}