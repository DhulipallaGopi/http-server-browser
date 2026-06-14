def build_response(status_code, content_type, body):
    status_messages = {
        200: "OK",
        404: "Not Found",
        500: "Internal Server Error"
    }

    status_text = status_messages.get(status_code, "OK")

    response = (
        f"HTTP/1.1 {status_code} {status_text}\r\n"
        f"Content-Type: {content_type}\r\n"
        f"Content-Length: {len(body.encode())}\r\n"
        f"\r\n"
        f"{body}"
    )

    return response