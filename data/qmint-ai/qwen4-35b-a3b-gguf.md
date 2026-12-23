# qmint-ai/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B, un modelo multimodal de arquitectura MoE (mixture of experts) desarrollado por el equipo Qwen y publicado en Hugging Face bajo licencia Apache 2.0. La cuantización la realiza qmint-ai con el objetivo de reducir el peso del modelo para que pueda ejecutarse íntegramente en GPU de consumo, manteniendo la mayor parte de la capacidad del modelo original.

El modelo base cuenta con aproximadamente 56.376 millones de parámetros totales, de los cuales solo una fracción se activa por token (A3B, es decir, unos 3.000 millones de parámetros activos), lo que reduce el coste computacional por inferencia. El repositorio ofrece varias builds con distintos niveles de cuantización del "PLE" (per-layer embedding table, denominada "Engram" en la terminología de Unsloth): desde 1 bit hasta 4 bits, con tamaños que van de 17,27 GiB a 25,32 GiB.

La relevancia de esta cuantización radica en que permite ejecutar un modelo multimodal MoE de 56.000 millones de parámetros con 100% de la inferencia en GPU en tarjetas de 24 GB (como la RTX 4090 o el Apple M5 Pro con 24 GB de memoria unificada), usando llama.cpp estándar sin parches. Incluye innovaciones propias como Signal-Gain Balancing y cuantización nativa del PLE a 1 y 2 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal con atención, SSM y Hyper-C (según la model card, los detalles completos no están disponibles) |
| Parámetros totales | 56.376.690.560 (≈56,38 mil millones) |
| Parámetros activos | ≈3.000 millones (indicado por el sufijo A3B) |
| Longitud de contexto | no disponible (la model card menciona pruebas NIAH a 32K, pero no declara la ventana oficial) |
| Tipos de cuantización | Q1_0 (1-bit PLE), Q2_0-opt (2-bit PLE), IQ4_NL (4-bit PLE), IQ3_S, IQ3_XXS, Q5_K, IQ4_NL en el tronco MoE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en shards (Shard-1 tronco MoE + Shard-2 PLE) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un modelo MoE multimodal (pipeline `image-text-to-text`), con atención, componentes SSM y una arquitectura denominada Hyper-C en la model card. El tronco MoE contiene 40 bloques (`blk.0..39`) con expertos enrutados (`gate/up/down`) y expertos compartidos. También incluye una tabla de embeddings por capa (PLE o "Engram") de dimensión aproximada 160M × 128, con forma exacta `[128, 160003584]`.

El entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no está detallado en la información disponible. La cuantización, realizada por qmint-ai, aplica dos técnicas propias documentadas en preprints de Zenodo:

- **SwiGLU Signal-Gain Balancing** (doi:10.5281/zenodo.25321242): elimina el sobreoscillamiento de escala cúbica de SwiGLU (+7,2% a +8,1%) en las 8 capas tempranas `IQ3_S` (`blk.0..7`, 24 tensores), sin coste adicional en bytes ni latencia, dejando las capas más profundas sin recortar para preservar la ganancia de señal.
- **Native PLE quantization** (doi:10.5281/zenodo.25284115): cuantiza `per_layer_token_embd.weight` directamente desde Q8_0 sin pérdidas a `Q1_0` (128 pesos, 1,125 bpw, 2,68 GiB) y `Q2_0-opt` (64 pesos, 2,25 bpw, 5,36 GiB, con 4,18× menor MSE gaussiano por bloque que el `Q2_0` upstream), sin necesidad de parches en llama.cpp.

El reparto de tensores del Shard-1 (14,59 GiB, 911 tensores) es: expertos enrutados `blk.0..7` en `IQ3_S` con Signal-Gain; `blk.8..39` en `IQ3_XXS` (gate/up) e `IQ3_S` (down); expertos compartidos y `output.weight` en `Q5_K`; `token_embd` en `IQ4_NL`.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Capacidad multimodal de entrada imagen-texto (pipeline `image-text-to-text`), es decir, comprensión de imágenes.
- Razonamiento matemático y de código (la model card reporta resultados en HumanEval+ y AIME).
- Recuperación factual de conocimiento cerrado (TriviaQA reportado).
- Capacidad de contexto largo: la model card reporta 10/10 en NIAH a 32K con la build de 4-bit PLE.
- Soporte de cuantización agresiva con degradación controlada: la build de 1-bit PLE mantiene el tronco a 3 bits y reduce el PLE a 1 bit.
- Compatibilidad con llama.cpp estándar sin parches y con endpoints compatibles (`endpoints_compatible`).
- Etiquetas think: la model card no las menciona explícitamente; no disponible su soporte en esta cuantización.

## Casos de uso

- **Inferencia local en GPU de consumo**: con la build `QM-IQ3_S-1bitPLE` (17,27 GiB) el modelo cabe en una RTX 4090 de 24 GB o en un Apple M5 Pro de 24 GB, permitiendo ejecutar un MoE de 56B en local sin servidores dedicados.
- **Asistentes multimodales de escritorio**: la naturaleza image-text-to-text permite construir asistentes que reciben capturas de pantalla o imágenes y responden en texto, ejecutándose en un portátil con 24-32 GB de memoria unificada.
- **Generación de código asistida en IDE**: la build de 4-bit PLE reporta 91,5% en HumanEval+, adecuada para autocompletado y generación de funciones en entornos de desarrollo locales.
- **Análisis de documentos con contexto largo**: la ventana de contexto (con 10/10 en NIAH a 32K) permite resumir y consultar documentos extensos, contratos o informes técnicos en local.
- **Prototipado de agentes y tool calling**: al ser compatible con llama.cpp y endpoints compatibles, puede integrarse en pipelines de agentes que requieran razonamiento multi-paso con llamadas a herramientas, aunque la model card no detalla el soporte de function calling.
- **Investigación en cuantización de MoE**: las técnicas Signal-Gain y Native PLE están documentadas con preprints y código en GitHub, lo que convierte al repositorio en material de estudio y reproducción para investigadores que trabajen en compresión de modelos.
- **Servicio de chat con privacidad de datos**: al ejecutarse 100% en GPU local, permite desplegar un asistente conversacional sin enviar datos a la nube, útil en entornos sanitarios, legales o corporativos con requisitos de confidencialidad.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados (evaluados con 4-bit IQ4_NL PLE, build de 25,32 GiB, salvo indicación):

| Benchmark | Resultado | Notas |
|---|---|---|
| 4-Bench (macro) | 951/1.112 (85,52%) | +9 sobre Unsloth UD-IQ2_M, +17 sobre Stock 3-Bit MoE |
| Fair Macro-5 | 76,70% | promedio de 5 benchmarks |
| Fair AIME avg@4 | 47,08% | maj@4: 56,67% |
| NIAH 32K | 10/10 | recuperación en contexto largo |
| HumanEval+ | 91,5% | build 4-bit PLE |
| TriviaQA | 80,0% | build 4-bit PLE; 78,3% en build 2-bit PLE |
| Throughput | 8.884/219 t/s (prefill/decode) en RTX 5090 | build 1-bit PLE |
| Throughput | 201 t/s (5090), 64 t/s (M5 Pro) | build 2-bit PLE |
| Throughput | 60 t/s (M5 Pro) | build 1-bit PLE |

No se han publicado en la información disponible resultados de benchmarks del modelo base Qwen4-35B-A3B sin cuantizar.

## Requisitos de hardware

- **VRAM estimada**: 17,27 GiB (build 1-bit PLE), 19,95 GiB (2-bit PLE), 25,32 GiB (4-bit PLE). El repositorio completo ocupa 52,4 GB, pero cada build individual es mucho menor.
- **GPU recomendadas**: RTX 4090 (24 GB) para las builds de 1 y 2 bits; RTX 5090 para máximo throughput (8.884 t/s prefill con 1-bit PLE); GPUs de 32 GB o más (A100 40 GB, H100, RTX A6000) para la build de 4 bits.
- **Consumer GPU**: sí, la build de 1-bit PLE cabe en 24 GB (RTX 4090, Apple M5 Pro con memoria unificada de 24 GB). La build de 2 bits requiere 24-32 GB.
- **Opciones de despliegue**: llama.cpp estándar (sin parches), con soporte de endpoints compatibles; el formato GGUF también es compatible con Ollama y otros runners que lo soporten.
- **Latencia y throughput**: en RTX 5090, 8.884 t/s de prefill y 219 t/s de decode con la build de 1-bit PLE; 201 t/s de decode con 2-bit PLE. En Apple M5 Pro, 60-64 t/s de decode.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Tamaño en disco | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF (qmint-ai) | 56,38B totales / ~3B activos | no disponible (NIAH 32K) | Apache 2.0 | 17,27-25,32 GiB | PLE a 1-4 bits, Signal-Gain, llama.cpp sin parches |
| Qwen4-35B-A3B-GGUF (unsloth) | 56,38B totales / ~3B activos | no disponible | Apache 2.0 | ~21,6-30,7 GiB (UD-IQ2_XXS a UD-Q4_K_M) | PLE (engram) a 4 bits mínimo; la build de 1-bit PLE de qmint es 4,52 GiB menor que UD-IQ2_XXS |
| Qwen4-35B-A3B-GGUF (ISTA-DASLab) | 56,38B totales / ~3B activos | no disponible | Apache 2.0 | PLE en Q8_0 (20,27 GiB solo el PLE) | Cuantización del ngram/PLE en Q8_0 |

La ventaja principal de la cuantización de qmint-ai es el menor tamaño del PLE (1,125-2,25 bpw frente a 4,5 bpw de Unsloth o 8 bits de ISTA-DASLab) con cuantización nativa en llama.cpp, lo que permite caber en 24 GB. No se dispone de datos de benchmarks del modelo base sin cuantizar para comparar directamente.

## Limitaciones y advertencias

- **Riesgo de alucinación**: como todo modelo de lenguaje, puede generar información factual incorrecta; la cuantización agresiva del PLE a 1 bit puede degradar la recuperación factual (TriviaQA baja de 80,0% en 4 bits a 78,3% en 2 bits; no se reporta el valor en 1 bit).
- **Idiomas**: no se especifican los idiomas soportados; no se garantiza un rendimiento óptimo en castellano u otros idiomas distintos del inglés.
- **Contexto**: la longitud oficial de contexto no está declarada; aunque se reporta NIAH a 32K, no se confirma el límite real de la ventana.
- **Licencia**: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución; verificar la licencia del modelo base Qwen4-35B-A3B (también Apache 2.0 según los metadatos).
- **Compatibilidad de runners**: las builds `ple-shards/` usan `.gguf_file` intencionadamente para que los loaders GUI las ignoren; hay que cargar una carpeta `QM-IQ3_S-*bitPLE` completa.
- **Repositorio compartido**: las tres builds comparten el mismo Shard-1 (14,59 GiB); clonar el repo completo descarga ~71,4 GiB, por lo que conviene usar `--include "<folder>/*"` con la CLI `hf`.
- **Caveat de cuantización**: los benchmarks reportados corresponden mayoritariamente a la build de 4-bit PLE; el rendimiento de las builds de 1 y 2 bits en tareas de razonamiento y código no está detallado.
- **Sesgos**: no se documentan sesgos específicos en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qmint-ai/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de qmint-ai: https://qmint.ai/blog/qwen4-35b-a3b-qmint.html
- Preprint Signal-Gain (Zenodo): https://doi.org/10.5281/zenodo.25321242
- Preprint Native PLE (Zenodo): https://doi.org/10.5281/zenodo.25284115
- Código Signal-Gain (GitHub): https://github.com/qmint-ai/kld-swiglu-reasoning
- Código PLE Quantization (GitHub): https://github.com/qmint-ai/ple-quantization
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
