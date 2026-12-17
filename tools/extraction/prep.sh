#!/bin/bash
y=$1; f=$2
mkdir -p $y/img $y/pg
pdfimages -png "$f" $y/img/i
pdftoppm -r 250 -png "$f" $y/pg/p
for p in $y/pg/p-*.png; do tesseract $p ${p%.png} -l fra --psm 3 >/dev/null 2>&1; done
pdftoppm -r 90 -png "$f" $y/pg/v
