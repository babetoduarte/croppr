# Croppr - A CSV point data cropping utility  
by: Jorge A. Duarte - jduarte@ou.edu

# Use

```shell
usage: croppr.py [-h] [-i INPUT] [-m MASK] [-o OUTPUT] [-v]

Croppr - CSV data cropper

options:
  -h, --help           show this help message and exit
  -i, --input INPUT    Path to CSV file with observations to crop. CSV MUST HAVE COLUMNS NAMES 'lat' and 'lon'!!!
  -m, --mask MASK      Path to Shapefile mask to crop the CSV data
  -o, --output OUTPUT  Path and name for the output file. If none is provided, the output fill will be written at the same location of the input file, and will be named <PATH_TO_INPUT>/<INPUT_NAME>_cropped.csv
  -v, --verbose        Verbosity
```

To use croppr, first you must install the required dependencies: 
``` bash
$ pip install argparse geopandas pandas pathlib shapely
```

Then, clone this repository:
```bash
$ git clone https://github.com/babetoduarte/croppr.git
```

Navigate to croppr's project folder:
```bash
$ cd croppr
```

Then you can invoke the tool to crop your CSV data to the extents deefined in a Shapefile (in this case the included CONUS shapefile):

```bash
$ python croppr.py -i /<PATH_TO>/<CSV_POINTS_FILE>.csv -m ./data/mask/CONUS_cb_2018_us_nation_5m.shp -o /<PATH_TO>/<OUTPUT_CSV_FILE>.csv --verbose
```


