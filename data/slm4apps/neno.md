# slm4apps/Neno

## Resumen

Neno 0.1.0 es un modelo de lenguaje decoder-only de 504.704 parámetros desarrollado por slm4apps, diseñado como la mitad compiladora del lenguaje de programación Neno, un lenguaje orientado a servidores backend cuya sintaxis se lee como inglés. El modelo recibe líneas de código fuente Neno y emite, para cada línea, una unidad de código máquina compuesta por fragmentos de llamada de 12 bytes en un formato binario fijo, que el shell `neno` valida y enlaza con un runtime en C para producir un ejecutable nativo.

Lo relevante de este modelo no es su tamaño, sino su enfoque: se ha entrenado desde cero con datos generados íntegramente por un programa a partir de una semilla fija, sin texto ni código de terceros, y su arquitectura es deliberadamente minúscula (64 dimensiones, 10 capas, 4 cabezas de atención, vocabulario de 265 tokens, contexto de 2.048 tokens). El modelo nunca escribe los caracteres de las cadenas, solo el nombre que les asigna el shell, lo que elimina errores de copia de literales.

Se publica bajo licencia Apache-2.0 en formato propietario `.nmw` (un archivo de 2.018.843 bytes con cabecera corta, no un pickle) y se distribuye junto al repositorio `slm4apps/neno` en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 504.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.nmw` (formato propio de números con cabecera corta; no es GGUF ni safetensors) |
| Dimensiones del modelo | 64 dimensiones, 10 capas, 4 cabezas de atención |
| Vocabulario | 265 tokens |
| Tamano del archivo | 2.018.843 bytes |
| SHA-256 | `a03bac05624033b03c0d940ca37684090dbdc7531312dcc93ed1af9848a21c17` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 10 capas, 64 dimensiones de modelo y 4 cabezas de atención, con un vocabulario de 265 tokens y una ventana de contexto de 2.048 tokens. Su salida no es texto libre: emite tokens que representan los bytes de fragmentos de llamada de 12 bytes en un formato binario fijo, que el shell `neno` valida (parseo, validador de formato y uso de las cadenas presentes en la línea fuente), coloca y enlaza con el runtime C para generar un ejecutable nativo mediante el compilador de C del usuario.

El entrenamiento se realizó desde cero (sin modelo base) durante 5 épocas y 29.125 pasos con semilla 1, alcanzando una pérdida de validación final de 0,0007. Los datos se generaron íntegramente con un programa a partir de una semilla fija: bloques de rutas (líneas `serve`, rutas con cabeceras, respuestas, códigos de estado, condiciones, parámetros de ruta y query, campos de cuerpo), sentencias de tablas y base de datos, respuestas JSON, reglas previas a cada petición y un manejador de errores, con palabras inventadas y palabras reales en inglés. Cada bloque fue compilado por un compilador de referencia (no distribuido), validado por el validador de formato y, en el caso de bloques de rutas, ejecutado en sandbox contra un arnés de peticiones; solo se conservaron los bloques cuyo programa respondía según la fuente. El conjunto final son 387.297 pares línea a línea extraídos de 90.000 bloques generados, con 1.000 bloques reservados para validación. El shell añade fragmentos de unión (`push`, `and`, `or`, `then`) al dividir cadenas de condiciones largas o tablas anchas; fuera de esos fragmentos de unión, el shell no escribe código de sentencias.

## Capacidades

- Generacion de codigo maquina en formato binario propio: traduce cada linea de fuente Neno a una unidad de fragmentos de llamada de 12 bytes.
- Compilacion de rutas HTTP: lineas `serve`, rutas con cabeceras, respuestas, codigos de estado, condiciones y parametros de ruta y query.
- Sentencias de tablas y base de datos, con columna `id` automatica en cada tabla.
- Respuestas JSON y manejador de errores.
- Reglas que se ejecutan antes de cada peticion.
- Cadenas de condiciones de 3 a 5 condiciones (con mayor peso en el dataset que versiones anteriores).
- Gestion de cadenas por nombre: el modelo emite el nombre asignado por el shell, nunca los caracteres del literal.
- Deteccion de baja confianza: si algun token de salida tiene baja confianza, el build se detiene y pide una formulacion mas clara o corta (`--yes` mantiene la linea tal cual).
- Validacion por unidad: si una unidad falla el parseo, el validador de formato o el uso de cadenas, el build se detiene indicando linea y motivo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Multilingue: solo ingles en el diseno del lenguaje y en los datos.

## Casos de uso

- Compilacion de servidores backend en Neno: el modelo es el compilador del lenguaje; el flujo `neno build app.neno` produce un ejecutable nativo enlazando el runtime C con el compilador del usuario. Es el caso de uso principal y el unico para el que esta disenado.
- Prototipado rapido de APIs HTTP: escribir rutas, cabeceras, codigos de estado y respuestas JSON en sintaxis tipo ingles y obtener un binario que sirve esas rutas con el runtime C (HTTP, JSON, SQLite, contrasenas, tokens, limites, cabeceras fijas).
- Servicios con almacenamiento SQLite: las sentencias de tablas y base de datos del modelo permiten generar programas que persisten datos en SQLite con columna `id` automatica, sin escribir SQL a mano.
- Validacion previa a despliegue: el shell rechaza unidades que no parsean o no pasan el validador de formato, y el modelo pide reformular lineas de baja confianza, lo que reduce el riesgo de binarios silenciosamente incorrectos en pipelines de build.
- Educacion y experimentacion en compiladores: el modelo es un ejemplo reproducible de compilador neuronal entrenado desde cero con datos sinteticos y verificacion por ejecucion en sandbox, util para investigar traduccion linea a linea a codigo maquina.
- Entornos con requisitos de trazabilidad de datos: al no contener texto ni codigo de terceros en el entrenamiento, encaja en escenarios donde la procedencia del dataset debe ser auditable.
- Ejecucion en sandbox en macOS: `neno run app.neno` compila y ejecuta en sandbox, util para pruebas locales de rutas y manejadores de error.

## Benchmarks y rendimiento

Resultados del gate final sobre el arbol de release (16 de diciembre de 2026, semilla 77, 800 bloques por conjunto, construidos con el shell tal como se distribuye). Cada bloque recibe exactamente un resultado: `exact` (todas las unidades iguales a las del compilador de referencia), `same` (unidades distintas pero programa correcto), `caught` (el shell rechaza el build) y `silent` (el build pasa y el programa se comporta mal).

| Conjunto | Bloques | Exact | Caught | Same | Silent |
|---|---|---|---|---|---|
| held-names | 800 | 800 | 0 | 0 | 0 |
| held-english | 800 | 800 | 0 | 0 | 0 |
| held-combos | 800 | 800 | 0 | 0 | 0 |
| held-longer | 800 | 800 | 0 | 0 | 0 |
| held-more-strings | 800 | 800 | 0 | 0 | 0 |
| held-long-strings | 800 | datos no disponibles en la informacion proporcionada | no disponible | no disponible | no disponible |
| held-numbers | no disponible | no disponible | no disponible | no disponible | no disponible |

Los conjuntos retienen, respectivamente: palabras nunca vistas en entrenamiento (names), palabras reales en ingles y puntuacion dentro de cadenas (english), combinaciones de sentencias nunca vistas (combos), rutas mas largas con 4 a 7 sentencias (longer), 5 a 9 cabeceras por ruta (more-strings), cadenas de 60 a 160 caracteres (long-strings) y estados y numeros no vistos en entrenamiento (numbers). Los siete conjuntos no comparten ningun bloque con los datos de entrenamiento (comprobacion de solapamiento: cero). La model card no publica resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 2.018.843 bytes (aproximadamente 2 MB), por lo que el modelo cabe en cualquier GPU consumer y en CPU; no se publican cifras de VRAM en la informacion disponible.
- GPU recomendadas: no disponible; el modelo es lo bastante pequeno para ejecutarse en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual, aunque el cuello de botella es el shell y el compilador de C, no la inferencia.
- Opciones de despliegue: exclusivamente mediante el shell `neno` (`./install.sh --model PATH/TO/neno.nmw`, `neno build app.neno`, `neno run app.neno`). No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI; el formato `.nmw` es propio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay modelos comparables directos en la informacion disponible: Neno es un compilador neuronal de dominio especifico con formato de pesos propio, no un modelo de proposito general. Como referencia de categoria (modelos muy pequenos entrenados desde cero), se puede comparar con:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neno 0.1.0 | 504.704 | 2.048 tokens | Compilacion linea a linea a codigo maquina de un formato binario propio | Apache-2.0 | Hugging Face (`slm4apps/Neno`) y GitHub (`slm4apps/neno`) |
| Modelos tipo TinyStories / tiny transformers | orden de 1-10 M | no disponible | Generacion de texto en ingles | variables | Hugging Face |
| Modelos tipo phi-tiny / SmolLM-135M | 135 M | 2.048 tokens o mas | Lenguaje general, codigo, razonamiento | Apache-2.0 o similar | Hugging Face |

La comparacion con modelos de lenguaje general no es significativa: Neno no genera texto libre ni codigo en lenguajes convencionales, sino fragmentos binarios para su propio runtime.

## Limitaciones y advertencias

- Dominio cerrado: solo compila el lenguaje Neno 0.1.0; no es un modelo de proposito general ni genera texto, codigo C, Python o similar.
- Solo ingles: el lenguaje y los datos estan en ingles; no hay soporte multilingue.
- Contexto corto: 2.048 tokens; las lineas largas se dividen en piezas en el shell y se unen con fragmentos `push`, `and`, `or`, `then`, lo que puede introducir dependencias de la logica de division.
- Formato propietario `.nmw`: no es compatible con safetensors, GGUF ni con ecosistemas de inferencia estandar; requiere el shell `neno`.
- Riesgo de fallo silencioso: aunque el gate reporta 0 `silent` en los conjuntos medidos, la model card define explicitamente `silent` como el numero que importa, lo que indica que es el modo de fallo critico a vigilar en produccion.
- Dependencia de la confianza: con baja confianza en cualquier token de salida, el build se detiene; en flujos automatizados puede requerir `--yes` o reformulacion de la linea.
- Funcionalidad limitada del lenguaje: sin bucles, funciones de usuario ni logica fuera de lo que cubren los bloques de rutas, tablas, condiciones, JSON y manejador de errores; las cabeceras de respuesta son fijas (`Content-Length`, `Connection: close`, `Content-Type` salvo en 204 y 304; `X-Content-Type-Options: nosniff` y `Cache-Control` en archivos servidos).
- Datos sinteticos: el entrenamiento procede de un generador con semilla fija; la cobertura fuera de las plantillas del generador no esta garantizada.
- Licencia Apache-2.0: permite uso comercial, pero el runtime C y el shell Rust se distribuyen en el repositorio `slm4apps/neno`, cuyos terminos deben revisarse por separado.
- Version 0.1.0: numeracion temprana; la API del shell y el formato pueden cambiar entre versiones.
- El modelo escribe una fraccion minima del binario final (1.184 bytes de 209.976, un 0,56 %, en el ejemplo todo; 144 bytes de 109.640, un 0,13 %, en el ejemplo hello), por lo que el comportamiento del programa depende en gran medida del runtime y del shell, no del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/slm4apps/Neno
- Repositorio GitHub: https://github.com/slm4apps/neno
- Descarga del modelo (tag `v0.1.0`): https://huggingface.co/slm4apps/Neno (archivo `neno.nmw`, SHA-256 `a03bac05624033b03c0d940ca37684090dbdc7531312dcc93ed1af9848a21c17`)
