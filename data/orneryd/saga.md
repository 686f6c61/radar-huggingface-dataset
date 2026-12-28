# OrneryD/SAGA

## Resumen

SAGA es un modelo experimental de 2.700 millones de parámetros publicado por OrneryD, derivado mediante ajuste fino del modelo base ridger/MMfreeLM-2.7B. Su particularidad es el uso de pesos ternarios y una arquitectura recurrente orientada a la integración con NornicDB a través del plugin de Go llamado Heimdall. El modelo está pensado para funcionar como un asistente que selecciona acciones y gestiona llamadas a herramientas (tool calling) dentro de una base de datos de grafos, no como un generador de texto generalista.

El problema que aborda es la selección fiable de acciones tras una llamada a herramienta: la versión anterior del modelo de 2.7B a menudo repetía conteos previos, mientras que la nueva incorpora un clasificador ternario de 25.600 pesos que agrupa los estados normalizados de los tokens del último mensaje del usuario. La inferencia se ejecuta de forma nativa en Go, con Vulkan opcional, y el entrenamiento se realizó en Python con MLX sobre Apple Silicon.

Es relevante ahora porque representa un enfoque poco común: un modelo de pesos ternarios, recurrente y de despliegue embebido en una base de datos, con licencia Apache 2.0. No obstante, se trata de una versión experimental con 0 descargas y 1 like en el momento de la consulta, y sus propios autores advierten de que las respuestas no asistidas y la generación de Cypher siguen siendo débiles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con cuantización ternaria (según etiquetas de la model card: ternary, recurrent) |
| Parámetros totales | 2.700 millones (2.7B), según el nombre del modelo y el modelo base |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 posiciones (según la configuración del checkpoint del modelo base) |
| Tipos de cuantización | Ternaria (pesos ternarios); no se detallan otros formatos |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos y sidecars propios del runtime Go Heimdall; no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer recurrente con pesos ternarios, heredada del modelo base ridger/MMfreeLM-2.7B. El modelo se compone de un backbone congelado al que se añaden dos sidecars entrenados (pilot sidecars) para un esquema de dos bucles (two-loop), y un clasificador ternario de 25.600 pesos que se encarga de la selección de acciones. Este clasificador agrupa los estados normalizados de los tokens del último mensaje del usuario, mientras que Heimdall conserva el historial verificado de argumentos, valores previos y comparaciones. Los turnos con resultados de herramienta siguen usando la política completa de diálogo.

El entrenamiento se realizó en Python con MLX sobre Apple Silicon. Los sidecars se entrenaron durante 90 actualizaciones sobre el backbone congelado. En 16 ventanas de WikiText reservadas (held-out), la pérdida fue de 3,454 para el modelo base, 2,914 con un bucle y 2,909 con dos bucles; el propio autor advierte de que esta prueba pequeña no establece una mejora de razonamiento por el uso de bucles adicionales. No se informa del número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Selección de acciones y gestión de llamadas a herramientas (tool calling) dentro de NornicDB mediante el plugin Heimdall en Go.
- Cambio de tarea tras una llamada a herramienta: el nuevo clasificador mejora la selección de acción cuando se alterna entre etiquetas o servicios después de conteos previos.
- Mantenimiento de historial verificado de argumentos, valores previos y comparaciones por parte de Heimdall.
- Generación de texto libre mediante el decodificador, aunque el autor la describe como débil sin asistencia.
- Generación de consultas Cypher, también descrita como débil.
- Política de diálogo completa para turnos con resultados de herramienta.
- Idiomas: únicamente inglés.
- Runtime nativo en Go 1.27.4 con Vulkan opcional (Mesa RADV) y soporte de CPU, Apple Metal o Vulkan según el quickstart.
- No se documentan capacidades de visión, audio, razonamiento multi-paso avanzado ni modo de pensamiento (thinking mode).

## Casos de uso

- Asistente integrado en NornicDB: el modelo se ejecuta directamente dentro de la base de datos mediante el plugin Heimdall y lee registros en vivo a través del endpoint autenticado, por lo que encaja en aplicaciones que necesitan consultar y actualizar grafos sin salir del proceso de base de datos.
- Selección de acciones tras conteos: en flujos donde el usuario pide recuentos repetidos o comparaciones, el clasificador de 25.600 pesos evita repetir el conteo anterior (48/53 aciertos frente a 16/53 en la versión previa), lo que lo hace adecuado para pipelines de consulta encadenada.
- Enrutado de herramientas en escenarios con historial de dos conteos: resultados de 23/24 al cambiar de etiqueta o servicio tras conteos, útil en asistentes que alternan entre distintas APIs o servicios internos.
- Despliegue embebido con recursos limitados: el runtime nativo ocupa 450,4 MiB de RSS tras la cuarta petición en Vulkan y 167,8 MiB de heap tras carga y GC, adecuado para entornos donde no cabe un stack de inferencia completo tipo vLLM o TGI.
- Entornos sin GPU dedicada: el modo CPU ofrece 2,03 tokens/s en decodificación en caliente sobre un Ryzen 5 3600, suficiente para tareas de selección de acción de baja frecuencia.
- Escenarios de privacidad y datos locales: al ejecutarse en local con pesos ternarios y sin dependencia de servicios externos, encaja en aplicaciones que deben mantener los datos dentro del entorno del cliente.
- Pruebas de concepto de arquitecturas recurrentes ternarias: útil para investigadores que estudien pesos ternarios, bucles recurrentes o clasificadores ligeros de acción sobre backbones congelados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos publicados son de selección de acciones y de rendimiento del runtime:

| Selección de acción | 2.7B previo | 2.7B actual |
|---|---:|---:|
| Todas las decisiones | 41/91 | 82/91 |
| Standalone | 25/38 | 34/38 |
| Tras dos conteos | 16/53 | 48/53 |
| Cambio de etiqueta o servicio tras conteos | 2/24 | 23/24 |
| Repetición, valor previo o diferencia | 11/15 | 14/15 |
| Explicación o rechazo, ambos contextos | 7/28 | 22/28 |

Evaluación emparejada en MLX sobre 53 preguntas distintas reservadas, 38 de ellas también ejecutadas sin el historial compartido de dos conteos. Los subconjuntos se solapan y el nuevo clasificador no ve turnos anteriores, por lo que las preguntas repetidas no son independientes. El modelo solo sugirió llamadas en 6/28 casos negativos, que un filtro de texto conservador en Go veta (puede rechazar también peticiones legítimas).

| Medición en Go nativo | Vulkan | CPU |
|---|---:|---:|
| Apertura + verificación + asignación | 1,31 s | 1,17 s |
| Primera petición tras apertura | 7,80 s | 32,45 s |
| Primera decisión en caliente | 4,23 s | 17,59 s |
| Decodificación en caliente (tokens/s) | 8,53 | 2,03 |
| Rango de decodificación (tokens/s) | 8,37–8,69 | 2,01–2,03 |
| Respuesta completa en caliente | 7,76 s | 32,51 s |
| Salida extremo a extremo (tokens/s) | 3,87 | 0,92 |
| Heap tras carga + GC (MiB) | 167,8 | 870,3 |
| RSS tras cuarta petición (MiB) | 450,4 | 1.774,2 |
| RSS máximo observado en cuatro peticiones (MiB) | 1.126,9 | 1.774,2 |
| Cambio de VRAM tras carga (MiB) | 1,0 | 0,0 |
| Cambio de GTT tras carga (MiB) | 703,5 | 0,0 |

Medido el 24 de diciembre de 2026 con Go 1.27.4, Linux amd64 (Ubuntu 24.04.5), Ryzen 5 3600, 15,56 GiB de RAM disponible y Radeon VII Vega 20 con 15,98 GiB de VRAM, una secuencia a la vez y generación greedy. Son observaciones en una única estación de trabajo, no especificaciones mínimas. En la prueba de ejemplo embebido en NornicDB: 75,6 segundos totales y pico de RSS de 1.489,6 MiB.

## Requisitos de hardware

- VRAM estimada: no se publica una cifra mínima. En la medición con Radeon VII (15,98 GiB de VRAM) la carga del modelo ocupó 703,5 MiB de GTT (memoria de sistema accesible por GPU) y solo 1,0 MiB de VRAM, por lo que la mayor parte de los pesos residía en GTT; el autor advierte explícitamente de no inferir que el modelo cabe en 1 MiB de memoria a partir del delta de VRAM.
- GPU recomendadas: no se especifican. La medición se hizo en una Radeon VII Vega 20 con Mesa RADV; el quickstart menciona CPU, Apple Metal o Vulkan.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo concretas (RTX 4090, etc.); no disponible.
- Opciones de despliegue: runtime nativo en Go Heimdall (integración en NornicDB), con Vulkan opcional o Apple Metal. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 8,53 tokens/s de decodificación en caliente en Vulkan y 2,03 tokens/s en CPU; primera decisión en caliente de 4,23 s (Vulkan) y 17,59 s (CPU); respuesta completa en caliente de 7,76 s (Vulkan) y 32,51 s (CPU); extremo a extremo de 3,87 y 0,92 tokens/s respectivamente.
- Memoria del proceso: RSS de 450,4 MiB tras la cuarta petición en Vulkan y 1.774,2 MiB en CPU; pico observado de 1.126,9 MiB en Vulkan durante la prueba de prompt largo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| SAGA (OrneryD) | 2,7B | 2.048 | Apache 2.0 | Hugging Face (0 descargas, 1 like) | Experimental, pesos ternarios, recurrente, runtime Go |
| ridger/MMfreeLM-2.7B | 2,7B | 2.048 | No disponible en la información | Hugging Face (modelo base) | Backbone congelado sobre el que se ajusta SAGA |
| Router v0.2 (SAGA) | No disponible | No disponible | MIT (según model card) | Archivado en el repositorio | Experimento previo con interfaz y ficheros distintos |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer comparaciones de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como experimental y con 0 descargas y 1 like, lo que indica ausencia de validación por la comunidad.
- Las respuestas no asistidas y la generación de Cypher siguen siendo débiles según el autor.
- El clasificador nuevo no ve turnos anteriores, por lo que las preguntas repetidas no son independientes en la evaluación y una petición que dependa de contexto no declarado puede clasificarse mal.
- El modelo por sí solo sugirió llamadas en 6/28 casos negativos; el filtro de texto en Go que las veta puede rechazar también peticiones legítimas.
- Los resultados de selección de acción miden únicamente etiquetas de acción, no la calidad de las respuestas ni la corrección de las consultas generadas.
- La prueba de pérdida en 16 ventanas de WikiText es demasiado pequeña para establecer una mejora de razonamiento por los bucles adicionales.
- Contexto limitado a 2.048 posiciones: hay que reservar espacio para la plantilla, turnos previos, resultados de herramientas y salida solicitada.
- Solo inglés; no se documenta soporte multilingüe.
- Licencia Apache 2.0 para el modelo actual, pero el router v0.2 archivado conserva su licencia MIT original, lo que conviene tener en cuenta al reutilizar scripts o snapshots antiguos.
- Las mediciones de rendimiento son de una única máquina (Ryzen 5 3600 y Radeon VII) y no constituyen especificaciones mínimas; la distribución de memoria en GTT depende del driver.
- El modelo no se distribuye en formatos estándar como safetensors o GGUF, lo que limita su uso con stacks de inferencia convencionales.
- Siempre hay que confirmar la intención y los permisos de acceso antes de ejecutar acciones propuestas por el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/OrneryD/SAGA
- Modelo base: https://huggingface.co/ridger/MMfreeLM-2.7B
- Configuración del checkpoint del modelo base: https://huggingface.co/ridger/MMfreeLM-2.7B/blob/77deff0c1c9ac79aa51eb3ab7dd34fc375bf9324/config.json
- Router v0.2 archivado: archive/v0.2/README.md (dentro del repositorio)
- Quickstart: QUICKSTART.md (dentro del repositorio)
- Resultados por pregunta: access/user-eval.json (dentro del repositorio)
- Diagrama de runtime: architecture.svg (dentro del repositorio)
- Gráfica de rendimiento y recuperación sintética: performance.svg (dentro del repositorio)
- Sidecars piloto: directorio pilot/ (dentro del repositorio)
