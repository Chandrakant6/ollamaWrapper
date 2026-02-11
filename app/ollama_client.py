import subprocess

def stream_ollama(prompt: str, model: str = "mistral"):
    """
    Streams Ollama output line by line.
    """
    # Start Ollama process
    proc = subprocess.Popen(
        ["ollama", "run", model],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    # Send the prompt
    proc.stdin.write(prompt + "\n")
    proc.stdin.flush()
    proc.stdin.close()

    # Read stdout line by line
    for line in proc.stdout:
        yield line.strip()  # yield each line as it comes

    proc.wait()

