# TensorFold/MiniCPM5-15B-A2.5B-TFQ-4.50

## Resumen

MiniCPM5-15B-A2.5B-TFQ-4.50 es un checkpoint cuantizado del modelo MoE openbmb/MiniCPM5-15B-A2.5B, publicado por TensorFold mediante su codec propietario TFQ (TensorFold Quantization) en la variante TFP6 v6, un esquema de trellis nativo en int8 con cero tablas de búsqueda (zero-LUT). El objetivo es reducir el peso del modelo base en BF16 (30,02 GB) hasta 10,43 GB (un 65,2 % menos) manteniendo intactos los pesos no-MoE, de modo que el modelo quepa en GPUs de 12-16 GB y en Macs de 16-24 GB de memoria unificada.

El modelo base es un transformer decoder-only con 28 capas (una densa y 27 MoE), 160 expertos enrutados con top-16 más un experto compartido, dimensión oculta H=2048, dimensión intermedia I=512 y vocabulario de 130.560 tokens. La cuantización aplica 4,50 bits por peso de media solo a los expertos enrutados (entre 3,0 y 6,0 bpw según la capa), con los expertos compartidos protegidos a 6,0 bpw, mientras que embeddings, lm_head, atención GQA, normas y routers FP32 permanecen en BF16 original.

Es relevante porque demuestra que es posible servir un MoE de ~15B parámetros totales (2,5B activos) en hardware de consumo con una degradación de perplejidad mínima medida sobre WikiText-2 (+0,010 % en PPL) y un 94,92 % de coincidencia top-1 frente al modelo BF16 de referencia. La licencia Apache-2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE (28 capas: L00 densa + L01-L27 MoE), atención GQA con puerta, SwiGLU |
| Parametros totales | 15B en el modelo base; el repositorio safetensors reporta 1.328.077.024 tensores de parámetros cuantizados (no incluye los pesos BF16 no-MoE del repo base) |
| Parametros activos | 2,5B (top-16 de 160 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 v6 (int8 nativo con trellis, FLAG_A8_HADAMARD), 4,50 bpw medios en expertos enrutados (rango 3,0-6,0 bpw); pesos no-MoE en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors + shards propietarios `.tffp6` (27 shards MoE) y 228 tensores BF16 |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer decoder-only con mezcla de expertos: 28 capas, de las cuales L00 es densa y L01-L27 son MoE con 160 expertos enrutados y enrutamiento top-16 más un experto compartido. La dimensión oculta es H=2048 y la intermedia I=512, ambas múltiplos exactos de 128, lo que permite al codec TFP6 operar sin padding. La atención es GQA con puerta y el vocabulario es de 130.560 tokens. Los routers se conservan en FP32.

El proceso de cuantización de TensorFold combina una asignación de tasa por capa mediante un problema MCKP (multiple-choice knapsack problem) temperado sobre el Jacobiano de SwiGLU, con water-filling inverso a la SNR entre capas internas, y un calibrado sobre 1.048.576 tokens diversos (22 % multilingüe, 22 % código, 18 % matemáticas/CoT, 18 % chat/tool-calling, 20 % prosa FineWeb-Edu), deduplicados por SHA-256 y sin solapamiento con WikiText-2 ni con conjuntos de evaluación. La propagación de activaciones A8 es secuencial de L01 a L27 con LDLQ-H en dos etapas. Los 27 shards MoE están verificados con XXH64. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base MiniCPM5.
- Razonamiento multi-paso y cadenas de pensamiento (el calibrado incluye un 18 % de datos de matemáticas/CoT).
- Generación de código (etiqueta "coding" y 22 % de datos de código en el calibrado).
- Tool calling y function calling (18 % de datos de chat/tool-calling en el calibrado).
- Capacidades multilingües (22 % de datos multilingües en el calibrado; idiomas concretos no disponibles).
- Enrutamiento MoE eficiente: solo 2,5B parámetros activos por token, lo que reduce el coste de inferencia frente a un denso de 15B.
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con 10,43 GB de checkpoint cabe en una RTX 4090 (24 GB) o en una GPU de 12-16 GB, permitiendo desplegar un MoE de 15B en estaciones de trabajo sin servidor dedicado.
- Generación de código en pipelines de CI/CD: la etiqueta "coding" y el soporte de tool calling permiten integrarlo como agente de revisión o autocompletado en entornos con presupuesto de VRAM limitado.
- Atención al cliente automatizada: el modelo base soporta conversaciones multi-turno; el checkpoint cuantizado reduce el coste por instancia y permite escalar réplicas en GPUs pequeñas.
- Prototipado en Apple Silicon: el tamaño de 10,43 GB encaja en Macs de 16-24 GB de memoria unificada, útil para desarrollo y demos sin GPU dedicada.
- Razonamiento matemático y CoT en entornos educativos o de análisis: el calibrado incluye datos de matemáticas y cadena de pensamiento, y la degradación medida en PPL es mínima.
- Evaluación comparativa de cuantizaciones: al existir cinco variantes TFQ (2.00 a 4.50) con métricas KL y top-1 publicadas, sirve para estudiar el compromiso entre tamaño y fidelidad en modelos MoE.
- Despliegue en edge o estaciones con 16 GB de RAM/VRAM para tareas de generación de texto en lote con throughput moderado.

## Benchmarks y rendimiento

| Benchmark | Tokens evaluados | KL (gold vs cand) | Rev-KL | Top-1 | Top-5 | PPL (gold → cand) | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| WikiText-2 64×4K | 262.080 | 0,012565 | 0,012648 | 94,92 % | 99,960 % | 8,8518 → 8,8527 | +0,010 % |
| WikiText-2 16×2K | no disponible | 0,012991 | no disponible | 94,79 % | no disponible | no disponible | no disponible |
| 40×4K 5 dominios | no disponible | 0,006427 | no disponible | 96,89 % | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores miden fidelidad de la cuantización frente al modelo BF16, no capacidad absoluta.

## Requisitos de hardware

- VRAM estimada para inferencia: 10,43 GB de checkpoint; con overhead de contexto y KV cache, se recomienda al menos 12 GB para secuencias cortas y 16 GB para contextos largos.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), GPUs de 12-16 GB; A100/H100 sobredimensionadas para este checkpoint.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090) y en Macs de 16-24 GB de memoria unificada.
- Opciones de despliegue: el formato `.tffp6` es propietario de TensorFold; se requiere el runtime TFQ (repositorio github.com/ashhart/TFQ) para cargarlo. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño en disco | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-TFQ-4.50 | 15B totales / 2,5B activos | no disponible | 10,43 GB | Apache-2.0 | TFQ TFP6 v6 + BF16 |
| MiniCPM5-15B-A2.5B (BF16) | 15B totales / 2,5B activos | no disponible | 30,02 GB | Apache-2.0 | safetensors BF16 |
| MiniCPM5-15B-A2.5B-TFQ-4.00 | 15B totales / 2,5B activos | no disponible | 9,58 GB | Apache-2.0 | TFQ TFP6 v6 |
| MiniCPM5-15B-A2.5B-TFQ-3.00 | 15B totales / 2,5B activos | no disponible | 7,89 GB | Apache-2.0 | TFQ TFP6 v6 |

No se dispone de datos de rendimiento en tareas de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El formato `.tffp6` es propietario: sin el runtime TFQ no se puede cargar el checkpoint, lo que limita la portabilidad frente a GGUF o safetensors estándar.
- El repositorio safetensors reporta 1.328.077.024 parámetros, muy por debajo de los 15B del modelo base; los pesos no-MoE en BF16 deben obtenerse del repositorio original openbmb/MiniCPM5-15B-A2.5B.
- La cuantización introduce una degradación medible: KL de 0,012565 y top-1 del 94,92 % en WikiText-2, lo que implica un 5,08 % de discrepancias de token respecto al BF16.
- Los expertos enrutados operan a 3,0-6,0 bpw según la capa; las capas con menor tasa pueden degradar más en dominios no representados en el calibrado.
- No se documentan sesgos conocidos, idiomas soportados ni riesgo de alucinación específico en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base openbmb/MiniCPM5-15B-A2.5B.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción ni validación independiente.
- La fecha de creación (2026-12-07) es posterior a la fecha actual de referencia; conviene verificar la integridad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-4.50
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Variante TFQ 4.00: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-4.00
- Variante TFQ 3.00: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-3.00
- Variante TFQ 2.50: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-2.50
- Variante TFQ 2.00: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-2.00
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
