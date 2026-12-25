# omko-ai/Inkling-2-Mini-PTL-OV

## Resumen

Inkling-2-Mini-PTL-OV es una compilación cuantizada a 2 bits ("omko-2bit") del modelo Inkling-2-Mini de Thinking Machines Lab, un modelo MoE de 26.000 millones de parámetros, preparada por omko-ai para ejecutarse en la GPU Arc B390 de los procesadores Intel Core Ultra serie 3 (Panther Lake) bajo Linux con el runtime `omko` sobre OpenVINO 2026.4.1.

El problema que resuelve es el de ejecutar un modelo de razonamiento de gran tamaño en hardware de cliente con memoria compartida limitada: el build ocupa 8,9 GB en disco y alcanza un pico de 17,2 GB de memoria en uso, frente a los 20,2 GB del modelo original. Según la model card, obtiene un 82,4% de precisión media en seis benchmarks de razonamiento y código, frente al 72,7% del build de tamaño más cercano (AtomicChat AD-IQ2_M, 8,7 GB) y al 86,9% del original.

Es relevante porque demuestra que es posible conservar la mayor parte de la capacidad de un MoE de 26B con una cuantización agresiva de 2 bits mediante un formato y unos kernels propios, y porque habilita inferencia local en un SoC Intel sin GPU dedicada, con una ventana de contexto de 65.536 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Inkling-2-Mini); cuantizacion para OpenVINO |
| Parametros totales | 26B (segun la model card del build: "26B MoE") |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | 2 bits (omko-2bit, receta Omko Fit v1); tamano en disco 8,9 GB |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Omko Open Model License (OOML) v1.0 (`license: other`) |
| Formato de pesos | OpenVINO (libreria `openvino`); el repositorio incluye el wheel `omko-0.6.8` y el driver de GPU Intel 26.22.38646.4 |

## Arquitectura y entrenamiento

El modelo subyacente, Inkling-2-Mini, es un MoE de 26B parámetros desarrollado por Thinking Machines Lab. La model card de este repositorio no detalla el número de expertos, los parámetros activos por token, el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO: esa información no está disponible en la documentación proporcionada.

La innovación de este build es el pipeline de cuantizacion propio de omko ("Omko Fit v1"): pesos a 2 bits con kernels de GPU específicos para Arc B390, empaquetados como módulo instalable de `omko` que arrastra OpenVINO 2026.4.1. La model card reporta que el build conserva un 82,4% de precisión media frente al 86,9% del original, y supera en precisión a builds de 2 y 3 bits más grandes (bartowski IQ2_XXS con 81,4% en 10,3 GB, ISTA IQ3_XXS con 81,4% en 10,6 GB). El único dato de rendimiento temporal publicado es el tiempo de carga: unos 50 segundos la primera vez y unos 10 segundos en ejecuciones posteriores.

## Capacidades

- Generación de texto conversacional en inglés (`pipeline: text-generation`, tag `conversational`).
- Razonamiento y matemáticas: evaluado en GPQA Diamond, MMLU-Pro, AIME 2025, HMMT February 2025 y HMMT February 2026.
- Generación de código: evaluado en LiveCodeBench v6.
- Entrada de solo texto: la model card indica explícitamente que el modelo original acepta imágenes, pero este build no.
- Ventana de contexto larga: 65.536 tokens, suficiente para conversaciones multi-turno extensas y documentos largos en inglés.
- Ejecución local en GPU integrada Intel Arc B390 mediante el runtime `omko` (instalación del driver de GPU sin privilegios de administrador y diagnóstico con `omko doctor`).
- Soporte de tool calling, function calling, agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en portátil con Panther Lake: el modelo se ejecuta íntegramente en la Arc B390 con 17,2 GB de pico de memoria, sin conexión a la nube y reutilizando la caché de Hugging Face (carga de ~10 s tras la primera ejecución).
- Razonamiento técnico y de matemáticas en estación de trabajo sin GPU dedicada: el build mantiene un 82,4% de precisión media en seis benchmarks de razonamiento y código, lo que permite asistencia en problemas de nivel GPQA/AIME en local.
- Autocompletado y revisión de código en el editor: el modelo puntúa en LiveCodeBench v6 y su ventana de 65.536 tokens permite incluir ficheros y contexto de repositorio en el prompt.
- Purga de documentación y resúmenes largos en inglés: la ventana de contexto de 65.536 tokens admite documentos extensos en una sola pasada, siempre que el texto esté en inglés.
- Prototipado de aplicaciones de IA en entornos de desarrollo sobre Linux: el paquete `omko` con OpenVINO 2026.4.1 se instala con `pipx` y se invoca con `omko chat`, lo que facilita desplegar demos internas sin infraestructura GPU externa.
- Evaluación comparativa de cuantizaciones: el repositorio publica una tabla con seis builds de bajo bit (AtomicChat, Unsloth, bartowski, ISTA) y el modelo original, útil como referencia para decidir el compromiso tamaño/precisión en despliegues locales.
- Aplicaciones de bajo consumo para inferencia offline: la ejecución en GPU integrada de un SoC evita el consumo de una GPU discreta, lo que encaja en escenarios de campo o movilidad con requisitos de confidencialidad de datos.

## Benchmarks y rendimiento

La model card publica un único resultado agregado: la media de precisión en seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT February 2025, HMMT February 2026 y LiveCodeBench v6). No se ofrecen puntuaciones individuales por benchmark.

| Build | Tamano (GB) | Precision media (%) |
|---|---|---|
| AtomicChat AD-IQ2_M | 8,7 | 72,7 |
| **omko-2bit (este build)** | **8,9** | **82,4** |
| Unsloth UD-Q2_K_XL | 9,1 | 75,7 |
| bartowski IQ2_XXS | 10,3 | 81,4 |
| AtomicChat AD-IQ2_XXS | 10,4 | 76,4 |
| ISTA IQ3_XXS | 10,6 | 81,4 |
| Modelo original | 20,2 | 86,9 |

## Requisitos de hardware

- Hardware objetivo: GPU Arc B390 de los procesadores Intel Core Ultra serie 3 (Panther Lake), con Linux 24.04 o posterior.
- Memoria: 8,9 GB de pesos en disco y 17,2 GB de memoria en uso en el pico, según la model card.
- Cabe en GPU de cliente: sí, específicamente en la GPU integrada Arc B390 de Panther Lake; no está pensado para GPUs dedicadas NVIDIA o AMD, para las cuales el autor remite al build GGUF.
- Opciones de despliegue: runtime `omko` 0.6.8 (paquete Python con OpenVINO 2026.4.1) en Panther Lake; para otras plataformas existen repositorios hermanos: `omko-ai/Inkling-2-Mini-AppleSilicon-MLX` (Mac con Apple Silicon, oMLX), `omko-ai/Inkling-2-Mini-QNN` (NPU Hexagon de Snapdragon 8 Elite Gen 5) y `omko-ai/Inkling-2-Mini-llama_cpp-GGUF` (llama.cpp en GPU o CPU, entre 9,1 y 14,5 GB).
- Latencia y throughput: no disponibles. Solo se publican tiempos de carga: ~50 s la primera ejecución y ~10 s las posteriores.
- Driver: el repositorio incluye el driver de GPU Intel 26.22.38646.4, que `omko` instala en el directorio del usuario sin privilegios de administrador si falta o es antiguo.

## Comparativa con modelos similares

| Modelo / build | Parametros | Contexto | Precision media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omko-2bit (este build) | 26B MoE (2 bits, 8,9 GB) | 65.536 | 82,4% | OOML v1.0 | Hugging Face, runtime `omko` en Panther Lake |
| Inkling-2-Mini original | 26B MoE (20,2 GB) | no disponible | 86,9% | no disponible | Hugging Face (`thinkingmachines`) |
| bartowski IQ2_XXS | 26B MoE (2 bits, 10,3 GB) | no disponible | 81,4% | no disponible | Hugging Face, formato GGUF |
| Unsloth UD-Q2_K_XL | 26B MoE (2 bits, 9,1 GB) | no disponible | 75,7% | no disponible | Hugging Face, formato GGUF |
| ISTA IQ3_XXS | 26B MoE (3 bits, 10,6 GB) | no disponible | 81,4% | no disponible | Hugging Face, formato GGUF |

## Limitaciones y advertencias

- Idioma: solo inglés (`en`); el rendimiento en castellano no está documentado.
- Modalidad: entrada solo de texto; la model card advierte de que el modelo original también acepta imágenes y este build no.
- Precisión: el build pierde 4,5 puntos porcentuales frente al modelo original (82,4% vs. 86,9%) en la media de benchmarks.
- Plataforma: requiere Linux (Ubuntu 24.04 o superior) y hardware Panther Lake con Arc B390; para otras GPU o CPU hay que usar los builds hermanos (GGUF, MLX, QNN).
- Licencia: OOML v1.0, una licencia "other" no estándar; deben revisarse los ficheros LICENSE y NOTICE antes de cualquier uso comercial, ya que las condiciones no están detalladas en la información disponible.
- Riesgo de alucinación: no disponible en la documentación proporcionada; al ser un modelo de texto generalista debe asumirse el riesgo habitual y validar las salidas en producción.
- Sesgos conocidos: no disponibles.
- Soporte de tool calling y agentes: no documentado, por lo que no conviene asumirlo en arquitecturas de producción.
- Memoria: el pico de 17,2 GB duplica el tamaño de los pesos; en máquinas con memoria compartida reducida esto puede ser un cuello de botella.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Autor del modelo base (Thinking Machines Lab): https://huggingface.co/thinkingmachines
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Build para Apple Silicon (MLX): https://huggingface.co/omko-ai/Inkling-2-Mini-AppleSilicon-MLX
- Build para Snapdragon (QNN): https://huggingface.co/omko-ai/Inkling-2-Mini-QNN
- Receta Omko Fit v1 (Space con changelog): https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- OpenVINO: https://github.com/openvinotoolkit/openvino
- Intel compute runtime: https://github.com/intel/compute-runtime
