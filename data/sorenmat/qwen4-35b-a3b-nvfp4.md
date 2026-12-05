# sorenmat/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una versión cuantizada del modelo multimodal Qwen4-35B-A3B desarrollado por Qwen (Alibaba). La cuantización la ha producido RadixArk utilizando NVIDIA Model Optimizer, aplicando una receta NVFP4 W4A4 sobre los expertos enrutados y FP8 sobre el embedding PLE, mientras el resto de componentes se mantiene en precisión nativa. El checkpoint resultante reduce el peso de 113,6 GB a 46,9 GB, lo que facilita su despliegue en hardware Blackwell.

El modelo base es un transformer híbrido de atención dispersa con mezcla de expertos (MoE), nativamente multimodal (texto, imagen y vídeo) y con una ventana de contexto nativa de hasta 1.048.576 tokens. Cuenta con 35B parámetros totales y aproximadamente 3B activados por token, a los que se suman 20B de embedding n-gram PLE y 2B de la capa MTP. Esta ficha describe el checkpoint cuantizado: las capacidades, el entrenamiento y las limitaciones heredan del modelo original.

La relevancia de esta versión radica en que permite ejecutar un modelo multimodal de contexto largo y con razonamiento agéntico en dos GPUs Blackwell (GB300) con decodificación especulativa NEXTN activada de fábrica, manteniendo una precisión prácticamente idéntica al BF16 en las evaluaciones publicadas (GSM8K 98,5% frente a 99,0%; AIME 2025 idéntico con 88,33%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: atención lineal Gated DeltaNet + Qwen Sparse Attention, MoE disperso, multimodal nativo (`Qwen4MoeForConditionalGeneration`) |
| Parametros totales | 35B (más 20B de embedding n-gram PLE y 2B de MTP); 56.823.261.843 parámetros en safetensors |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados (group size 16, escalas de bloque FP8-E4M3); FP8-E4M3 en embedding PLE; resto en BF16/precisión nativa; KV cache sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 46,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea 40 capas de lenguaje organizadas en 10 bloques de la forma `3 × (Gated DeltaNet → MoE) + 1 × (Qwen Sparse Attention → MoE)`, es decir, 30 capas de atención lineal GDN y 10 de atención completa QSA. Cada capa MoE contiene 256 expertos enrutados (top-8) más 1 experto compartido. Incorpora hyper-conexiones residuales de 4 flujos con rango de cuello de botella 256, un embedding PLE n-gram de 128 shards (10 millones de bigramas/trigramas en la capa 2), un codificador visual de 27 bloques y una capa MTP/NextN nativa. El checkpoint cuantizado no ha sido entrenado ni afinado por RadixArk: hereda el entrenamiento del modelo Qwen original.

La cuantización se realizó con NVIDIA Model Optimizer v0.48.0 (commit `56e8d564...`). Los 30.720 tensores lineales de los expertos enrutados en las 40 capas MoE se cuantizaron a NVFP4 W4A4 con group size 16, escalas de bloque FP8-E4M3 y escalas de activación estáticas por tensor. El embedding PLE se cuantizó a FP8-E4M3 con escala escalar. Se mantuvieron 1.258 tensores en BF16 nativo byte a byte: atención (GDN y QSA, incluido el indexer), hyper-conexiones, expertos compartidos, routers, normas, embeddings de tokens, `lm_head`, codificador visual y los 31 tensores MTP/NextN. La calibración usó 512 muestras empaquetadas con zero-padding a longitud 2.048 del dataset `nvidia/Nemotron-Post-Training-Dataset-v3`, con `local_hessian` y propagación QDQ por capas. La capa MTP en BF16 permite decodificación especulativa NEXTN sin configuración adicional.

## Capacidades

- Generación de texto y razonamiento de varios pasos, con modo de pensamiento (thinking mode) configurable mediante `reasoning_effort`.
- Entrada multimodal: texto, imagen y vídeo; salida exclusivamente de texto.
- Capacidad de código y tareas de terminal, validada en Terminal-Bench 2.1 con agentes tipo mini-swe-agent.
- Matemáticas y razonamiento cuantitativo (evaluado en GSM8K y AIME 2025).
- Soporte de tool calling y function calling, con parser dedicado `qwen4` en SGLang.
- Flujos agénticos y razonamiento multi-paso sobre contexto largo (hasta 1M tokens).
- Decodificación especulativa NEXTN nativa (3 pasos, top-k 1, 4 tokens draft).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes de código autónomos: el modelo puede operar en terminales y entornos de desarrollo dentro de pipelines agénticos, como demuestra su evaluación en Terminal-Bench 2.1 con mini-swe-agent, aprovechando el tool calling nativo y el parser `qwen4` de SGLang.
- Análisis de documentos largos con imágenes: gracias a la ventana de 1M tokens y a la entrada de imagen, puede procesar informes extensos, contratos o expedientes con figuras intercaladas en una sola pasada sin trocear el contexto.
- Asistencia técnica multi-turno: la atención lineal GDN reduce el coste por token en contextos largos, lo que hace viable mantener conversaciones prolongadas con historial extenso en producción.
- Razonamiento matemático y financiero: los resultados en AIME 2025 (88,33%) y GSM8K (98,5%) lo sitúan como opción para verificación de cálculos, resolución de problemas y generación de informes cuantitativos con modo de pensamiento.
- Procesamiento de vídeo para moderación o descripción: el codificador visual de 27 bloques permite describir y analizar contenido audiovisual, útil en pipelines de etiquetado o revisión de contenido.
- Despliegue en infraestructura Blackwell: al ocupar 46,9 GB y ejecutarse en 2× GB300 con TP=2, encaja en entornos con GPUs de última generación que buscan maximizar densidad de modelos por nodo.
- Extracción de información estructurada con function calling: integrable en backends que necesiten invocar APIs de forma fiable, con parsers dedicados para tool calls y razonamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor del checkpoint, ejecutados en 2× NVIDIA GB300 con SGLang (TP=2, NEXTN 3/1/4), comparados con la referencia BF16:

| Benchmark | Protocolo | NVFP4 | BF16 |
|---|---|---:|---:|
| GSM8K | 200 ejemplos, thinking mode, max_tokens=16384, temperature=0.0 | 98,5% (197/200) | 99,0% (198/200) |
| AIME 2025 | 30 problemas × 2 rollouts, thinking mode, max_tokens=32768, temperature=0.6 | 88,33% (53/60) | 88,33% (53/60) |
| Terminal-Bench 2.1 | 89 tareas, mini-swe-agent 2.4.6, pass@1, max_tokens=131072, temperature=1.0, top_p=0.95, top_k=20, reasoning_effort=high | no disponible | no disponible |

El resultado de Terminal-Bench 2.1 figura en la model card pero sin puntuación numérica en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 46,9 GB en safetensors; para inferencia se necesita al menos esa cifra más overhead de KV cache y activaciones. Con contexto de 1M tokens, el KV cache (no cuantizado) puede crecer de forma significativa.
- GPU recomendadas: NVIDIA Blackwell. El checkpoint se produjo y validó en GB300; la configuración de referencia usa 2 GPUs con tensor parallelism 2.
- Compatibilidad con consumer GPU: no disponible en la información proporcionada; el soporte declarado se limita a Blackwell.
- Motores de despliegue: SGLang es el único motor soportado explícitamente, con flags para `qsa-indexer-dtype fp8_e4m3`, backends FlashInfer para prefill y decode de atención lineal, `mamba-ssm-dtype bfloat16` y decodificación especulativa NEXTN.
- Latencia y throughput: no disponibles en la información proporcionada.
- Sistema operativo: Linux.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 35B totales, ~3B activos | 1.048.576 | Apache 2.0 | safetensors NVFP4, SGLang en Blackwell | Cuantizado, 46,9 GB |
| Qwen4-35B-A3B (BF16) | 35B totales, ~3B activos | 1.048.576 | Apache 2.0 | safetensors BF16, 113,6 GB | Modelo base sin cuantizar |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El checkpoint solo ha sido validado en NVIDIA Blackwell (GB300) con SGLang; no hay garantía de funcionamiento en otras arquitecturas ni motores como llama.cpp, Ollama o TGI.
- El KV cache no está cuantizado, por lo que el consumo de memoria crece con la longitud de contexto y puede ser prohibitivo en contextos cercanos a 1M tokens.
- La cuantización NVFP4 puede degradar ligeramente la precisión respecto al BF16 en tareas no evaluadas; los benchmarks publicados cubren solo GSM8K, AIME 2025 y Terminal-Bench 2.1.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de sesgo o robustez para este checkpoint.
- Idiomas soportados no declarados en la información disponible; conviene validar el rendimiento en castellano antes de usarlo en producción.
- La model card indica que RadixArk no es propietario del modelo original; las limitaciones, sesgos y términos completos deben consultarse en la model card de Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de los datasets de calibración utilizados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; es un checkpoint reciente sin validación independiente de la comunidad.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/sorenmat/Qwen4-35B-A3B-NVFP4
- Repositorio original de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- SGLang: https://github.com/sgl-project/sglang
- Cookbook de Qwen4 en SGLang: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4
- Dataset de calibración: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
