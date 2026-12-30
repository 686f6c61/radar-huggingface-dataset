# xyrod6/Sleight-2B-MLX-6bit

## Resumen

Sleight-2B-MLX-6bit es la distribucion cuantizada a 6 bits del modelo Sleight-2B, desarrollado por el usuario xyrod6, orientada a la ejecucion de agentes de interfaz grafica (computer use / GUI agents) sobre Macs con Apple silicon. El modelo recibe una captura de pantalla y el arbol de accesibilidad de la aplicacion activa, y devuelve la siguiente accion a ejecutar: que control pulsar, donde escribir o que atajo de teclado usar.

El paquete ocupa 2,2 GB y funciona con la libreria mlx-vlm de Apple. Segun el autor, el modelo procesa unos 32 ms por paso en un Apple M5 Max y acierta 652 de 700 pasos en el conjunto de pruebas propio. Es la variante que el autor recomienda para equipos Apple, y se apoya en el modelo base Sleight-2B (relacion quantified) para lo demas.

Su relevancia estriba en ofrecer un agente visual de bajo coste que se ejecuta localmente en portatiles y equipos de escritorio con chip Apple, sin depender de APIs externas, con licencia Apache 2.0 y soporte para entradas de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el tag qwen3_5 sugiere una familia transformer multimodal; la model card no detalla la arquitectura) |
| Parametros totales | No disponible (el nombre indica 2B; el recuento de parametros del repo no equivale al tamano de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni del proceso de cuantizacion. Los tags del repositorio apuntan a la familia qwen3_5 y al pipeline image-text-to-text, por lo que se trata de un modelo multimodal que consume imagenes (capturas de pantalla) y texto (arbol de accesibilidad y la instruccion del usuario). La variante MLX-6bit es una cuantizacion post-entrenamiento a 6 bits realizada con las herramientas de MLX de Apple sobre los pesos del modelo base Sleight-2B.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo fases de RLHF/DPO ni innovaciones tecnicas adicionales. El unico dato empirico disponible es el del README: 652 de 700 pasos correctos en el test propio del autor y unos 32 ms por paso en un Apple M5 Max.

## Capacidades

- Generacion de acciones sobre interfaces graficas: seleccion de controles, escritura de texto y pulsacion de atajos de teclado.
- Comprension de capturas de pantalla combinada con el arbol de accesibilidad de la aplicacion, no solo vision pura.
- Pensado para agentes multi-paso en macOS y Windows, segun los tags del repositorio.
- Entrada multimodal imagen-texto (image-text-to-text) con salida estructurada de acciones, como muestra el ejemplo con `hand.next(...)` que devuelve `step.kind` y `step.control`.
- Soporte de conversacion multi-turno segun el tag conversational.
- Funcionamiento local en Apple silicon mediante mlx-vlm, sin llamadas a API.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de notas y tareas en macOS: el modelo recibe la captura y el arbol de controles de la aplicacion Notas y decide que fila abrir o que boton pulsar, como en el ejemplo del README (`hand.next("open my groceries note", controls, app="Notes")`).
- Rellenado de formularios en escritorio: con la lista de controles de accesibilidad y la instruccion del usuario, el modelo selecciona campos y escribe valores en aplicaciones nativas, siempre que el arbol de accesibilidad este disponible.
- Asistentes de accesibilidad: el autor etiqueta el modelo con accessibility; puede usarse para guiar a usuarios con dificultades motoras indicando que control pulsar o ejecutando la accion en su nombre.
- Agentes de automatizacion de escritorio en Windows y macOS: al ser agente multiactitud y local, permite encadenar pasos repetitivos (abrir aplicaciones, navegar menus, lanzar atajos) en equipos de usuario final sin enviar capturas a la nube.
- Pruebas automatizadas de interfaz grafica: el modelo como oraculo que identifica el siguiente paso esperado a partir de la pantalla y el arbol de accesibilidad, util en pipelines de QA en Macs de integracion.
- Prototipado de agentes en equipos Apple: 2,2 GB de peso y 32 ms por paso en un M5 Max permiten iterar en local en portatiles y estaciones Mac con mlx-vlm, sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es el proporcionado por el autor en el README: 652 de 700 pasos correctos en su test propio y unos 32 ms por paso en un Apple M5 Max.

## Requisitos de hardware

- El repositorio pesa 2,2 GB en formato MLX de 6 bits, por lo que la inferencia requiere memoria unificada suficiente para cargar esos pesos mas las activaciones; el consumo exacto de VRAM no esta publicado.
- Disenado para Apple silicon (se recomienda un Apple M5 Max segun el autor); no hay datos de rendimiento en otras GPU.
- No se indica compatibilidad con GPU de consumo tipo RTX 4090, A100 o H100; los pesos estan en formato MLX, orientado a Apple silicon.
- Despliegue: mlx-vlm (el README usa `pip install mlx-vlm` y `hf download`), con el script `hand.py` incluido en el repositorio. vLLM, llama.cpp, Ollama o TGI no estan mencionados.
- Latencia: unos 32 ms por paso en Apple M5 Max. Throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Los unicos elementos de referencia son el propio modelo base xyrod6/Sleight-2B y el tag de familia qwen3_5; no hay cifras publicadas de alternativas para comparar parametros, contexto, rendimiento ni licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|
| Sleight-2B-MLX-6bit | no disponible (nombre sugiere 2B) | no disponible | 652/700 pasos en test propio; 32 ms/paso en M5 Max | Apache 2.0 | Cuantizacion 6 bits MLX |
| Sleight-2B (base) | no disponible | no disponible | benchmarks en la pagina principal, no incluidos aqui | Apache 2.0 | Modelo original del cual cuantizado |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles como idioma; no se garantiza calidad en castellano ni en otras lenguas.
- No se han publicado datos de contexto maximo, sesgos ni tasas de alucinacion; en un agente GUI, un paso incorrecto puede provocar acciones no deseadas sobre el sistema del usuario.
- Depende de que la aplicacion objetivo exponga un arbol de accesibilidad util; en aplicaciones con interfaces no accesibles el rendimiento puede degradarse.
- El 652/700 es un resultado de pruebas propio del autor, no de un benchmark independiente ni reproducido por terceros.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo base y sus condiciones deben verificarse en la pagina de Sleight-2B.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-29, por lo que no hay validacion de la comunidad; conviene tratar los datos de rendimiento con cautela.
- Orientado a Apple silicon con MLX: no es directamente desplegable en entornos Linux/GPU sin reutilizar el modelo base.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/xyrod6/Sleight-2B-MLX-6bit
- Modelo base: https://huggingface.co/xyrod6/Sleight-2B
