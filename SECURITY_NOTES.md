# Security and handoff notes

- RTSP username/password values that appeared in the original Raspberry Pi configuration and RTSP test script have been removed from this package.
- Supply the camera URL through the `CAMERA_RTSP_URL` environment variable on the target machine.
- If the credentials embedded in the original public repository were real, rotate them before further use.
- Do not commit `.env` files, passwords, API tokens, private camera URLs, or other secrets.
- The original source repository's v2 and Raspberry Pi `alarm.py` files were empty and were not needed by their corresponding app modules.
- Source code has been transferred with minor security-only sanitization of the camera configuration. No claim is made that the application has been runtime-tested.
