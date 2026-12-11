import pytest


@pytest.mark.parametrize(
    "method,path",
    [
        ('get_html', '/'),
        ('get_html', '/contributions'),
        ('get_html', '/contributions/abrahammonpa'),
        ('get_html', '/parameters'),
        ('get_html', '/parameters/1007#2/14.4/145.3'),
        ('get_html', '/languages'),
        ('get_html', '/languages/abrahammonpa-LishLish'),
        ('get_dt', '/values'),
        ('get_dt', '/values?contribution=aaleykusunda'),
        ('get_dt', '/values?language=abrahammonpa-LishLish'),
        ('get_dt', '/values?parameter=1003'),
    ])
def test_pages(app, method, path):
    getattr(app, method)(path)
