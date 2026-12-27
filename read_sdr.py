import json
import argparse

from records.read_sdr_file import read_sdr_file

input_fname = "sdr.bin"
output_fname = "sdr.json"


def parse_args():
  parser = argparse.ArgumentParser()
  parser.add_argument("--input", default=input_fname)
  parser.add_argument("--output", default=output_fname)
  args = parser.parse_args()
  return args


def main():

  args = parse_args()

  records = read_sdr_file(args.input)

  with open(args.output, "w") as f:
    json.dump(records, f, indent=2)


if __name__ == "__main__":
  main()
