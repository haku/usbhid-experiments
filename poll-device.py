#!/usr/bin/env python3

import hid
import hid_parser
import sys
import time
import traceback

vid = 0x047f
pid = 0xac2b

prev_msgs = {}

with hid.Device(vid, pid) as dev:
  desc_raw = dev.get_report_descriptor()
  print(f"desc len:{len(desc_raw)}")
  #print(" ".join(f"{byte:02X}" for byte in desc_raw))
  descriptor = hid_parser.ReportDescriptor(desc_raw)

  print(f"inputs:  {sorted(descriptor.input_report_ids)}")
  print(f"outputs: {sorted(descriptor.feature_report_ids)}")

  #for ri in sorted(descriptor.input_report_ids):
  #  print(f"report {ri}: {descriptor.get_input_report_size(ri)}")
  #  for item in descriptor.get_input_items(ri):
  #    print(item)

  #for fi in sorted(descriptor.feature_report_ids):
  #  print(f"report {fi}: {descriptor.get_feature_report_size(fi)}")
  #  for item in descriptor.get_feature_items(fi):
  #    print(item)

def myparse_to_bin(items, data):
  bstr = ""
  for item in items:
    bits = hid_parser._data_bit_shift(data, item.offset, item.size)
    value = int.from_bytes(bits, byteorder='little')
    usage = item.usage.usage if hasattr(item, "usage") else 0
    #print(f"{usage:#06x}  {value:04x}  {value:16b}  {value:>6}")
    bstr += f"{value:0{item.size.bit}b} "
  return bstr

def check_for_changes(typ, report_id, bstr):
  prev_bstr = prev_msgs.get(f"{typ}{report_id}")
  prev_msgs[f"{typ}{report_id}"] = bstr

  if not prev_bstr:
    print(bstr)
    return

  line = ""
  for n in range(0, len(bstr)):
    new = bstr[n]
    prev = prev_bstr[n]
    if new != prev:
      line += f"\033[7m{new}\033[0m"
    else:
      line += new
  print(line)

def get_input_report(dev, report_id):
  try:
    data = dev.get_input_report(report_id, 64)
    if data:
      #print(f"in {report_id:02X}:", " ".join(f"{byte:02X}" for byte in data), f"({len(data)} bytes)")
      print(f"in {report_id:02X}: ", end="")
      bstr = myparse_to_bin(descriptor.get_input_items(report_id), data[1:])
      check_for_changes("i", report_id, bstr)
      #for usage, value in descriptor.parse_input_report(data).items():
      #  print(f'{usage} = {value}')
  except Exception as e:
    print("exception:", type(e), e)
    #print(traceback.format_exc())

def get_feature_report(dev, report_id):
  try:
    data = dev.get_feature_report(report_id, 64)
    if data:
      #print(f"ft {report_id:02X}:", " ".join(f"{byte:02X}" for byte in data), f"({len(data)} bytes)")
      print(f"in {report_id:02X}: ", end="")
      bstr = myparse_to_bin(descriptor.get_feature_items(report_id), data[1:])
      check_for_changes("f", report_id, bstr)
      #for usage, value in descriptor.parse_feature_report(data).items():
      #  print(f'{usage} = {value}')
  except Exception as e:
    print("exception:", type(e), e)
    #print(traceback.format_exc())

def read_reports(dev):
  get_input_report(dev, 0x0e)
  get_feature_report(dev, 0x0f)

with hid.Device(vid, pid) as dev:
  while True:
    read_reports(dev)
    time.sleep(15)

sys.exit(0)

with hid.Device(vid, pid) as dev:
  print(dev)
  while True:
    data = dev.read(4)
    if data:
      hex_data = " ".join(f"{byte:02X}" for byte in data)
      print(hex_data)
