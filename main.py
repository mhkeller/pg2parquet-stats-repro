from pyarrow import parquet

# Open the Parquet file
parquet_file = "test.parquet"
metadata = parquet.ParquetFile(parquet_file).metadata

print(metadata)
# Prepare data for tabular display
table_data = []
headers = [
    "Column Index",
    "Name",
    "Physical Type",
    "Logical Type",
    "Num Values",
    "Null Count",
    "Min",
    "Max",
    "Compression",
    "Encodings",
    "File Offset",
    "Total Compressed Size",
    "Total Uncompressed Size",
]

for column_index in range(metadata.num_columns):
    column_meta = metadata.row_group(0).column(column_index)
    name = metadata.schema.column(column_index).name
    physical_type = column_meta.physical_type
    logical_type = (
        column_meta.statistics.logical_type if column_meta.statistics else "N/A"
    )
    print("Column name: " + name)
    print(column_meta)
    print("")
    print("")
    print("")
    print("")
