Test for metadata
===

## Steps to reproduce

1. Install dependencies (`uv sync` or `uv pip install -r pyproject.toml` should work)
2. Run `uv run main.py`

You'll see in the console output that the stats for the `species` column are missing `distinct_count`. It's also missing `min` and `max` but these aren't super useful.

```
Column name: species
<pyarrow._parquet.ColumnChunkMetaData object at 0x103f74130>
  file_offset: 1714
  file_path: 
  physical_type: BYTE_ARRAY
  num_values: 155
  path_in_schema: species
  is_stats_set: True
  statistics:
    <pyarrow._parquet.Statistics object at 0x103f741d0>
      has_min_max: False
      min: None
      max: None
      null_count: 5
      distinct_count: None
      num_values: 150
      physical_type: BYTE_ARRAY
      logical_type: String
      converted_type (legacy): UTF8
  geo_statistics:
    None
  compression: ZSTD
  encodings: ('PLAIN', 'RLE', 'RLE_DICTIONARY')
  has_dictionary_page: True
  dictionary_page_offset: 1588
  data_page_offset: 1648
  total_compressed_size: 126
  total_uncompressed_size: 108

```
