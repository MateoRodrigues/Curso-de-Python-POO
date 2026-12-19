from classe031 import Retangulo

from rich import inspect, print


def main():
    r = Retangulo(base=1,altura=2)
    try:
        r = Retangulo()
        #r.altura = 2
        #r.base = 2
        r.medidas = (10, 10)
    except PermissionError as erro:  # noqa: BLE001
        print(f'[red]{erro}[/]')
    finally:
        inspect(r)




if __name__ == "__main__":
    main()
