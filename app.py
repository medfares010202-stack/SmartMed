from urllib.parse import parse_qs
from SmartMed import render, csv_text


def application(environ, start_response):
    path = environ.get('PATH_INFO', '/')
    headers = [('X-Content-Type-Options', 'nosniff'), ('Content-Security-Policy', "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; base-uri 'none'")]
    if path == '/':
        body = render(parse_qs(environ.get('QUERY_STRING', ''))).encode('utf-8')
        status, content_type = '200 OK', 'text/html; charset=utf-8'
    elif path == '/catalogue.csv':
        body = csv_text().encode('utf-8-sig')
        status, content_type = '200 OK', 'text/csv; charset=utf-8'
        headers.append(('Content-Disposition', 'attachment; filename="smartmed_catalogue.csv"'))
    else:
        status, content_type, body = '404 Not Found', 'text/plain; charset=utf-8', b'Not found'
    start_response(status, headers + [('Content-Type', content_type), ('Content-Length', str(len(body)))])
    return [body]
