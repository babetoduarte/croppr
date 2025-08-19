from geopandas import GeoDataFrame
from geopandas.tools import sjoin
from pandas import read_csv
from shapely.geometry import Point
from argparse import ArgumentParser
from sys import exit
from pathlib import Path


def main(args: ArgumentParser):
    print("Hello from croppr!")

    # Handle input file
    input_file = Path(args.input)
    input_path = input_file.parent
    input_filename = input_file.stem
    input_extension = input_file.suffix

    # Handle mask file
    mask_file = args.mask

    # Handle output file
    output_file = args.output
    if output_file is None:
        output_file = input_path.joinpath(f"{str(input_filename)}_cropped{str(input_extension)}")

    # Create cropping domain from mask
    domain = GeoDataFrame.from_file(mask_file)

    # Read the input CSV file we want to crop
    points = read_csv(args.input)

    # Preserve the columns we want to write out
    out_colnames = points.columns

    # Extract and construct the coordinates from 'lat' and 'lon' columns
    points["coords"] = list(zip(points['lon'], points['lat']))

    # Make sure the coordinates are cast as Point data objects
    points["coords"] = points['coords'].apply(Point)

    # Create the georeferenced points dataframe
    geo_points = GeoDataFrame(points, geometry="coords", crs=domain.crs)

    # Find all points that are inside the mask!
    pointInPolys = sjoin(domain, geo_points, how="inner", predicate='contains')

    # Get some statistics to present to the user
    if args.verbose:
        original_points = geo_points.shape[0]
        cropped_points = pointInPolys.shape[0]
        print(f"{cropped_points}/{original_points} points found inside mask")

    # Write out new CSV of only points in polygon
    pointInPolys[out_colnames].to_csv(output_file, index=False)


def create_parser() -> ArgumentParser:
    ''' Create a command line parser for croppr
    '''
    # Create the parser
    parser = ArgumentParser(description="Croppr - CSV data cropper",
                            fromfile_prefix_chars='@')

    # Input file config
    parser.add_argument("-i", "--input", type=str, help="Path to CSV file with observations to crop. CSV MUST HAVE COLUMNS NAMES 'lat' and 'lon'!!!")

    # Cropping mask
    parser.add_argument("-m", "--mask", type=str, help="Path to Shapefile mask to crop the CSV data")

    # Output file config
    parser.add_argument("-o", "--output", type=str, default=None, help="Path and name for the output file. If none is provided, the output fill will be written at the same location of the input file, and will be named <PATH_TO_INPUT>/<INPUT_NAME>_cropped.csv")

    # Verbosity level
    parser.add_argument('-v', '--verbose', action='count', default=0, help="Verbosity")

    # Return the parser
    return parser


if __name__ == "__main__":
    # Parse command line arguments
    parser = create_parser()
    args = parser.parse_args()

    # Execute the cropping
    main(args)

    # Exit safely
    exit(0)
