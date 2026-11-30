import sys
import time


def lirik():
    lirik = [
        ("Aku sudah terlalu jauh masuk kedalam", 0.07),
        ("aksara yang ku buat sendiri,", 0.07),
        ("Menciptakan kebahagiaan tiada henti,", 0.07),
        ("Seolah lupa itu hanyalah dunia ilusi", 0.07),
        ("Yang takkan pernah menjadi nyata", 0.07),
        ("Aku dibuat terlena pada aksara,", 0.07),
        ("Saat semua hirap yang tersisa hanyalah lara", 0.07),
        ("Dan sialnya aku sendiri yang menciptakannya.", 0.07),
    ]

    print("Aksara - r.ab\n")

    for baris, jeda in lirik:
        for huruf in baris:
            sys.stdout.write(huruf)
            sys.stdout.flush()
            time.sleep(jeda)
        print()
        time.sleep(0.4)

    print("\ncreated by. @ferdiannsy")


lirik()
