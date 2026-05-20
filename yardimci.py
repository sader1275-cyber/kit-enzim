def proteinleri_yukle(dosya_yolu):

    proteinler = {}

    with open(dosya_yolu, "r") as file:
        lines = file.readlines()

    current = ""

    for line in lines:

        line = line.strip()

        if line.startswith(">"):

            parts = line[1:].split("|")

            isim = parts[0].strip()
            temp = float(parts[1].split(":")[1])
            ph = float(parts[2].split(":")[1])
            tip = parts[3].split(":")[1]

            proteinler[isim] = {
                "sicaklik": temp,
                "ph": ph,
                "tip": tip,
                "sekans": ""
            }

            current = isim

        else:
            proteinler[current]["sekans"] += line

    return proteinler