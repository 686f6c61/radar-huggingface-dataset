# Tdamre/LoopForge-100M

## Resumen

LoopForge-100M es un lanzamiento de investigación de Tdamre que contiene dos checkpoints de transformers entrenados desde cero en una única RTX 4090 durante aproximadamente 2,20 horas cada uno: un transformer denso de 101,06 millones de parámetros (`dense-100m`, 15 capas) y un transformer recurrente en profundidad de 19,89 millones de parámetros únicos (`chrono-20m-x5`, 3 capas aplicadas 5 veces). El objetivo del estudio es comparar ambos modelos bajo un régimen de cómputo equivalente para evaluar si la recurrencia en profundidad permite a un modelo 5,08 veces más pequeño retener la calidad de uno denso mucho mayor.

La relevancia del release es doble. Por un lado, aporta evidencia empírica sobre arquitecturas looped o depth-recurrent en el régimen de modelos pequeños, con extrapolación de cómputo en test-time (ejecutar más bucles de los entrenados mejora el razonamiento zero-shot). Por otro, documenta una pila de entrenamiento completa en Triton FP8 con acumulación FP32 y optimizador Muon con `bmm` batcheado por forma, reportando cifras de rendimiento concretas en hardware consumer (RTX 4090).

Ambos checkpoints se distribuyen en BF16 safetensors con licencia Apache 2.0, junto con el código, las trayectorias de entrenamiento, los resultados de nueve benchmarks y el informe técnico. El modelo está orientado exclusivamente al inglés y su escala (100M) lo sitúa en el segmento de modelos pequeños para experimentación, no para producción de alta calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`dense-100m`, 15 capas) y transformer recurrente en profundidad (`chrono-20m-x5`, 3 capas x 5 bucles) |
| Parametros totales | 101,06M (`dense-100m`) / 19,89M únicos y 73,01M efectivos (`chrono-20m-x5`) |
| Parametros activos | No aplica (no es MoE); en `chrono-20m-x5` los parámetros efectivos reflejan el cómputo por los 5 bucles |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Pesos publicados en BF16; no se documentan cuantizaciones GGUF, FP8 ni INT8 para inferencia (el FP8 se usa solo en entrenamiento) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16): 202,1 MB para `dense-100m`, 39,8 MB para `chrono-20m-x5` |

## Arquitectura y entrenamiento

`dense-100m` es un transformer denso convencional de 15 capas y 101,06M de parámetros. `chrono-20m-x5` es un transformer recurrente en profundidad: un núcleo de 3 capas que se aplica 5 veces (K=5), dando 15 capas efectivas con solo 19,89M de parámetros únicos. Ambos se entrenaron desde cero sobre FineWeb-Edu, SmolLM-Corpus y FineMath, con 1,089B tokens vistos para el denso (10,8 repeticiones) y 1,292B para el recurrente (64,9 repeticiones), sin repetición del 0% según la model card. El entrenamiento se dividió en dos etapas: Stage 1 de 872M tokens y Stage 2 de cooldown.

La innovación técnica principal es el sistema de entrenamiento: GEMMs en Triton FP8 con acumulación FP32, autotuneado, que alcanza 409,7 TFLOPS en la forward del FFN y 363,4 TFLOPS en el backward de `dW` (2,07–2,15 veces sobre cuBLAS BF16 y +60,7% sobre cuBLASLt FP8 en `dW`), combinado con un optimizador Muon con `bmm` batcheado por forma (7,2 veces más rápido). El entrenamiento end-to-end alcanza 142,5k tok/s en `dense-100m` (1,87 veces, con 11,4 GB menos de VRAM) y 165,4k tok/s en `chrono-20m-x5` (1,65 veces, con 11,1 GB menos). No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con pipeline `text-generation`.
- Razonamiento zero-shot evaluado en tareas de sentido común y conocimiento (HellaSwag, ARC-Easy, ARC-Challenge, OpenBookQA, PIQA, WinoGrande, LAMBADA).
- Extrapolación de cómputo en test-time: ejecutar `chrono-20m-x5` con más bucles de los entrenados (K=6, K=7) mejora el rendimiento zero-shot de forma monótona.
- Control del número de bucles en inferencia mediante el parámetro `n_loops_override` de la API de generación.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking.
- Capacidad multilingüe: no disponible (solo inglés declarado).

## Casos de uso

- Investigación sobre recurrencia en profundidad: comparar `dense-100m` y `chrono-20m-x5` bajo cómputo equivalente para estudiar la eficiencia paramétrica de arquitecturas looped, usando los checkpoints y las trayectorias publicadas.
- Experimentos de test-time compute: ejecutar `chrono-20m-x5` con K de 1 a 10 y medir la curva de mejora en tareas de razonamiento, aprovechando que el núcleo recurrente sigue contrayendo de forma estable (`||Δh_k|| / ||h_{k-1}||` de 0,415 a 0,314 entre K=5 y K=7).
- Reproducción de la pila de entrenamiento FP8: usar el código del repositorio GitHub para replicar el autotuneado de Triton FP8 con acumulación FP32 y el optimizador Muon con `bmm` batcheado en una RTX 4090.
- Benchmarking de kernels GEMM: emplear los scripts y logs de `benchmarks/` para comparar Triton FP8 frente a cuBLAS y cuBLASLt en hardware consumer.
- Docencia y divulgación: modelos de 100M y 20M con pesos de 202 MB y 39,8 MB respectivamente, adecuados para demostrar conceptos de arquitectura y entrenamiento en un portátil con GPU consumer.
- Pruebas de infraestructura de inferencia: validar pipelines de carga de safetensors BF16 y generación con la API `loopforge.generate` antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados zero-shot publicados en la model card (2,20 horas cada uno en 1x RTX 4090, Triton FP8):

| Benchmark | `dense-100m` | `chrono-20m-x5` |
|---|---:|---:|
| FineWeb Val PPL | 32,96 | 39,44 |
| WikiText-103 PPL | 59,64 | 75,32 |
| HellaSwag-500 (norm / raw) | 37,8% / 32,4% | 36,4% / 33,2% |
| ARC-Easy-500 (norm / raw) | 34,4% / 45,8% | 31,6% / 42,0% |
| ARC-Challenge (299) | 24,41% | 25,08% |
| OpenBookQA (500) | 30,4% | 26,6% |
| PIQA (500) (norm / raw) | 60,8% / 62,4% | 58,2% / 59,4% |
| WinoGrande (500) | 52,8% | 50,4% |
| LAMBADA (500) | 20,4% | 18,2% |
| Tokens vistos (0% repeat) | 1,089B (10,8x) | 1,292B (64,9x) |
| Throughput (VRAM) | 137,6k tok/s (8,9 GB) | 162,9k tok/s (6,9 GB) |

Extrapolación en test-time de `chrono-20m-x5`:

| Configuración | ARC-Easy-200 (norm / raw) | HellaSwag-200 (norm) | Contracción `||Δh_k|| / ||h_{k-1}||` |
|---|---:|---:|---:|
| K=5 (15L, entrenado) | 22,5% / 35,0% | 39,0% | 0,415 |
| K=6 (18L) | 26,0% / 36,0% | 39,5% | 0,345 |
| K=7 (21L) | no disponible / 39,0% | 40,5% | 0,314 |

`chrono-20m-x5` retiene el 94,7% de la precisión media en 7 tareas de `dense-100m` con el 19,7% del peso, y supera al denso en ARC-Challenge (25,08% frente a 24,41%) y HellaSwag-500 raw (33,2% frente a 32,4%).

## Requisitos de hardware

- VRAM de inferencia: no se documenta explícitamente; por tamaño de pesos, `dense-100m` en BF16 ocupa 202,1 MB y `chrono-20m-x5` 39,8 MB, por lo que ambos caben con holgura en cualquier GPU consumer con al menos 2–4 GB de VRAM.
- VRAM de entrenamiento reportada: 8,9 GB para `dense-100m` y 6,9 GB para `chrono-20m-x5` en una RTX 4090 con la pila Triton FP8.
- GPU recomendadas: RTX 4090 (hardware del estudio); cualquier GPU NVIDIA con soporte CUDA es suficiente para inferencia dado el tamaño.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente con unos pocos GB de VRAM.
- Opciones de despliegue: la model card solo documenta la API propia del repositorio (`loopforge.trainer.load_checkpoint` y `loopforge.generate.generate_text`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 137,6k tok/s para `dense-100m` y 162,9k tok/s para `chrono-20m-x5` en entrenamiento con Triton FP8 en RTX 4090; no se publica throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LoopForge-100M (`dense-100m`) | 101,06M | no disponible | Apache 2.0 | Hugging Face y GitHub |
| LoopForge-100M (`chrono-20m-x5`) | 19,89M únicos / 73,01M efectivos | no disponible | Apache 2.0 | Hugging Face y GitHub |
| LoopForge-1B | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face (release companion) |

No se dispone de datos de benchmarks de modelos externos en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelos de escala muy pequeña (100M y 20M): la calidad de generación es limitada; los resultados en LAMBADA (20,4% y 18,2%) y OpenBookQA (30,4% y 26,6%) indican un conocimiento factual y de sentido común escaso.
- Solo inglés: no hay soporte multilingüe declarado.
- Riesgo de alucinación alto por el tamaño y la distribución de entrenamiento (FineWeb-Edu, SmolLM-Corpus, FineMath), sin alineación documentada (no se menciona RLHF ni DPO).
- Longitud de contexto no documentada; no debe asumirse una ventana larga.
- `chrono-20m-x5` se entrenó solo con K=5; la extrapolación a K>5 mejora en las pruebas publicadas, pero no hay garantía de estabilidad más allá de K=7 ni en todas las tareas.
- La pila de entrenamiento depende de Triton FP8 y Muon; la reproducibilidad exige GPU NVIDIA compatible y el código del repositorio GitHub.
- No se documentan cuantizaciones para inferencia (GGUF, FP8, INT8), lo que limita el despliegue en herramientas estándar como llama.cpp u Ollama.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado para producción por su escala y ausencia de alineación.

## Enlaces

- Hugging Face: https://huggingface.co/Tdamre/LoopForge-100M
- Repositorio GitHub y código: https://github.com/adybag14-cyber/loopforge-1b
- Informe técnico completo: `RESEARCH_100M_VS_20Mx5.md` en el repositorio de Hugging Face
- Release companion 1B: https://huggingface.co/Tdamre/LoopForge-1B
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolLM-Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
