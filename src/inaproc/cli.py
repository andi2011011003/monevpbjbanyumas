"""CLI proyek. Saat ini baru perintah `configure`."""
import argparse
import shutil
from pathlib import Path

from dotenv import set_key

ROOT = Path(__file__).resolve().parents[2]


def configure(nama: str, klpd: str) -> None:
    env = ROOT / ".env"
    if not env.exists():
        shutil.copyfile(ROOT / ".env.example", env)
    # Hanya menulis dua kunci ini; isi .env (termasuk token) tidak pernah dicetak.
    set_key(env, "INAPROC_NAMA_INSTANSI", nama)
    set_key(env, "INAPROC_KODE_KLPD", klpd)
    print(f"Tersimpan: {nama} ({klpd})")


def main() -> None:
    parser = argparse.ArgumentParser(prog="python -m src.inaproc.cli")
    sub = parser.add_subparsers(dest="command", required=True)
    cfg = sub.add_parser("configure", help="Simpan identitas instansi ke .env")
    cfg.add_argument("--nama", required=True)
    cfg.add_argument("--klpd", required=True)
    args = parser.parse_args()
    configure(args.nama, args.klpd)


if __name__ == "__main__":
    main()
