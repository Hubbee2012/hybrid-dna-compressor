import sys

def compress(text):
    if not text:
        return ""
    tokens = ["@", "#", "$", "%", "&", "*", "?", "^"]
    available_tokens = [t for t in tokens if t not in text]
    safe_text = text
    counts = {}
    for length in (4, 3):
        for i in range(len(safe_text) - length + 1):
            chunk = safe_text[i:i + length]
            if all(c in "ACGT" for c in chunk):
                counts[chunk] = counts.get(chunk, 0) + 1
    ranked = sorted(counts.items(), key=lambda x: x[1] * (len(x[0]) - 1), reverse=True)
    legend = []
    for token in available_tokens:
        for motif, freq in ranked:
            if freq >= 3 and motif not in [m for _, m in legend]:
                safe_text = safe_text.replace(motif, token)
                legend.append((token, motif))
                break
    runs = []
    current = safe_text[0]
    count = 1
    for char in safe_text[1:]:
        if char == current:
            count += 1
        else:
            runs.append((count, current))
            current = char
            count = 1
    runs.append((count, current))
    result = []
    for count, char in runs:
        if char == "~":
            result.append(f"~{count}~")
        elif count >= 4:
            result.append(f"~{count}{char}")
        else:
            result.append(char * count)
    header = ",".join(f"{t}={m}" for t, m in legend) + "\n"
    return header + "".join(result)

def decompress(compressed):
    if not compressed:
        return ""
    header, body = compressed.split("\n", 1)
    unpacked = []
    i = 0
    n = len(body)
    while i < n:
        if body[i] != "~":
            unpacked.append(body[i])
            i += 1
        else:
            i += 1
            num_start = i
            while i < n and body[i].isdigit():
                i += 1
            count = int(body[num_start:i])
            char = body[i]
            unpacked.append(char * count)
            i += 1
    text = "".join(unpacked)
    if header:
        for pair in header.split(","):
            token, motif = pair.split("=")
            text = text.replace(token, motif)
    return text

while True:
    print("-----------------")
    print("Do you want to:")
    print("--Compress a file (1)")
    print("--Decompress a file (2)")
    print("--Exit (3)")
    menu = input("").strip()
    if menu == "1":
        try:
            filename = input("Enter the filename to compress: ")
            print("-----------------")
            if not filename.endswith(".txt"):
                filename += ".txt"
            with open(filename, "r", encoding="utf-8") as infile:
                content = infile.read()
            compressed = compress(content)
            assert decompress(compressed) == content
            with open("output.rle", "w", encoding="utf-8") as out:
                out.write(compressed)
            orig_size = len(content.encode("utf-8"))
            comp_size = len(compressed.encode("utf-8"))
            print(f"Original size: {orig_size} bytes | Compressed size: {comp_size} bytes")
        except FileNotFoundError:
            print("Error: File not found.")
    elif menu == "2":
        try:
            filename = input("Enter the .rle filename to decompress: ")
            print("-----------------")
            if not filename.endswith(".rle"):
                filename += ".rle"
            with open(filename, "r", encoding="utf-8") as infile:
                content = infile.read()
            decompressed = decompress(content)
            with open("restored.txt", "w", encoding="utf-8") as out:
                out.write(decompressed)
            print("Successfully decompressed to 'restored.txt'.")
        except FileNotFoundError:
            print("Error: File not found.")
    elif menu == "3":
        print("Goodbye!")
        sys.exit()
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")
