from pathlib import Path
from PIL import Image

IMAGE_EXTENSIONS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".bmp",
    ".tif",
    ".tiff",
    ".webp",
    ".gif",
}


def image_to_bitstream(
    image_path: Path,
    threshold: int = 128,
    invert: bool = False,
    add_newlines: bool = False,
) -> tuple[int, int, str]:
  """Convert an image into a binary string of '0' and '1' characters."""
  with Image.open(image_path) as img:
    gray = img.convert("L")
    width, height = gray.size
    pixels = list(gray.getdata())

  if invert:
    bits = ["0" if p >= threshold else "1" for p in pixels]
  else:
    bits = ["1" if p >= threshold else "0" for p in pixels]

  if add_newlines:
    rows = ["".join(bits[r * width : (r + 1) * width]) for r in range(height)]
    bitstream = "\n".join(rows)
  else:
    bitstream = "".join(bits)

  return width, height, bitstream


def folder_images_to_bitstreams(
    input_folder: str | Path,
    output_folder: str | Path,
    threshold: int = 128,
    invert: bool = False,
    add_newlines: bool = False,
    recursive: bool = False,
) -> None:
  """Find all images in `input_folder` and save each bitstream as a .txt file in `output_folder`."""
  in_dir = Path(input_folder)
  out_dir = Path(output_folder)

  if not in_dir.exists():
    raise FileNotFoundError(f"Input folder does not exist: {in_dir}")

  out_dir.mkdir(parents=True, exist_ok=True)

  candidates = in_dir.rglob("*") if recursive else in_dir.iterdir()
  image_files = sorted(
      p
      for p in candidates
      if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS
  )

  if not image_files:
    print(f"No supported images found in: {in_dir}")
    return

  print(f"Found {len(image_files)} image(s) in {in_dir}\n")

  for img_path in image_files:
    try:
      width, height, bitstream = image_to_bitstream(
          img_path,
          threshold=threshold,
          invert=invert,
          add_newlines=add_newlines,
      )

      # Preserve subfolder structure if recursive=True
      relative_parent = (
          img_path.parent.relative_to(in_dir) if recursive else Path(".")
      )
      target_txt = out_dir / relative_parent / f"{img_path.stem}.txt"
      target_txt.parent.mkdir(parents=True, exist_ok=True)
      target_txt.write_text(bitstream, encoding="utf-8")

      bit_count = len(bitstream.replace("\n", ""))
      print(
          f"[OK] {img_path.name} -> {target_txt.name} ({width}x{height},"
          f" {bit_count} bits)"
      )

    except Exception as exc:
      print(f"[ERROR] {img_path.name}: {exc}")


if __name__ == "__main__":
  folder_images_to_bitstreams(
      input_folder=r"C:\Users\nergizKH\Nergiz\NovelCompressionMethod\Binary images",
      output_folder=r"C:\Users\nergizKH\Nergiz\NovelCompressionMethod\Bitstreams",
      threshold=128,
      invert=False,
      add_newlines=False,
      recursive=False,  # Set to True to include images inside subfolders too
  )