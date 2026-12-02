 SELECT
        COUNT(*) AS total_rows,

        COUNTIF(InvoiceNo IS NULL OR TRIM(InvoiceNo) = '')
            AS missing_InvoiceNo,

        COUNTIF(StockCode IS NULL OR TRIM(StockCode) = '')
            AS missing_StockCode,

        COUNTIF(Description IS NULL OR TRIM(Description) = '')
            AS missing_Description,

        COUNTIF(Quantity IS NULL)
            AS missing_Quantity,

        COUNTIF(
            InvoiceDate IS NULL
            OR SAFE.PARSE_DATETIME('%m/%d/%Y %H:%M', InvoiceDate) IS NULL
        ) AS invalid_InvoiceDate,

        COUNTIF(UnitPrice IS NULL)
            AS missing_UnitPrice,

        COUNTIF(CustomerID IS NULL)
            AS missing_CustomerID,

        COUNTIF(Country IS NULL OR TRIM(Country) = '')
            AS missing_Country,

        COUNTIF(STARTS_WITH(InvoiceNo, 'C'))
            AS cancelled_invoices,

        COUNTIF(Quantity <= 0)
            AS non_positive_quantity,

        COUNTIF(UnitPrice <= 0)
            AS non_positive_unit_price,

        COUNT(*) - COUNT(DISTINCT TO_JSON_STRING(t))
            AS duplicate_rows,

        MIN(SAFE.PARSE_DATETIME('%m/%d/%Y %H:%M', InvoiceDate))
            AS earliest_invoice_date,

        MAX(SAFE.PARSE_DATETIME('%m/%d/%Y %H:%M', InvoiceDate))
            AS latest_invoice_date

    FROM `{table_id}` AS t