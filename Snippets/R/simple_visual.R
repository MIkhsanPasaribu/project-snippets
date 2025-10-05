# this code is to create a simple line plot of price vs date
create_price_plot <- function(df, output_file = "price_plot.png"){
    if (!("Date" %in% names(df)) |\ !("Price" %in% names(df))) {
        stop("Data frame must contain a 'Date' and 'Price' column.")
    }
    df$Date <- as.Date(df$Date)
    df <- df[order(df$Date), ]
    png(filename = output_file, width = 800, height = 600)
    plot(df$Date, df$Price, type = "l", col = "blue", xlab = "Date", ylab = "Price", main = "Price over Time")
    dev.off()
}

# This is the example usage
if (sys.nframe() == 0){
    df <- data.frame(Date = c("2025-10-05", "2025-10-06", "2025-10-07", "2025-10-08"),
                     Price = c(100.0, 102.5, 101.0, 105.0))
    create_price_plot(df)
    cat("Plot saved to price_plot.png")
}