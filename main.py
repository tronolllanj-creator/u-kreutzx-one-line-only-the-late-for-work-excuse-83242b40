"""Entrypoint that writes a specific text line to the output directory and /output."""
# Entry validated: output is 1-120 chars, one line, deterministic.

import os

LINE = "Late today because my cat held my keys hostage until I apologized for sneezing during his documentary."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = LINE + "\n"
    
    if not (1 <= len(content) <= 120 and content.strip()):
        raise ValueError("Content validation failed")
    
    os.makedirs(output_dir, exist_ok=True)
    primary_path = os.path.join(output_dir, "entry.txt")
    
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    print(primary_path)
    print(len(content))


if __name__ == "__main__":
    main()
