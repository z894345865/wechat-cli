"""输出格式化 — JSON (大模型友好) / Text (人类可读)"""

import json
import sys
import io


_stdout_buffer = io.TextIOWrapper(
    sys.stdout.buffer,
    encoding='utf-8',
    errors='replace',
    line_buffering=True
)


def output_json(data, file=None):
    file = file or _stdout_buffer
    json.dump(data, file, ensure_ascii=False, indent=2)
    file.write('\n')
    file.flush()


def output_text(text, file=None):
    file = file or _stdout_buffer
    file.write(text)
    if not text.endswith('\n'):
        file.write('\n')
    file.flush()


def output(data, fmt='json', file=None):
    if fmt == 'json':
        output_json(data, file)
    else:
        if isinstance(data, str):
            output_text(data, file)
        elif isinstance(data, dict) and 'text' in data:
            output_text(data['text'], file)
        else:
            output_json(data, file)
