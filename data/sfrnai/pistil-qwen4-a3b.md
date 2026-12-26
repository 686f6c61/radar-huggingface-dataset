# SFRNai/Pistil-Qwen4-A3B

## Resumen

Pistil-Qwen4-A3B no es un modelo con pesos propios, sino un fork de llama.cpp (release b12973) con núcleos de decodificación optimizados para la GPU del Jetson AGX Orin (arquitectura CUDA `sm_87`), orientado a ejecutar Qwen4-35B-A3B a mayor velocidad en ese hardware. El repositorio de Hugging Face actúa como página de documentación y alojamiento de dos herramientas auxiliares y del fichero de shortlist, y remite al código en GitHub y a cualquier GGUF de Qwen4-35B-A3B para los pesos.

El problema que resuelve es el cuello de botella de ancho de banda de memoria en inferencia de un modelo MoE de 35B parámetros totales (A3B: 3B activos por token) sobre un equipo de 64 GB compartidos entre CPU y GPU. Según las mediciones del autor, en un Jetson AGX Orin de 64 GB con un GGUF mixto de 33 GB, la pila pasa de 32,4 tok/s con llama.cpp estándar sin drafts a 51,8 tok/s con Pistil, dos drafts MTP y una shortlist de 65.536 tokens; con el GGUF público `Qwen4-35B-A3B-UD-Q4_K_M` de Unsloth (35,2 GB, en dos partes), el mejor ajuste de llama.cpp estándar (44,1 tok/s) pasa a 50,3 tok/s.

Es relevante ahora porque demuestra que la decodificación especulativa combinada con kernels `matvec` reescritos y una shortlist del vocabulario de salida puede dar mejoras de entre el 10 % y el 16 % sobre llama.cpp estándar en el mismo hardware, sin modificar pesos ni respuestas, y porque documenta un caveat operativo importante para MoE en memoria compartida: mantener las tablas de tokens y n-gramas en RAM (`mlock`) evita caídas de rendimiento de 31 a 12–20 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: fork de llama.cpp (release b12973) con kernels CUDA `sm_87` para decodificacion MoE y decodificacion especulativa MTP; el modelo subyacente es Qwen4-35B-A3B (MoE) |
| Parametros totales | No disponible en el repositorio (el nombre indica 35B en el modelo base) |
| Parametros activos | No disponible en el repositorio (el sufijo A3B del nombre indica aproximadamente 3B) |
| Longitud de contexto | La configuracion de ejemplo usa `-c 32768` |
| Tipos de cuantizacion | Se recomienda cualquier GGUF de Qwen4-35B-A3B; se miden un mixto de 33 GB y `Qwen4-35B-A3B-UD-Q4_K_M` (35,2 GB, dos partes) |
| Idiomas soportados | No disponible |
| Licencia | MIT (los pesos siguen la licencia de su propio GGUF / modelo base) |
| Formato de pesos | GGUF; no hay pesos en este repositorio (tamano del repo: 0,0 GB) |

## Arquitectura y entrenamiento

No se trata de un modelo con entrenamiento propio: el repositorio describe optimizaciones de inferencia sobre Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE). Las innovaciones técnicas documentadas son: kernels `matvec` para decodificación (`omv.cu`) especializados para pasos de uno a cuatro tokens, que elevan el ancho de banda efectivo de las lecturas de matrices pequeñas y de expertos de 68–90 GB/s a 100–150 GB/s en el Orin, con un kernel de dos tokens que lee una vez un experto compartido; una cadena fusionada de operaciones pequeñas (`fbt.cu`) que agrupa elementwise y conversiones en un único lanzamiento; un temporizador por operación (`optime.cu`, `GGML_CUDA_OPTIME=N`) para medir costes reales; y la shortlist de drafts (`GGML_CUDA_OMV_DRAFT_LIST=FILE`, `GGML_CUDA_OMV_DRAFT_LIST_N=N`), que limita la pasada MTP a las N filas más frecuentes de la cabeza de salida (en lugar de las 131.072) sin reducir la tasa de aceptación.

El empleo de decodificación especulativa se apoya en la cabeza MTP de Qwen4, con 0, 1 o 2 drafts según el ajuste. En las mediciones del autor, con dos drafts se aceptan el 78–79 % de los guesses en código y el 48–55 % en prosa; la shortlist de 65.536 tokens reduce a la mitad una pasada MTP que costaba 1,38 ms de 1,8 ms en puntuar 131.072 filas. El fichero `pistil/draft-list.bin` se genera a partir de 10 MB de manuales en inglés y código Python con el tokenizador de Qwen4, y puede regenerarse con `draft_list.py` sobre texto propio. La compilación de referencia es `-DCMAKE_CUDA_ARCHITECTURES=87` y se comprueba con `test-backend-ops` (22.660 de 22.660 pruebas en el Orin).

## Capacidades

- Ejecución acelerada de Qwen4-35B-A3B en Jetson AGX Orin mediante `llama-server`, con kernels activados por defecto en `sm_87` (`GGML_CUDA_OMV=0` los desactiva para comparaciones).
- Decodificación especulativa con drafts MTP (uno o dos por paso) y controle de `--spec-draft-n-max` y `--spec-draft-p-min`.
- Compatibilidad con el drafter de n-gramas (`--spec-type ngram-simple`), útil en edición de ficheros, donde el autor reporta hasta 183 tok/s.
- Shortlist configurable de tokens para abaratar la pasada MTP, con generación del fichero a partir de un corpus propio.
- Bonus de servicio HTTP en `llama-server`: un request puede limitar sus propios drafts con `speculative.n_max`.
- Compatibilidad con el esquema de chat Jinja (`--jinja`) y carga por `mmap` (`--load-mode mmap`).
- Perfilado por operación mediante variables de entorno (`GGML_CUDA_OPTIME=N`).
- Funciones experimentales desactivadas por defecto: `GGML_CUDA_PERSISTENT`, `GGML_CUDA_Q8_REUSE`, `GGML_CUDA_MMVQ_INKERNEL` (más lentas en las pruebas del autor en el caso del executor persistente).

## Casos de uso

- Servidor de inferencia local en robótica o vehículos con Jetson AGX Orin: `llama-server` con `-ngl 99 -c 32768 --jinja` y dos drafts MTP para obtener en torno a 50 tok/s en un modelo de 35B con GGUF Q4_K_M, sin salir del dispositivo.
- Asistente de código integrado en workflows de desarrollo: la shortlist de 65.536 tokens, construida con manuales en inglés y Python, eleva la aceptación de drafts al 78–79 % en código y lleva la generación a 56,9 tok/s, lo que reduce la latencia percibida en autocompletado y edición asistida.
- Edición masiva de ficheros y refactorizaciones sobre contexto largo: con el drafter de n-gramas activado la edición llega a 183 tok/s, porque la mayor parte del texto ya está en el contexto y la decodificación especulativa acierta muy a menudo.
- Despliegue en entornos sin conectividad o con requisitos de privacidad (industria, sanidad, defensa): el bloque completo es un fork de llama.cpp y un GGUF local; no requiere servicios внешos.
- Perímetro de red con límites por petición: el ajuste `speculative.n_max` por request permite bajar el número de drafts en peticiones sensibles a latencia o en concurrencia alta, sin tocar la configuración del servidor.
- Experimentación con decodificación especulativa: el entorno permite comparar fair-hour `stock` frente a `Pistil` en el mismo Orin con `GGML_CUDA_OMV=0`, y verificar los kernels con `test-backend-ops`.
- Comparación de cuantizaciones de Qwen4-35B-A3B en el propio dispositivo: el autor mide a igual hardware un GGUF mixto de 33 GB (51,8 tok/s) y un UD-Q4_K_M de 35,2 GB (50,3 tok/s), útil para calibrar la contrapartida calidad/velocidad.

## Benchmarks y rendimiento

Todas las cifras provienen de las mediciones del autor en un único Jetson AGX Orin 64 GB (L4T R39.2.1, CUDA `sm_87`), con `llama-server`, tres prompts (código, explicación, lista) de 300 tokens cada uno, y una dispersión entre ejecuciones de aproximadamente 1 tok/s. No hay datos de MMLU, HumanEval ni GSM8K.

GGUF mixto de 33 GB con cabeza MTP de Qwen del 2026-12-07:

| Configuracion | tok/s (media) |
|---|---|
| llama.cpp b12973 stock, sin drafts | 32,4 |
| stock, un draft MTP | 44,5 |
| Pistil, sin drafts | 37,9 |
| Pistil, un draft MTP | aprox. 49 |
| Pistil, dos drafts MTP | 50,0 |
| Pistil, dos drafts MTP + shortlist de 65.536 | 51,8 (código 58; prosa 48–49) |

GGUF público `Unsloth/Qwen4-35B-A3B-UD-Q4_K_M` (dos partes, 35,2 GB, cabeza MTP integrada):

| Configuracion | llama.cpp stock b12973 | Pistil | Mejora |
|---|---|---|---|
| Sin drafts | 31,6 | 36,6 | +16 % |
| Un draft MTP | 42,3 | 46,8 | +11 % |
| Dos drafts MTP | 44,1 | 48,4 | +10 % |
| Dos drafts MTP + shortlist de 65.536 | — | 50,3 (código 56,9; prosa 47,9 / 46,2) | +14 % sobre el mejor de stock |

| Comparacion extremo a extremo | tok/s |
|---|---|
| Stock, mejor ajuste (dos drafts MTP) | 44,1 |
| Pistil, mejor ajuste (dos drafts + shortlist) | 50,3 |
| Stock, sin drafts | 31,6 |
| Pistil, mejor ajuste | 50,3 |

Tasas de aceptación de drafts idénticas entre ambos builds (dos drafts: código 78–79 %, prosa 48–55 %). Edición de ficheros con drafter de n-gramas: 183 tok/s. `test-backend-ops`: 22.660 de 22.660 pruebas superadas.

## Requisitos de hardware

- Hardware medido: un Jetson AGX Orin de 64 GB (arquitectura CUDA `sm_87`, sistema L4T R39.2.1). No se publican mediciones en GPU de sobremesa ni en centros de datos.
- Memoria necesaria: el GGUF medido pesa 33 GB (mixto) o 35,2 GB (UD-Q4_K_M en dos partes), más aproximadamente 12 GB de tablas de token-embedding y n-gramas de Qwen4 que permanecen mapeadas en RAM de CPU.
- Recomendación crítica del autor: bloquear esas tablas en RAM con `mlock`; sin ello, dejándolas a la page cache, una de cada tres ejecuciones se atascaba (31 tok/s mezclado con 12–20 tok/s). Con `mlock`, todas las ejecuciones quedan dentro de 0,1 tok/s. Aplica también a llama.cpp estándar.
- GPU recomendadas: solo hay recomendación explícita para Jetson AGX Orin 64 GB; para otras GPU no hay datos disponibles.
- ¿Cabe en GPU de consumo? No hay datos publicados para tarjetas de 24 GB o menos; el único punto de referencia es un fichero de 33–35,2 GB sobre memoria compartida de 64 GB.
- Opciones de despliegue: compilación propia de Pistil (`cmake -B build -DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=87 -DCMAKE_BUILD_TYPE=Release`) y `llama-server`; los kernels están activos por defecto en `sm_87` y se desactivan con `GGML_CUDA_OMV=0`. No se reportan vLLM, TGI, Ollama ni llama.cpp en CPU.
- Latencia y throughput: 51,8 tok/s (33 GB, mejor ajuste) y 50,3 tok/s (35,2 GB, mejor ajuste) en decodificación de texto general; 58 tok/s y 56,9 tok/s en código; 48–49 tok/s y 47,9/46,2 tok/s en prosa; 183 tok/s en edición de ficheros con drafter de n-gramas. No se informa de latencia de prefill ni de TTFT.

## Comparativa con modelos similares

No hay comparativas contra modelos de la misma categoría publicadas por el autor. La única comparación disponible es frente a llama.cpp release b12973 sin modificar en el mismo hardware:

| Sistema | Politica de drafts | tok/s (33 GB) | tok/s (35,2 GB) |
|---|---|---|---|
| llama.cpp b12973 | Sin drafts | 32,4 | 31,6 |
| llama.cpp b12973 | Dos drafts MTP | no medido en este tabla | 44,1 |
| Pistil | Sin drafts | 37,9 | 36,6 |
| Pistil | Dos drafts MTP | 50,0 | 48,4 |
| Pistil + shortlist 65.536 | Dos drafts MTP | 51,8 | 50,3 |

Alternativas a valorar (por compararse sobre el mismo GGUF de Qwen4-35B-A3B): llama.cpp estándar b12973, que ejecuta el mismo fichero sin los kernels ni la shortlist; y cualquier servidor de inferencia que soporte GGUF con decodificación especulativa, del que no hay datos medidos en este hardware. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para este fork.

## Limitaciones y advertencias

- No contiene pesos: la página de Hugging Face tiene un tamaño de 0,0 GB; hay que descargar un GGUF de Qwen4-35B-A3B por separado y ese GGUF conserva la licencia del modelo base.
- El método está específicamente optimizado para `sm_87` (Jetson AGX Orin); los kernels están activados por defecto solo para esa arquitectura y no hay datos de rendimiento en otras GPU.
- Las optimizaciones experimentales `GGML_CUDA_PERSISTENT`, `GGML_CUDA_Q8_REUSE` y `GGML_CUDA_MMVQ_INKERNEL` están desactivadas por defecto y el propio autor indica que el executor persistente fue más lento en sus pruebas.
- La shortlist depende del dominio: el fichero incluido se generó con 10 MB de manuales en inglés y código Python; con otros idiomas o dominios hay que regenerarlo con `draft_list.py` o la aceptación de drafts puede caer. El autor mide aceptación del 48–55 % en prosa frente al 78–79 % en código.
- Sin `mlock` de las tablas de tokens y n-gramas (unos 12 GB), el throughput se degrada de forma errática de 31 a 12–20 tok/s en una de cada tres ejecuciones.
- No se han publicado evaluaciones de sesgos, riesgo de alucinación ni calidad multilingüe del fork en sí; el fork no modifica los pesos, así que esos riesgos son los del modelo base Qwen4-35B-A3B.
- La licencia MIT se declara para el contenido del repositorio; no se especifica la licencia de uso comercial del GGUF que se utilice al margen de la del modelo base.
- No hay información sobre idiomas soportados ni sobre compatibilidad con herramientas de agentes y tool calling más allá de lo heredado del modelo base y del esquema Jinja de `llama-server`.
- Los datos de rendimiento provienen de un único dispositivo, tres prompts y 300 tokens por prompt, con una dispersión de ±1 tok/s; no hay pruebas de concurrencia ni de cargas sostenidas.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/SFRNai/Pistil-Qwen4-A3B
- Código (fork de llama.cpp): https://github.com/SFRNai/Pistil-Qwen4-A3B
- llama.cpp original: https://github.com/ggml-org/llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF recomendado en las mediciones: `Unsloth/Qwen4-35B-A3B-UD-Q4_K_M` (referenciado por el autor; no se proporciona URL directa)
