# omko-ai/Inkling-2-Mini-PTL-OV

## Resumen

Inkling-2-Mini-PTL-OV es una cuantización de 2 bits del modelo Inkling-2-Mini (26B parámetros totales, arquitectura MoE) desarrollada por omko-ai para ejecutarse en la GPU Arc B390 de los procesadores Intel Core Ultra serie 3 (Panther Lake) bajo Linux. El modelo base pertenece a Thinking Machines Lab y en su versión original acepta entrada de texto e imagen; esta build está limitada a texto.

La relevancia de esta ficha radica en que demuestra que un modelo MoE de 26B puede comprimirse a 8,9 GB y ejecutarse en hardware de consumo con 17,2 GB de memoria en uso pico, manteniendo una precisión media del 82,4% en seis benchmarks frente al 86,9% del modelo original. El runtime utilizado es `omko 0.6.8`, que instala OpenVINO 2026.4.1 y kernels GPU propios, y el formato de pesos es OpenVINO IR en lugar de los habituales safetensors o GGUF.

La ficha se centra en esta build específica para Panther Lake; para otras plataformas existen builds separadas para Apple Silicon (MLX), NPU Hexagon de Snapdragon y llama.cpp (GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; detalles internos no disponibles |
| Parametros totales | 26B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | 2 bits (omko-2bit); otras builds del modelo base: IQ2_M, IQ2_XXS, Q2_K_XL, IQ3_XXS |
| Idiomas soportados | ingles (en) |
| Licencia | OOML (Omko Open Model License) v1.0 |
| Formato de pesos | OpenVINO IR (runtime `omko` 0.6.8, OpenVINO 2026.4.1) |
| Tamano del repo | 9,0 GB (pesos de 8,9 GB) |
| Memoria pico en ejecucion | 17,2 GB |
| Entrada | solo texto (el modelo original acepta imagenes) |
| Hardware objetivo | Intel Core Ultra serie 3 (Panther Lake), GPU Arc B390 |
| Sistema operativo | Linux, Ubuntu 24.04 o superior |
| Driver GPU incluido | Intel compute runtime 26.22.38646.4 |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un MoE de 26B parámetros de Thinking Machines Lab. Esta build concreta es una cuantización de 2 bits generada con la receta Omko Fit v1, empaquetada en formato OpenVINO IR para aprovechar la GPU Arc B390 de Panther Lake. No se dispone de información sobre el número de parámetros activos por token, el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; todos esos datos figuran como no disponibles en la información proporcionada.

La innovación técnica destacable de esta build es la propia cuantización a 2 bits: el autor reporta una precisión media del 82,4% en seis benchmarks con 8,9 GB de pesos, frente a otras builds de tamaño similar (8,7 GB con 72,7%, 9,1 GB con 75,7%) y builds algo mayores (10,3-10,6 GB con 81,4%). El modelo original, con 20,2 GB, alcanza el 86,9%. La build incluye además el runtime `omko` como paquete pip con kernels GPU propios, un driver de GPU Intel empaquetado y un fichero `omko.json` con los hashes sha256 de cada archivo.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolución de problemas: el autor evalúa el modelo en GPQA Diamond, MMLU-Pro, AIME 2025 y HMMT (febrero 2025 y febrero 2026), lo que indica capacidad para razonamiento científico y matemático de competición.
- Generación de código: evaluado en LiveCodeBench v6.
- Ventana de contexto de 65.536 tokens, adecuada para conversaciones multi-turno y documentos largos.
- Entrada exclusivamente de texto en esta build; la capacidad de visión del modelo original no está disponible aquí.
- Soporte de tool calling, function calling, modo thinking o agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo de idiomas del repositorio.

## Casos de uso

- Asistente conversacional local en portátiles con Panther Lake: el modelo corre íntegramente en la GPU integrada Arc B390 con 17,2 GB de memoria pico, lo que permite un asistente privado sin conexión a la nube en equipos de consumo.
- Razonamiento matemático y científico asistido: los benchmarks de AIME y HMMT sugieren utilidad para resolver problemas de competición y asistir en cálculo avanzado, con la ventaja de ejecutarse localmente.
- Generación y revisión de código en el editor: la evaluación en LiveCodeBench v6 respalda su uso como asistente de programación en un IDE, con contexto de 65.536 tokens para incluir ficheros completos.
- Análisis de documentos largos en inglés: la ventana de 65.536 tokens permite procesar informes, contratos o artículos completos en una sola pasada en local.
- Prototipado de aplicaciones de IA en el borde: el formato OpenVINO y el runtime `omko` facilitan integrar el modelo en aplicaciones de escritorio Linux sobre hardware Intel sin depender de servicios externos.
- Evaluación comparativa de cuantizaciones extremas: el repositorio incluye la tabla de precisión frente a tamaño de seis builds distintas, útil para investigadores que estudian el compromiso entre compresión y calidad en modelos MoE.
- Chat multi-turno con contexto largo: la combinación de ventana de 65.536 tokens y tag conversacional permite mantener sesiones extensas con historial completo.

## Benchmarks y rendimiento

La tabla publicada por el autor compara builds de baja precisión de Inkling-2-Mini. La métrica "Accuracy" es la media de seis benchmarks: GPQA Diamond, MMLU-Pro, AIME 2025, HMMT February 2025, HMMT February 2026 y LiveCodeBench v6.

| Build | Tamano (GB) | Precision media |
|---|---|---|
| AtomicChat AD-IQ2_M | 8,7 | 72,7% |
| omko-2bit (esta build) | 8,9 | 82,4% |
| Unsloth UD-Q2_K_XL | 9,1 | 75,7% |
| bartowski IQ2_XXS | 10,3 | 81,4% |
| AtomicChat AD-IQ2_XXS | 10,4 | 76,4% |
| ISTA IQ3_XXS | 10,6 | 81,4% |
| Modelo original | 20,2 | 86,9% |

No se han publicado resultados individuales por benchmark en la información disponible, solo la media agregada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 17,2 GB de memoria en uso pico en la GPU Arc B390; el tamaño de los pesos es de 8,9 GB.
- GPU objetivo: Intel Arc B390, integrada en procesadores Intel Core Ultra serie 3 (Panther Lake). No está diseñada para GPU NVIDIA o AMD.
- GPU de consumo: diseñada explícitamente para hardware de consumo Intel Panther Lake; no cabe en GPU consumer NVIDIA/AMD con el runtime `omko`.
- Opciones de despliegue: runtime `omko` 0.6.8 (instala OpenVINO 2026.4.1) sobre Ubuntu 24.04 o superior. Para otras plataformas existen builds alternativas del mismo modelo: MLX para Apple Silicon, QNN para NPU Hexagon de Snapdragon 8 Elite Gen 5 y GGUF para llama.cpp (9,1 a 14,5 GB).
- Latencia y throughput: no disponibles. El autor indica que la carga tarda unos 50 segundos la primera vez y unos 10 segundos en ejecuciones posteriores.
- El repositorio incluye un driver GPU Intel (26.22.38646.4) que `omko` puede instalar sin privilegios de administrador, y una herramienta de diagnóstico (`omko doctor`) para verificar la máquina.

## Comparativa con modelos similares

| Modelo / build | Parametros | Contexto | Precision media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omko-2bit (esta build) | 26B MoE | 65.536 | 82,4% | OOML v1.0 | OpenVINO, Arc B390 |
| Inkling-2-Mini original | 26B MoE | 65.536 | 86,9% | OOML v1.0 | Texto e imagen, 20,2 GB |
| bartowski IQ2_XXS | 26B MoE | 65.536 | 81,4% | OOML v1.0 | GGUF, 10,3 GB |
| ISTA IQ3_XXS | 26B MoE | 65.536 | 81,4% | OOML v1.0 | GGUF, 10,6 GB |
| Unsloth UD-Q2_K_XL | 26B MoE | 65.536 | 75,7% | OOML v1.0 | GGUF, 9,1 GB |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base Inkling-2-Mini; no se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo entrada de texto: esta build pierde la capacidad de visión del modelo original.
- Idioma limitado al inglés; no se garantiza rendimiento en castellano ni en otros idiomas.
- La precisión media cae del 86,9% del original al 82,4% con la cuantización de 2 bits; tareas sensibles a la precisión pueden degradarse más que la media.
- Riesgo de alucinación no cuantificado en la información disponible; aplican las precauciones habituales de un modelo de 2 bits.
- Licencia OOML v1.0 (Omko Open Model License): es una licencia "other" distinta de las licencias permisivas estándar; deben revisarse los términos del fichero LICENSE antes de uso comercial.
- Hardware muy específico: requiere Panther Lake con Arc B390 y Ubuntu 24.04 o superior; no funciona en GPU NVIDIA, AMD ni en macOS con este runtime (existen builds separadas para esas plataformas).
- El runtime `omko` y el driver GPU incluido son componentes propios del autor; la versión verificada es `omko` 0.6.8 con OpenVINO 2026.4.1.
- No hay información sobre tool calling, modo thinking ni soporte de agentes; no debe asumirse su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build para Apple Silicon (MLX): https://huggingface.co/omko-ai/Inkling-2-Mini-AppleSilicon-MLX
- Build para NPU Hexagon (QNN): https://huggingface.co/omko-ai/Inkling-2-Mini-QNN
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Receta Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- OpenVINO: https://github.com/openvinotoolkit/openvino
- Intel compute runtime: https://github.com/intel/compute-runtime
