def parse_http_request(request_text):
    """
    Parse an HTTP request and return its components.
    """

    # Split request into lines
    lines = request_text.split("\r\n")

    # Example:
    # GET /index.html HTTP/1.1
    request_line = lines[0]

    # Split first line by spaces
    parts = request_line.split()

    # Validate request line
    if len(parts) != 3:
        raise ValueError("Invalid HTTP Request Line")

    method = parts[0]
    path = parts[1]
    version = parts[2]

    # Parse headers
    headers = {}

    for line in lines[1:]:
        # Empty line means end of headers
        if line == "":
            break

        if ": " in line:
            key, value = line.split(": ", 1)
            headers[key] = value

    return {
        "method": method,
        "path": path,
        "version": version,
        "headers": headers
    }