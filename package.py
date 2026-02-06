# -*- coding: utf-8 -*-

name = "x264"

version = "20240210"

authors = ["M83"]

description = "x264 H.264 encoder library - for FFmpeg"

build_requires = [
    "gcc-11.5.0"
]

build_command = "python {root}/rezbuild.py {install}"

def commands():
    env.PATH.append("{root}/bin")
    env.LD_LIBRARY_PATH.append("{root}/lib")
    env.PKG_CONFIG_PATH.append("{root}/lib/pkgconfig")

