# Port Scanner

My first Python script — a simple TCP port scanner built while learning offensive security.
Mi primer script de Python — un escáner de puertos TCP sencillo, hecho mientras aprendo seguridad ofensiva.

```bash
python scanner.py
```

Example output / Salida de ejemplo:

```text
Puerto 631 (ipp) abierto
```

---

## 🇲🇽 Reporte del script

Importamos `socket`, que es la librería para abrir sockets en nuestra computadora. Investigándolo, un socket es como el teléfono de tu computadora: habla con servicios en la web y espera respuestas. Además importamos `sys`, que son herramientas del sistema, simplemente como buena práctica.

Realicé un `def scan_puertos(host, ports)`. Este `def` es un pedazo de código que se puede reutilizar y que espera que, cuando sea utilizado, le des un host y unos ports. Hacemos un `for` porque es la opción —o más bien el ciclo— que se repite exactamente las veces que le dices; esto, combinado con `port in ports`, hace que por cada puerto en ports se ejecute el `for`.

`sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)`: en esta línea preparamos el teléfono para marcar a los puertos a través de IPv4 (por `AF_INET`; si quisiéramos IPv6 sería `AF_INET6`), y luego metemos el protocolo TCP, que es el más confiable.

`sock.settimeout(1)`: aquí marcamos un temporizador de 1 segundo que durará la llamada del socket al puerto. Con esto evitamos que se quede en un bucle esperando la respuesta de un puerto cerrado o filtrado, así que asumimos que, si no contesta en 1 segundo, pasamos al siguiente.

`result = sock.connect_ex((host, port))`: guardamos en `result` el resultado de la conexión al host y al puerto. `sock.connect_ex` sirve para ver si el puerto está abierto, y el `_ex` actúa como complemento para que, si hay un error, no se marque como error y solo devuelva un número, donde 0 es éxito y cualquier número distinto de 0 es fallo.

Luego realicé un `if`: si el `result` es igual a 0, intentará `servicio = socket.getservbyport(port)`, que sirve para encontrar cómo se llama el puerto abierto, con una excepción para que, si el servicio no tiene nombre o está oculto, salga "desconocido". Después solo imprimo el resultado: el puerto y el servicio. Al final cierro el `sock` para no dejar conexiones colgadas.

Al final solo hago que se ejecute el código en un host y en un rango (que será `ports`), y encontré que en mi computadora tengo el puerto 631 abierto, que es `ipp`, para impresoras.

¿Por qué no poner `else`? Para tener un filtro que solo me muestre lo que está abierto.

## 🇺🇸 Script report

> Written by me to practice English — corrections welcome.

I import socket and sys, where socket is a library that lets you open a socket on your computer, so this socket can talk to other services. I make a def — a def is reusable code — called `scan_puertos(host, ports)`. This def expects, when I call it, a host (an IP) and ports (a range), and I continue with a for loop. Why for? Because for can run a defined number of times; in this case the times are each port in ports, so for each port in ports this def has to run the code.

Continuing on line 6, I prepare an open socket that tries to call the ports, and then I set a timeout of 1 sec to wait, so the socket can't get stuck on a port.

Continuing with the code, the variable result holds a 1 or 0 depending on `sock.connect_ex`, where `_ex` acts like this: if there is an error, instead of crashing it sends a number — non-zero if error, 0 if success.

If everything is good, then there is a try that handles getting the name of the port, with an except for an error if the service has no name or something strange, and finally it closes the socket so I don't leave connections hanging.

Finally, I call the def `scan_puertos` and pass the host and a `range(1, 1025)`. I found my computer has port 631 open, and it is a service, ipp, for printers.

---

<sub>For educational purposes and authorized testing only. / Con fines educativos y pruebas autorizadas únicamente.</sub>
