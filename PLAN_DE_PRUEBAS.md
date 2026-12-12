# Plan de pruebas: Conversor de bases numéricas

**Universidad Nacional de Colombia, Sede Medellín**
**Asignatura:** Testing de software
**Grupo 13**, proyecto "Conversor de bases numéricas" (Entrega 1: aplicación de consola, Entrega 2: API REST)

| Integrante  
| --------------------------------- |
| Julian David Alzate Giraldo |
| Samuel Alejandro Estepa Estupiñan |
| Samuel Macias Vergara |

---

## 1. Introducción y sistema bajo prueba

Las computadoras representan los números de una forma distinta a la que usamos a diario. El conversor de bases numéricas recibe un entero no negativo escrito en decimal, binario, octal o hexadecimal y lo muestra en las cuatro bases. Además puede mostrar, paso a paso, el método de divisiones sucesivas de decimal a binario. Está pensado para un estudiante de informática o matemáticas, o para un docente que prepara ejemplos.

Reglas del enunciado que más condicionan las pruebas:

- Solo enteros no negativos, con valor decimal máximo de 1.000.000.
- El número solo puede tener símbolos de su base: un `2` no es válido en binario y una `G` no lo es en hexadecimal.
- Las letras A a F se aceptan en mayúscula o minúscula, pero el resultado siempre sale en mayúscula y sin ceros a la izquierda.
- Los ceros a la izquierda se aceptan y no cambian el valor.

### Requisitos funcionales

| ID    | Requisito resumido                                                                                                     |
| ----- | ---------------------------------------------------------------------------------------------------------------------- |
| RF-01 | Al iniciar, mostrar bienvenida y menú (decimal, binaria, octal, hexadecimal, salir)                                    |
| RF-02 | Si la opción del menú no existe, mostrar error y volver a pedirla                                                      |
| RF-03 | Pedir el número escrito en la base de origen elegida                                                                   |
| RF-04 | Si el número está vacío, mostrar error y volver a pedirlo                                                              |
| RF-05 | Si el número tiene un símbolo ajeno a la base, mostrar un error que **indique el símbolo** y volver a pedirlo          |
| RF-06 | En hexadecimal, aceptar A-F en mayúscula o minúscula                                                                   |
| RF-07 | Aceptar ceros a la izquierda sin cambiar el valor                                                                      |
| RF-08 | Si el valor decimal es mayor que 1.000.000, mostrar error y volver a pedirlo                                           |
| RF-09 | Calcular el valor decimal con el método posicional                                                                     |
| RF-10 | Obtener otra base con divisiones sucesivas, leyendo los residuos de abajo hacia arriba                                 |
| RF-11 | Mostrar el valor en las cuatro bases, cada uno con el nombre de su base                                                |
| RF-12 | Mostrar el hexadecimal en mayúscula y sin ceros a la izquierda                                                         |
| RF-13 | Preguntar si se quiere ver el procedimiento de decimal a binario, y repetir la pregunta si la respuesta no es sí ni no |
| RF-14 | Si se pide, mostrar cada división entre 2 con dividendo, cociente y residuo, y los residuos de abajo hacia arriba      |
| RF-15 | Si el valor es cero, mostrar directamente 0 sin divisiones                                                             |
| RF-16 | Volver al menú después de cada conversión                                                                              |
| RF-17 | Al salir, mostrar cuántas conversiones se hicieron y cerrar                                                            |

### Las dos entregas

**Entrega 1: aplicación de consola.** Está en Python (unas 230 líneas). `index.py` contiene solo el flujo (menú, pedir datos, mostrar resultados) y la lógica vive en `func/`: `conversions.py` convierte, `verify.py` valida y `prints.py` dibuja el logo y el menú. Esa separación nos permite probar la lógica sin teclado ni pantalla.

**Entrega 2: API REST.** La misma aplicación expuesta con FastAPI (unas 275 líneas) más una interfaz web de una sola página que la consume. Todo vive en memoria, sin bases de datos ni servicios externos. Como una API no tiene pantalla ni teclado, cada requisito interactivo se traduce a un endpoint: la pregunta "¿ver los pasos?" (RF-13) es un endpoint aparte que el cliente consulta solo si quiere, y "volver al menú" (RF-16) es la garantía de que cada petición es independiente. Se agregan dos usuarios de prueba con ficha de acceso, un historial por usuario, códigos de estado HTTP y un formato de error uniforme `{"error": "..."}`.

| Método             | Ruta                       | Para qué sirve                                              |
| ------------------ | -------------------------- | ----------------------------------------------------------- |
| GET                | `/bases`                   | Menú de bases (pública)                                     |
| POST               | `/conversiones`            | Convertir un número y guardarlo en el historial del usuario |
| GET                | `/conversiones`            | Historial propio                                            |
| GET / PUT / DELETE | `/conversiones/{id}`       | Consultar, reemplazar o eliminar una conversión propia      |
| GET                | `/conversiones/{id}/pasos` | Procedimiento de divisiones sucesivas                       |
| GET                | `/sesion`                  | Cuántas conversiones ha realizado el usuario                |

---

## 2. Objetivos de prueba

| Objetivo                   | Objetivo medible                                                               | Meta                          | Resultado                    |
| -------------------------- | ------------------------------------------------------------------------------ | ----------------------------- | ---------------------------- |
| Cumplir los requisitos     | Cada RF-01 a RF-17 tiene al menos una prueba o verificación                    | Cobertura de requisitos 100 % | 17/17 en las dos entregas    |
| Verificar la funcionalidad | Conversiones, validación y pasos correctos en todos los casos diseñados        | 100 % de los casos pasan      | 91 de 91 pruebas automáticas |
| Cobertura de código        | Cada línea de la lógica se ejecuta al menos una vez                            | 100 % de sentencias           | 100 % en `func/` y en `app/` |
| Calidad de las pruebas     | Las pruebas detectan defectos introducidos a propósito                         | 100 % detectados              | 13 de 13                     |
| Mensajes claros            | Cada error explica qué pasó y, según RF-05, nombra el símbolo                  | 100 % de los errores          | Cumplido                     |
| Seguridad de la API        | Un usuario no ve ni modifica lo de otro, y el cliente no impone datos internos | 0 accesos indebidos           | 0                            |
| Riesgos controlados        | Los riesgos altos y medios tienen casos de prioridad alta                      | 100 % cubiertos               | Cumplido                     |

---

## 3. Alcance de las pruebas

### Dentro del alcance

| Funcionalidad                                            | Requisitos                  | Por qué                                            |
| -------------------------------------------------------- | --------------------------- | -------------------------------------------------- |
| Validación de la entrada                                 | RF-04 a RF-07               | Es donde más combinaciones de datos hay            |
| Valor máximo de 1.000.000                                | RF-08                       | Los errores de límite son los más comunes          |
| Conversión a decimal y desde decimal                     | RF-09 a RF-12               | Es la lógica central                               |
| Procedimiento de divisiones sucesivas                    | RF-13 a RF-15               | Es lo que distingue al proyecto de una calculadora |
| Flujo del menú, respuesta y/n, conteo de sesión          | RF-01 a RF-03, RF-16, RF-17 | Es entrada y salida interactiva                    |
| Autenticación y autorización (API)                       | propio de la API            | Una API compartida debe separar a los usuarios     |
| Protocolo HTTP: códigos, cabeceras, 404, 405, CORS (API) | propio de la API            | Es el contrato con cualquier cliente               |
| Forma de las respuestas (API)                            | propio de la API            | Un cambio de formato rompe a los clientes          |

### Fuera del alcance

| Qué                                                                     | Motivo                                                                                                 |
| ----------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| Pruebas automáticas de la pantalla de consola (`input()` y `print()`)   | Se cubren con ejecución manual guiada (sección 10.2)                                                   |
| Pruebas automáticas de la interfaz web                                  | Es una demostración sencilla; se revisó su sintaxis, se simularon sus peticiones y se miró una captura |
| Rendimiento bajo carga                                                  | Es una aplicación local; solo se verifica que cada respuesta tarde menos de 1 segundo                  |
| Seguridad avanzada (cifrado, bloqueo por intentos, caducidad de fichas) | Las fichas son fijas y de prueba                                                                       |
| Bases de datos y servicios externos                                     | No existen en el proyecto                                                                              |
| Negativos, decimales u otras bases                                      | El enunciado las excluye                                                                               |

---

## 4. Enfoque de pruebas

| Enfoque             | ¿Se usa? | Cómo                                                                                                            |
| ------------------- | -------- | --------------------------------------------------------------------------------------------------------------- |
| Caja negra          | Sí       | Casos diseñados desde los requisitos: partición de equivalencia, valores límite y consistencia por ida y vuelta |
| Caja blanca         | Sí       | Casos diseñados leyendo el código: decisiones, condiciones y bucles                                             |
| Automatizado        | Sí       | `unittest` dentro de notebooks; cada notebook termina con una aserción que falla si algo no pasa                |
| Manual guiado       | Sí       | Ejecución de la aplicación de consola con entradas preparadas (sección 10.2)                                    |
| Regresión           | Sí       | Los tres notebooks se repiten completos tras cada ajuste                                                        |
| Pruebas de mutación | Sí       | Introducimos defectos a propósito y comprobamos que las pruebas fallan                                          |

Dos decisiones del enfoque merecen mención:

- **Entrega 1:** las pruebas llaman a las funciones de `func/` directamente.
- **Entrega 2:** ninguna prueba llama al código. Todas, incluidas las de caja blanca, envían peticiones HTTP a la API levantada en el equipo y revisan lo que contesta. La caja blanca se diseña leyendo el código, pero se ejecuta con peticiones, y la cobertura se mide dentro del servidor mientras las atiende.

Para la API agregamos tres tipos de verificación propios: contrato (cada respuesta trae exactamente los campos y tipos esperados), seguridad (401 frente a 403, y los riesgos 1 y 3 del OWASP API Security Top 10) y propiedades de los métodos HTTP (seguridad e idempotencia).

---

## 5. Análisis de riesgos (FMEA)

Severidad (S), ocurrencia (O) y dificultad de detección (D) van de 1 a 10. RPN = S × O × D, con 200 o más como riesgo alto y de 100 a 199 como medio. Las notas son una propuesta del equipo para validar en la revisión (sección 14).

| ID   | Modo de fallo                                                                         | Efecto                                                  | Req.         | S   | O   | D   | RPN | Nivel |
| ---- | ------------------------------------------------------------------------------------- | ------------------------------------------------------- | ------------ | --- | --- | --- | --- | ----- |
| R-01 | La validación acepta entradas que no son de la base (prefijos, signos, guiones bajos) | Valores incorrectos o cierre inesperado                 | RF-05        | 7   | 6   | 6   | 252 | Alto  |
| R-07 | El flujo del menú maneja mal las respuestas y/n o el conteo de sesión                 | Resultados que faltan o pasos que aparecen sin pedirlos | RF-13, RF-17 | 6   | 6   | 7   | 252 | Alto  |
| R-08 | (API) Un usuario consulta o cambia conversiones de otro                               | Fuga de datos entre usuarios                            | seguridad    | 9   | 4   | 5   | 180 | Medio |
| R-04 | El límite de 1.000.000 se aplica mal (por ejemplo `>=` en lugar de `>`)               | Se rechaza un valor válido o se acepta uno que no       | RF-08        | 7   | 5   | 5   | 175 | Medio |
| R-09 | (API) El cliente impone el `id` o el dueño de una conversión                          | Suplantación o datos pisados                            | seguridad    | 7   | 3   | 5   | 105 | Medio |
| R-10 | (API) Códigos de error inconsistentes o sin `Allow` / `WWW-Authenticate`              | Los clientes no entienden el error                      | HTTP         | 5   | 5   | 4   | 100 | Medio |
| R-05 | Las divisiones sucesivas salen incorrectas o desordenadas                             | El procedimiento didáctico confunde                     | RF-10, RF-14 | 6   | 4   | 4   | 96  | Bajo  |
| R-03 | Letras hexadecimales mal mapeadas o minúsculas en el resultado                        | Hexadecimal incorrecto                                  | RF-06, RF-12 | 7   | 4   | 3   | 84  | Bajo  |
| R-02 | Error en la fórmula posicional                                                        | Todo el cálculo sale mal                                | RF-09        | 9   | 3   | 3   | 81  | Bajo  |
| R-11 | (API) El total de sesión cuenta mal                                                   | Conteo incorrecto                                       | RF-17        | 5   | 4   | 4   | 80  | Bajo  |
| R-06 | El caso del cero está mal tratado                                                     | El 0 falla en alguna base                               | RF-15        | 6   | 4   | 3   | 72  | Bajo  |
| R-12 | (API) La interfaz web no puede llamar a la API por CORS                               | La página queda en blanco                               | frontend     | 4   | 5   | 3   | 60  | Bajo  |

Los dos riesgos altos, ambos de entrada y salida, recibieron casos de prioridad alta y ejecución manual. Los medios tienen pruebas explícitas. R-02 es bajo por lo corta que es la fórmula, pero tiene la severidad más alta, así que se cubre con pruebas en las tres bases.

---

## 6. Recursos y estimación

| Recurso                         | Detalle                                                                             |
| ------------------------------- | ----------------------------------------------------------------------------------- |
| Personal                        | Integrantes del grupo 13, con roles de analista de pruebas, desarrollador y revisor |
| Lenguaje y pruebas              | Python 3.12.3 con `unittest` y `trace`                                              |
| Ejecución de pruebas            | Jupyter (ipykernel 7.4.0, nbconvert 7.18.0)                                         |
| Marco de la API                 | FastAPI 0.168.0, Starlette 1.10.0, uvicorn 0.56.0, Pydantic 2.14.4                  |
| Verificación de la interfaz web | Node.js 24 (sintaxis) y Firefox 159 sin pantalla (captura)                          |
| Infraestructura                 | Un computador personal con Linux; sin servidores ni red externa                     |
| Presupuesto                     | No aplica: proyecto académico con herramientas libres                               |

Estimación por tareas, de abajo hacia arriba. Las horas son una estimación de planificación que debe ajustarse con el tiempo real del equipo.

| ID  | Actividad                                           | Horas | Depende de |
| --- | --------------------------------------------------- | ----- | ---------- |
| A1  | Estudiar el enunciado y analizar riesgos            | 3     | -          |
| A2  | Diseñar casos de la Entrega 1                       | 6     | A1         |
| A3  | Automatizar las pruebas de la Entrega 1             | 10    | A2         |
| A4  | Ejecución manual guiada de la consola               | 4     | A3         |
| A5  | Diseñar la API y sus casos                          | 8     | A3         |
| A6  | Automatizar las pruebas de la API y medir cobertura | 14    | A5         |
| A7  | Pruebas de mutación y revisión                      | 4     | A4, A6     |
| A8  | Documento del plan                                  | 8     | A7         |

Total estimado: 57 horas.

---

## 7. Cronograma

Las fechas de la Entrega 1 salen del historial de Git.

| Hito                                                                             |
| -------------------------------------------------------------------------------- |
| Inicio del proyecto y menú principal                                             |
| Conversiones, operaciones y flujo completo                                       |
| Notebooks de caja negra y caja blanca de la Entrega 1                            |
| Reorganización en `parte1_app` y `parte2_api`                                    |
| API, interfaz web y notebook de pruebas                                          |
| Ajustes finales de la validación y del flujo de la consola, y regresión completa |
| Plan de pruebas                                                                  |

```
A1 -> A2 -> A3 -> A4 --------\
              \               -> A7 -> A8
               -> A5 -> A6 --/
```

---

## 8. Diseño de casos de prueba

Los casos de la Entrega 1 se identifican como `CP-nn` (caja negra) y `WB-nn` (caja blanca) dentro de cada clase de su notebook. En la Entrega 2 son `cpNN` y `wbNN`, y cada prueba agrupa varias peticiones.

### 8.1 Entrega 1, caja negra: 37 casos

**Validación de entrada** (`verifyNumType` e `invalidSymbol`, 14 casos)

| Casos         | Entrada                            | Esperado                                                            | Req.         |
| ------------- | ---------------------------------- | ------------------------------------------------------------------- | ------------ |
| CP-01 a CP-03 | `1010` (2), `707` (8), `FF` (16)   | Válido                                                              | RF-05, RF-06 |
| CP-04 a CP-06 | `2` (2), `8` (8), `G` (16)         | Inválido                                                            | RF-05        |
| CP-07         | cadena vacía                       | Inválido                                                            | RF-04        |
| CP-08         | `ff` (16)                          | Válido                                                              | RF-06        |
| CP-09         | `0010` (2)                         | Válido                                                              | RF-07        |
| CP-10 a CP-12 | `0xff` (16), `1_0` (10), `+5` (10) | Inválido: son textos que Python acepta pero no pertenecen a la base | RF-05        |
| CP-13         | `101` (2)                          | Válido: se ignoran los espacios de los extremos                     | RF-05        |
| CP-14         | `1012` (2), `1g` (16), `1010` (2)  | El símbolo que falla es `2`, `G` y ninguno                          | RF-05        |

**Negativos y decimales** (4 casos): `10` y `0` se aceptan; `-5` y `1.23` se rechazan.

**Valor decimal** (`toDecimal`, 5 casos, RF-09): `1010`(2)=10, `17`(8)=15, `FF`(16)=255, `ff`(16)=255, `0010`(2)=2.

**Decimal a otras bases** (`decimalTo`, 7 casos)

| Casos         | Entrada                             | Esperado                                                                   | Req.         |
| ------------- | ----------------------------------- | -------------------------------------------------------------------------- | ------------ |
| CP-01 a CP-03 | 10 a binario, 64 a octal, 255 a hex | `1010`, `100`, `FF`                                                        | RF-10, RF-11 |
| CP-04         | 2748 a hex                          | `ABC`                                                                      | RF-12        |
| CP-05         | 16 a hex                            | `10`                                                                       | RF-12        |
| CP-06         | pasos de 10 a binario               | primera línea `10 / 2 = 5 remainder = 0`, última `1 / 2 = 0 remainder = 1` | RF-14        |
| CP-07         | 0                                   | `0` y sin pasos                                                            | RF-15        |

**Valores límite** (4 casos, RF-08, RF-15): 0, 999.999 y 1.000.000 se aceptan; 1.000.001 se rechaza.

**Consistencia entre bases** (3 casos, RF-11): `1010`(2), `17`(8) y `FF`(16) producen sus valores correctos en las cuatro bases.

### 8.2 Entrega 1, caja blanca: 20 casos

| Código                            | Qué se recorre                                                                                                                                                                                                                                                                            | Casos         |
| --------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------- |
| `verifyNumType` / `invalidSymbol` | Condición compuesta `no vacío y sin símbolo inválido`, y el bucle sobre los símbolos con 0, 1 y varias vueltas: número válido, símbolo inválido en la primera vuelta, hex en minúscula, ceros a la izquierda, vacío, prefijos y signos tras varias vueltas válidas, y el símbolo devuelto | WB-01 a WB-07 |
| `verifyNoNegOrDec`                | Condición `-` **o** `.`: ninguna, solo `-`, solo `.` (el `or` corta, así que cada condición necesita su caso)                                                                                                                                                                             | WB-01 a WB-03 |
| `toDecimal`                       | Atajo del `0`; bucle con 1, 2 y 4 vueltas                                                                                                                                                                                                                                                 | WB-01 a WB-04 |
| `decimalTo`                       | Atajo del `0`; bucle con 1 y 4 vueltas; la línea que cambia 10 a 15 por A a F                                                                                                                                                                                                             | WB-01 a WB-04 |
| Flujo completo                    | Camino con valor distinto de cero y camino del cero por las dos funciones                                                                                                                                                                                                                 | WB-01, WB-02  |

### 8.3 Entrega 2, caja negra por HTTP: 26 pruebas

| Prueba                     | Qué comprueba                                                                                                                                                                        |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `CrearBB.cp01`             | Menú: cuatro bases en orden, JSON, sin credenciales                                                                                                                                  |
| `CrearBB.cp02`             | Siete conversiones válidas (binaria, octal, decimal, hex en mayúscula y minúscula, ceros a la izquierda, espacios) con los valores exactos en las cuatro bases                       |
| `CrearBB.cp03`             | Catorce cuerpos inválidos dan 400: base inexistente, ausente o de otro tipo; número vacío, solo espacios, ausente o entero; símbolo ajeno (el mensaje lo nombra); negativo y decimal |
| `CrearBB.cp04`             | JSON mal formado, lista, texto suelto y cuerpo vacío dan 400                                                                                                                         |
| `CrearBB.cp05`             | Un rechazo no crea nada ni suma al total; el `201` trae `Location` y esa dirección devuelve la misma conversión                                                                      |
| `LimitesBB.cp01`           | Se aceptan 0 en las cuatro bases, 999.999, 1.000.000 en las cuatro bases y 30 ceros más un 1                                                                                         |
| `LimitesBB.cp02`           | Se rechazan 1.000.001 en las cuatro bases, 20 y 21 unos en binario y 30 nueves; el error menciona el límite                                                                          |
| `LimitesBB.cp03`           | Ida y vuelta de seis valores por las cuatro bases, y comparación con `bin`, `oct` y `hex` de Python como segundo criterio independiente                                              |
| `PasosBB.cp01`             | Los cuatro pasos exactos de 10, residuos `1,0,1,0` y resultado `1010`                                                                                                                |
| `PasosBB.cp02`             | En cada paso, dividendo = divisor × cociente + residuo; 1.000.000 da 20 pasos y el mismo binario                                                                                     |
| `PasosBB.cp03`             | El cero no tiene divisiones; un id inexistente da 404                                                                                                                                |
| `CrudSesionBB.cp01`        | Cada usuario lista solo lo suyo y en orden                                                                                                                                           |
| `CrudSesionBB.cp02`        | Consultar, reemplazar o eliminar un id inexistente da 404                                                                                                                            |
| `CrudSesionBB.cp03`        | Un reemplazo válido recalcula y conserva el id; uno inválido deja todo igual                                                                                                         |
| `CrudSesionBB.cp04`        | Crear, consultar, eliminar (204 sin cuerpo) y volver a consultar (404)                                                                                                               |
| `CrudSesionBB.cp05`        | El total de sesión solo cuenta conversiones aceptadas; rechazos, reemplazos y borrados no lo cambian; cada usuario tiene el suyo                                                     |
| `CrudSesionBB.cp06`        | Tres conversiones seguidas son independientes y con ids distintos                                                                                                                    |
| `ContratoSeguridadBB.cp01` | Cada respuesta correcta trae exactamente los campos y tipos esperados, sin filtrar el dueño interno                                                                                  |
| `ContratoSeguridadBB.cp02` | Los errores 400, 401, 403, 404 y 405 traen `{"error": texto}`                                                                                                                        |
| `ContratoSeguridadBB.cp03` | Las siete rutas protegidas dan 401 con `WWW-Authenticate` sin ficha, con ficha falsa o sin `Bearer`; y un cuerpo inválido sin ficha da 401, no 400                                   |
| `ContratoSeguridadBB.cp04` | Ana sobre la conversión de Beto da 403 en GET, PUT, DELETE y pasos, sin filtrar ni modificar nada (OWASP API1)                                                                       |
| `ContratoSeguridadBB.cp05` | Enviar `id: 999` y `uid: 2` se ignora: el servidor asigna el id y el dueño es quien llama (OWASP API3)                                                                               |
| `HttpBB.cp01`              | Cinco rutas inexistentes dan 404; cinco métodos no permitidos dan 405 con la cabecera `Allow` completa                                                                               |
| `HttpBB.cp02`              | GET no cambia nada; PUT y DELETE repetidos dejan el mismo estado; POST repetido crea dos recursos                                                                                    |
| `HttpBB.cp03`              | Tres peticiones responden en menos de 1 segundo                                                                                                                                      |
| `HttpBB.cp04`              | La petición previa `OPTIONS` de CORS y las respuestas traen `Access-Control-Allow-Origin`                                                                                            |

### 8.4 Entrega 2, caja blanca por HTTP: 8 pruebas

Leímos `logic.py` y `main.py`, listamos cada decisión y para cada una diseñamos la petición que la recorre.

| Prueba         | Decisión del código                                                                             | Peticiones                                                                                                                  |
| -------------- | ----------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| `LogicWB.wb01` | Validar la base: no es texto **o** no está en la lista                                          | Un entero, `null`, una lista y un objeto (el cortocircuito evita un error 500 con la lista), `ternaria`, y `binaria` válida |
| `LogicWB.wb02` | Validar el número: no es texto, vacío, `-` **o** `.`, símbolo inválido en la vuelta 1 y en la 4 | Seis entradas inválidas y una válida con espacios y minúsculas                                                              |
| `LogicWB.wb03` | Valor: más de 20 dígitos significativos; valor mayor que el límite                              | 21 unos, 20 unos, 1.000.001, 1.000.000 y ceros a la izquierda                                                               |
| `LogicWB.wb04` | Decimal a otra base: atajo del cero; bucle con una y varias vueltas; letras A a F               | 0, 1, 10 y 2748                                                                                                             |
| `HttpWB.wb05`  | Autenticación: sin cabecera, sin `Bearer`, ficha falsa, fichas válidas                          | Cuatro formas de la cabecera                                                                                                |
| `HttpWB.wb06`  | Lectura del cuerpo: JSON inválido, no es objeto, dato inválido, válido                          | Cuatro cuerpos                                                                                                              |
| `HttpWB.wb07`  | Dueño del recurso: inexistente, ajeno, propio                                                   | Las cuatro rutas con id, tres veces cada una                                                                                |
| `HttpWB.wb08`  | Errores HTTP: 405 une los métodos de todas las rutas, y 404                                     | `DELETE /conversiones` y `/conversiones/abc`                                                                                |

Dos caminos del código no se alcanzan por HTTP y no tienen caso: el bucle de suma posicional con cero vueltas (el texto vacío se rechaza antes) y la rama de errores HTTP con códigos distintos de 404 y 405.

---

## 9. Datos de prueba

| Tipo           | Ejemplos                                                                                                                                                                                                |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Normales       | `1010` (2), `17` (8), `255` (10), `FF` y `aBc` (16), `2748`, `65535`                                                                                                                                    |
| Límite         | `0`, `1`, `999999`, `1000000`, `1000001`; el 1.000.000 y su siguiente en binario (`11110100001001000000`), octal (`3641100`) y hexadecimal (`F4240`); 20 y 21 unos en binario; 30 ceros seguidos de `1` |
| Negativos      | `2` en binario, `8` en octal, `G` en hexadecimal, `A` en decimal, `-5`, `1.5`, `1012`, `0xff`, `1_0`, `+5`                                                                                              |
| De error (API) | `""`, solo espacios, entero JSON en lugar de texto, JSON mal formado, lista, ficha inventada                                                                                                            |

Antes de cada prueba de la API se reinician los datos: `ficha-ana` es el usuario 1 y `ficha-beto` el 2, la conversión 1 pertenece a Ana (`1010` en binario), la 2 a Beto (`FF` en hexadecimal) y el total de sesión de cada uno parte en 1. Así las pruebas son independientes y se pueden ejecutar en cualquier orden.

Para la ida y vuelta usamos `bin`, `oct` y `hex` de Python como respuesta esperada independiente del código probado. No hay datos aleatorios, así que cada ejecución repite exactamente los mismos resultados.

---

## 10. Ejecución

### 10.1 Pruebas automáticas

Cada notebook se ejecuta de arriba hacia abajo y termina con una aserción: si llega al final sin error, todo pasó.

```
cd parte1_app/testing && jupyter nbconvert --to notebook --execute --inplace blackbox_tests.ipynb
cd parte1_app/testing && jupyter nbconvert --to notebook --execute --inplace whitebox_tests.ipynb
cd parte2_api/testing && jupyter nbconvert --to notebook --execute --inplace api_tests.ipynb
```

El notebook de la API levanta el servidor en un puerto libre, ejecuta las pruebas y lo apaga.

| Notebook                            | Pruebas | Pasan  |
| ----------------------------------- | ------- | ------ |
| Entrega 1, caja negra               | 37      | 37     |
| Entrega 1, caja blanca              | 20      | 20     |
| Entrega 2, caja negra y caja blanca | 34      | 34     |
| **Total**                           | **91**  | **91** |

**Cobertura de sentencias**

| Entrega | Archivo               | Líneas ejecutables | Ejecutadas  |
| ------- | --------------------- | ------------------ | ----------- |
| 1       | `func/conversions.py` | 36                 | 36 (100 %)  |
| 1       | `func/verify.py`      | 18                 | 18 (100 %)  |
| 2       | `app/logic.py`        | 64                 | 64 (100 %)  |
| 2       | `app/db.py`           | 15                 | 15 (100 %)  |
| 2       | `app/main.py`         | 103                | 103 (100 %) |

En la Entrega 1 se mide `func/` ejecutando los dos notebooks con `trace`; `index.py` y `prints.py` son flujo y pantalla. En la Entrega 2 `trace` está activo dentro del servidor mientras responde las peticiones HTTP de las pruebas.

**Pruebas de mutación.** Para saber si las pruebas sirven, introdujimos un defecto a la vez, ejecutamos los notebooks y comprobamos que fallaran. Después restauramos el código.

| Entrega | Defecto introducido                                                    | ¿Detectado? |
| ------- | ---------------------------------------------------------------------- | ----------- |
| 1       | La posición del dígito se desplaza una unidad en la fórmula posicional | Sí          |
| 1       | La letra F vale 14 en lugar de 15                                      | Sí          |
| 1       | El atajo del cero se aplica al 1 en lugar del 0                        | Sí          |
| 1       | Se deja de rechazar el signo menos                                     | Sí          |
| 1       | El alfabeto binario acepta el símbolo `2`                              | Sí          |
| 1       | Se acepta el número vacío                                              | Sí          |
| 2       | El límite se compara con `>=` en lugar de `>`                          | Sí          |
| 2       | Los ceros a la izquierda cuentan como dígitos                          | Sí          |
| 2       | El hexadecimal sale en minúscula                                       | Sí          |
| 2       | Se desactiva la comprobación de dueño (el 403)                         | Sí          |
| 2       | El total de sesión no cuenta las conversiones                          | Sí          |
| 2       | La cabecera `Allow` lista solo los métodos de una ruta                 | Sí          |
| 2       | La API acepta cualquier ficha                                          | Sí          |

Resultado: 13 de 13 detectados.

### 10.2 Ejecución manual guiada de la aplicación de consola

`index.py` hace entrada y salida interactiva y no está en los notebooks, así que lo ejecutamos alimentando el programa con entradas preparadas y comparamos lo que mostró con el enunciado.

| ID    | Entrada                                                | Resultado obtenido                                                                | Req.                | ¿Cumple? |
| ----- | ------------------------------------------------------ | --------------------------------------------------------------------------------- | ------------------- | -------- |
| PM-01 | Iniciar la aplicación                                  | Logo "Convert your numbers" y menú con Decimal, Binary, Octal, Hexadecimal y Exit | RF-01               | Sí       |
| PM-02 | Opciones `9` y `abc` en el menú                        | "Invalid option" y vuelve a pedir                                                 | RF-02               | Sí       |
| PM-03 | Base 2, `1010`, responder `y`                          | Las cuatro divisiones, `1 - 0 - 1 - 0` y `Result: 1010`                           | RF-03, RF-14        | Sí       |
| PM-04 | Terminar una conversión                                | Vuelve al menú                                                                    | RF-16               | Sí       |
| PM-05 | Decimal, `1000001`                                     | "number is bigger than 1.000.000 (decimal), try again..."                         | RF-08               | Sí       |
| PM-06 | Base 2, `102`                                          | "Invalid symbol '2' for base binary..."                                           | RF-05               | Sí       |
| PM-07 | Base 16, `1G`; base 10, `A`; base 2, vacío             | "Invalid symbol 'G'...", "Invalid symbol 'A'...", "The number can't be empty..."  | RF-04, RF-05        | Sí       |
| PM-08 | Responder `n`, `N`, y luego `x` y `maybe` antes de `n` | Con `n` y `N` no muestra pasos; con `x` y `maybe` repite la pregunta              | RF-13               | Sí       |
| PM-09 | Una conversión con `N` y otra con `y`, luego salir     | "Conversions made: 2" y las dos conversiones listadas                             | RF-17               | Sí       |
| PM-10 | Salir sin convertir nada                               | "Conversions made: 0"                                                             | RF-17               | Sí       |
| PM-11 | `0b101` (2), `1_0` (10), `+5` (10), `0xff` (16)        | Se rechazan nombrando el símbolo: `B`, `_`, `+`, `X`                              | RF-05               | Sí       |
| PM-12 | `-5` y `1.5` en decimal                                | "No negative or decimal numbers (eg., 1.234) are allowed..."                      | enunciado           | Sí       |
| PM-13 | `101` en base 2 (con espacios)                         | Acepta y muestra Decimal = 5                                                      | RF-05               | Sí       |
| PM-14 | `ff` y `00ff` en hex                                   | Decimal = 255 y Hexadecimal = FF                                                  | RF-06, RF-07, RF-12 | Sí       |
| PM-15 | `0` con `y`                                            | `Binary = 0` y `Result: 0` sin divisiones                                         | RF-15               | Sí       |
| PM-16 | `2748` en decimal; `1000000` en decimal                | Hexadecimal = ABC; `1000000` se acepta y muestra su binario                       | RF-08, RF-12        | Sí       |

### 10.3 La API y la interfaz web

La API se probó solo con el notebook (sección 10.1). La interfaz web (`frontend/index.html`) replica el flujo de la consola: menú de bases, número con los errores de la API, resultado en las cuatro bases, pregunta sobre el procedimiento, regreso al menú y, al salir, total de conversiones e historial, con un selector entre Ana y Beto. Para ella:

- Se revisó la sintaxis del JavaScript con Node.js.
- Se ejecutó con Node la misma secuencia de peticiones que hace la página (menú, convertir, error de validación, pasos, sesión, historial, eliminar) contra la API real, enviando `Origin: null` como lo hace una página abierta como archivo. Todas respondieron lo esperado y con las cabeceras CORS.
- Se abrió en Firefox sin pantalla y se miró la captura: carga el menú con las cuatro bases.

No se recorrió a mano todo el flujo con clics.

### 10.4 Incidencias de las pruebas

Durante la construcción de las pruebas de la API aparecieron dos problemas de las pruebas, no de la API:

- El cliente de pruebas suponía que toda respuesta era JSON y falló con la respuesta de texto plano de la petición previa de CORS. Ahora interpreta JSON solo cuando la cabecera `Content-Type` lo indica.
- El primer cálculo de cobertura contaba como sin ejecutar una "línea 0" interna del compilador. Se excluyó.

---

## 11. Matriz de trazabilidad

| Req.  | Entrega 1                                                                                        | Entrega 2                                        | Estado                        |
| ----- | ------------------------------------------------------------------------------------------------ | ------------------------------------------------ | ----------------------------- |
| RF-01 | PM-01                                                                                            | `CrearBB.cp01`                                   | Verificado                    |
| RF-02 | PM-02                                                                                            | `CrearBB.cp03`                                   | Verificado                    |
| RF-03 | PM-03                                                                                            | `CrearBB.cp03`                                   | Verificado                    |
| RF-04 | BB Validación CP-07, WB `verifyNumType` WB-05, PM-07                                             | `CrearBB.cp03`, `LogicWB.wb02`                   | Verificado                    |
| RF-05 | BB Validación CP-04 a CP-06 y CP-10 a CP-14, WB WB-02, WB-06 y WB-07, PM-06, PM-07, PM-11, PM-13 | `CrearBB.cp03`, `LogicWB.wb02`                   | Verificado                    |
| RF-06 | BB Validación CP-03 y CP-08, ValorDecimal CP-04, PM-14                                           | `CrearBB.cp02`                                   | Verificado                    |
| RF-07 | BB Validación CP-09, ValorDecimal CP-05, PM-14                                                   | `CrearBB.cp02`, `LimitesBB.cp01`, `LogicWB.wb03` | Verificado                    |
| RF-08 | BB Rango CP-01 a CP-04, PM-05, PM-16                                                             | `LimitesBB.cp01` y `cp02`, `LogicWB.wb03`        | Verificado (ver limitaciones) |
| RF-09 | BB ValorDecimal CP-01 a CP-05, WB `toDecimal`                                                    | `CrearBB.cp02`, `LimitesBB.cp03`                 | Verificado                    |
| RF-10 | BB DecimalAOtrasBases CP-01 a CP-03, WB `decimalTo`                                              | `LimitesBB.cp03`, `PasosBB.cp02`                 | Verificado                    |
| RF-11 | BB Consistencia CP-01 a CP-03                                                                    | `CrearBB.cp02`, `LimitesBB.cp03`                 | Verificado                    |
| RF-12 | BB DecimalAOtrasBases CP-04 y CP-05, PM-14, PM-16                                                | `CrearBB.cp02`, `LogicWB.wb04`                   | Verificado                    |
| RF-13 | PM-03, PM-08                                                                                     | `PasosBB.cp01`                                   | Verificado                    |
| RF-14 | BB DecimalAOtrasBases CP-06, WB `decimalTo` WB-03, PM-03                                         | `PasosBB.cp01` y `cp02`                          | Verificado                    |
| RF-15 | BB DecimalAOtrasBases CP-07, Rango CP-01, WB, PM-15                                              | `PasosBB.cp03`, `LimitesBB.cp01`                 | Verificado                    |
| RF-16 | PM-04                                                                                            | `CrudSesionBB.cp06`                              | Verificado                    |
| RF-17 | PM-09, PM-10                                                                                     | `CrudSesionBB.cp05`                              | Verificado                    |

Cobertura de requisitos: **17 de 17** en ambas entregas, todos verificados.

---

## 12. Gestión de defectos

Cuando una prueba falla, el problema se registra con un identificador, los pasos para reproducirlo y su severidad: **alta** si el programa entrega un valor incorrecto sin avisar o se cierra, **media** si incumple un requisito pero el resultado sigue siendo correcto, **baja** si solo falta información en pantalla. Luego se busca la causa raíz, se corrige, y se repite la regresión completa (los tres notebooks y la ejecución manual de la sección 10.2) antes de cerrarlo. No se cierra un defecto sin esa regresión.

**Estado al cierre de este plan:** no hay defectos abiertos. Los tres notebooks pasan completos y los 16 pasos de la ejecución manual cumplen.

---

## 13. Criterios de parada

Acordamos tres criterios antes de decidir si una versión está lista:

1. Al menos el 95 % de los casos automáticos pasan.
2. El 100 % de los requisitos críticos están verificados. Definimos como críticos los que determinan que un valor sea correcto o se rechace bien: RF-05, RF-08, RF-09, RF-10, RF-11 y RF-12.
3. No hay defectos de severidad alta abiertos.

| Criterio                            | Meta       | Resultado                                             | ¿Cumple?                               |
| ----------------------------------- | ---------- | ----------------------------------------------------- | -------------------------------------- |
| Casos que pasan                     | 95 % o más | Entrega 1: 57 de 57. Entrega 2: 34 de 34. Total 100 % | Sí                                     |
| Requisitos críticos verificados     | 100 %      | 6 de 6 en ambas entregas                              | Sí                                     |
| Defectos de severidad alta abiertos | 0          | 0                                                     | Sí                                     |
| **Decisión**                        |            |                                                       | **Se pueden liberar las dos entregas** |

---

## 14. Revisión y aprobación del plan

| Punto de revisión                                                  | ¿Cumple?                  |
| ------------------------------------------------------------------ | ------------------------- |
| Los objetivos de prueba están definidos y son medibles (sección 2) | Sí                        |
| El alcance indica qué entra y qué no (sección 3)                   | Sí                        |
| El enfoque está justificado (sección 4)                            | Sí                        |
| Los riesgos tienen RPN calculado (sección 5)                       | Sí                        |
| Los recursos y la estimación están completos (sección 6)           | Sí, con horas por ajustar |
| El cronograma tiene fechas y dependencias (sección 7)              | Sí                        |
| Cada requisito tiene al menos un caso (sección 11)                 | Sí, 17 de 17              |
| Hay datos normales, límite, negativos y de error (sección 9)       | Sí                        |
| Los criterios de parada están definidos y evaluados (sección 13)   | Sí                        |

| Campo               | Valor                        |
| ------------------- | ---------------------------- |
| Elaborado por       | [Nombres de los integrantes] |
| Revisado por        | [Nombre del revisor]         |
| Aprobado por        | [Nombre del docente]         |
| Fecha de aprobación | [Fecha]                      |
| Versión del plan    | 1.0                          |

El plan se mantiene vivo: si cambia el código, hay que actualizar las secciones 10, 11, 12 y 13 y volver a aprobarlas.

---

## 15. Conclusiones

**Lo que logramos.** 91 pruebas automáticas que pasan, cobertura completa de sentencias en la lógica de las dos entregas, 13 mutaciones detectadas, 16 verificaciones manuales de la consola, trazabilidad de 17 de 17 requisitos y una API con interfaz web probada solo mediante peticiones HTTP.

**Lo que aprendimos.**

1. **La cobertura mide ejecución, no corrección.** Una línea ejecutada no es una línea verificada. Por eso, además de medirla, diseñamos los casos por decisión y condición, y comprobamos con mutaciones que las pruebas fallan cuando algo se rompe.
2. **Lo que el código no automatiza hay que mirarlo.** El flujo de `index.py` (preguntas y/n, mensajes, conteo de sesión) no entra en los notebooks, y la ejecución manual guiada es lo que da confianza sobre él.
3. **Validar contra el alfabeto de la base es más seguro que delegar en una función genérica.** Comparar cada símbolo con los de la base permite además cumplir RF-05 y nombrar el símbolo que falla.
4. **Probar por HTTP cambia el diseño.** Aparecen cuestiones que con llamadas directas no existen: el orden entre 401 y 400, la cabecera `Allow` del 405 y la petición previa de CORS.
5. **Un segundo criterio independiente ayuda.** Comparar con `bin`, `oct` y `hex` de Python evita que la prueba dependa del mismo código que verifica.

**Limitaciones.**

- `index.py` y `prints.py` no tienen pruebas automáticas; se cubren con la ejecución manual guiada.
- La prueba de límites de RF-08 del notebook de caja negra de la Entrega 1 comprueba una copia de la regla y no el código de `index.py`; la complementan PM-05 y PM-16.
- La interfaz web no tiene pruebas automáticas ni se recorrió a mano con clics (sección 10.3).
- Las horas de la sección 6 son estimaciones y las notas del FMEA son una propuesta del equipo.
- La cobertura es de sentencias; no medimos cobertura de ramas.

---

## 16. Herramientas

| Para qué                | Qué usamos                                | En un proyecto de mayor tamaño       |
| ----------------------- | ----------------------------------------- | ------------------------------------ |
| Pruebas automáticas     | `unittest` dentro de notebooks de Jupyter | `pytest`, integración continua       |
| Cobertura               | `trace` y `dis` de la biblioteca estándar | `coverage.py` con cobertura de ramas |
| Cliente de pruebas HTTP | `urllib` de la biblioteca estándar        | `requests`, `httpx`, Postman         |
| Servidor de la API      | FastAPI con uvicorn                       | El mismo, con una base de datos real |
| Validación de contratos | Comprobación propia de campos y tipos     | OpenAPI con un validador de esquemas |
| Pruebas de mutación     | Cambios manuales y repetición             | `mutmut`, `cosmic-ray`               |
| Gestión de defectos     | Sección 12 de este documento              | Jira, TestRail                       |
| Control de versiones    | Git                                       | Git y GitHub                         |

---

## Anexo A. Estructura del repositorio

```
modul/
├── parte1_app/                  Entrega 1
│   ├── src/                     aplicación de consola
│   ├── testing/                 notebooks de caja negra y caja blanca
│   └── README.md
├── parte2_api/                  Entrega 2
│   ├── app/                     API (main, logic, db)
│   ├── frontend/index.html      interfaz web de una página
│   ├── testing/api_tests.ipynb  pruebas de la API
│   ├── requirements.txt
│   └── README.md
├── PLAN_DE_PRUEBAS.md           este documento
└── README.md
```
