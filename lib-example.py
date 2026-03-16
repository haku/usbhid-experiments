#!/usr/bin/env python3
import hid_parser
vendor_command_rdesc_raw = [
    0x06, 0x00, 0xff,  # .Usage Page (Vendor Defined Page 1)  0
    0x09, 0x01,        # .Usage (Vendor Usage 1)              3
    0xa1, 0x01,        # .Collection (Application)            5
    0x85, 0x10,        # ..Report ID (16)                     7
    0x75, 0x08,        # ..Report Size (8)                    9
    0x95, 0x06,        # ..Report Count (6)                   11
    0x15, 0x00,        # ..Logical Minimum (0)                12
    0x26, 0xff, 0x00,  # ..Logical Maximum (255)              15
    0x09, 0x01,        # ..Usage (Vendor Usage 1)             18
    0x81, 0x00,        # ..Input (Data,Arr,Abs)               20
    0x09, 0x01,        # ..Usage (Vendor Usage 1)             22
    0x91, 0x00,        # ..Output (Data,Arr,Abs)              24
    0xc0,              # .End Collection                      26
]
rdesc = hid_parser.ReportDescriptor(vendor_command_rdesc_raw)
rdesc.get_input_report_size(0x10)
for item in rdesc.get_input_items(0x10):
  print(item)
for usage, value in rdesc.parse_input_report([0x10, 0x01, 0x02, 0x03, 0x04, 0x05, 0x06, 0x07, 0x08]).items():
  print(f'{usage} = {value}')
