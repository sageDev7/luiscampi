"""Genera img/staff-*.jpg (800x960) desde las fotos originales de la raíz."""
from PIL import Image
import shutil
CAJAS = {"campi": (140, 250, 773, 1010), "martinich": None, "leza": None}
for n, caja in CAJAS.items():
    im = Image.open(f"{n}-foto.jpeg").convert("L")
    if caja: im = im.crop(caja)
    im.resize((800, 960), Image.LANCZOS).convert("RGB").save(f"img/staff-{n}.jpg", quality=86, optimize=True, progressive=True)
    shutil.copy(f"img/staff-{n}.jpg", f"_subir/img/staff-{n}.jpg")
