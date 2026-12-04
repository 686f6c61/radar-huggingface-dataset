# Praha-Labs/Loom-MOE-2B-Stage2

## Resumen

Loom-MOE-2B-Stage2 es un checkpoint intermedio de investigación de la serie Loom-MOE-2B, desarrollada por Praha-Labs. Se trata de una conversión de mezcla de expertos dispersa (MoE) del modelo denso Qwen3.5-2B-Base, en la que las capas FFN densas se han sustituido por capas MoE con 32 expertos enrutados y un experto compartido. El modelo conserva el decodificador híbrido de Qwen3.5, que combina capas de atención lineal Gated-DeltaNet con capas de atención completa en una proporción de 3:1.

Este checkpoint corresponde a la etapa 2 del proyecto: un preentrenamiento general de 15.000 millones de tokens sobre la arquitectura MoE ya convertida, con annealing de la tasa de aprendizaje. Es el punto de partida desde el que se ejecutó la etapa 3. No es un modelo para producción, sino una pieza reproducible de un experimento de conversión denso-a-MoE documentado públicamente.

Su relevancia es metodológica: demuestra un flujo completo de conversión (clustering de neuronas por patrón de activación, crecimiento de expertos por copias, ajuste del router por regresión ridge) y publica los resultados frente al modelo denso original, mostrando el coste en calidad de este tipo de transformaciones en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated-DeltaNet / atención completa (3:1) con capas MoE dispersas |
| Parametros totales | ~2,8B (texto) |
| Parametros activos | ~0,78B no-embedding por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (checkpoint en bf16; no se publican versiones cuantizadas) |
| Idiomas soportados | en (inglés; datos con sesgo mayoritario en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, `torch.save` con claves `state_dict`, `route_scale`, `args`); no cargable directamente con transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B-Base, un decodificador de texto con 24 capas, tamaño oculto 2048, dimensión de cabeza 256, 8 cabezas de atención y 2 cabezas KV, vocabulario de 248.320 tokens con embeddings atados y contexto de 262.144 tokens. La conversión a MoE afecta a las capas 2 a 21 (20 capas), mientras que las capas 0-1 y 22-23 permanecen densas (configuración "dl2"). Cada capa MoE tiene 32 expertos enrutados de dimensión 384 con top-4, más un experto compartido de dimensión 768. El enrutamiento es dropless, con router en FP32, gating sigmoide con normalización top-k, balanceo por sesgo aux-loss-free y escala de salida enrutada de 4,0.

La conversión sigue un enfoque tipo CMoE: las neuronas de las FFN densas se agrupan en clústeres equilibrados según su patrón de activación, los expertos se crean por copias simples y el router se ajusta mediante regresión ridge. El entrenamiento de la etapa 2 se inicializó desde Loom-MOE-2B-Init y consumió 15.000 millones de tokens en una única GPU B200 a aproximadamente 95.000 tokens por segundo, con AdamW, LR pico de 1,2e-4, 40 pasos de warmup y schedule WSD con el 14% final (2.100 millones de tokens) como decaimiento. Se descartó la destilación de conocimiento tras una prueba de 1.000 millones de tokens sin ganancia. La mezcla de datos incluye Ultra-FineWeb (28,7%), FineWeb-Edu (14,3%), Ultra-FineWeb-L3 (12,4%), commitpack (12,4%), opc-fineweb-code-corpus (9,6%), FineMath-4+ (7,1%), FineWeb-2 multilingüe (5,7%), FinePhrase (3,8%), MegaMath-web (3,4%) y Nemotron-Math-v2 AoPS (2,5%), con decontaminación por 13-gramas contra benchmarks y deduplicación MinHash.

## Capacidades

- Generación de texto en inglés con arquitectura MoE dispersa.
- Razonamiento básico y matemáticas elementales, aunque claramente por debajo del modelo denso de partida.
- Generación de código, con presencia de commitpack y corpus de código en el entrenamiento.
- Soporte de contexto largo de hasta 262.144 tokens gracias a la arquitectura heredada de Qwen3.5.
- Capacidades multilingües limitadas: solo el 5,7% de los datos es multilingüe y la model card declara únicamente inglés.
- Tool calling / function calling: no fiable; la model card indica sobre-rechazo (no-call) en BFCL.
- Sin modo thinking, sin visión (el codificador visual de Qwen3.5 no está incluido), sin audio.
- Sin ajuste de seguridad ni alineación (no hay RLHF/DPO).

## Casos de uso

- Investigación sobre conversión denso-a-MoE: sirve como checkpoint de referencia reproducible para estudiar el impacto de la transformación en la calidad del modelo, comparando directamente con Qwen3.5-2B-Base.
- Reproducción de experimentos de preentrenamiento: al publicarse código, logs y configuración, permite replicar la etapa 2 con el mismo schedule WSD y mezcla de datos.
- Estudio de enrutamiento de expertos: el checkpoint permite analizar patrones de activación de los 32 expertos por capa y validar el balanceo por sesgo aux-loss-free.
- Base para la etapa 3: es el punto de partida documentado de Loom-MOE-2B-Stage3-PreDecay y Loom-MOE-2B-Stage3, útil para quien quiera continuar el pipeline.
- Experimentos académicos de eficiencia: con ~0,78B parámetros activos por token frente a ~2,8B totales, permite medir el ahorro computacional de la dispersión en un modelo pequeño.
- Evaluación de harness propios: útil para contrastar metodologías de evaluación internas (cloze vs. letter en MMLU) contra el modelo denso original.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjuntos de test completos, bf16). Los números del modelo denso se obtuvieron en una suite rápida limitada a ≤500 ítems por tarea (GSM8K con 100), por lo que diferencias de 1-2 puntos están dentro del ruido de muestreo.

| Benchmark | Qwen3.5-2B denso | Loom-MOE-2B-Stage2 |
|---|---|---|
| MMLU (cloze) | 44,2 | 35,4 |
| MMLU (letter) | 55,7 | 38,1 |
| ARC-Easy | 70,8 | 66,5 |
| ARC-Challenge | 45,2 | 39,6 |
| HellaSwag | 59,2 | 58,5 |
| PIQA | 77,0 | 73,5 |
| Winogrande | 66,2 | 59,7 |
| GSM8K | 67,0 | 17,4 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5,5-6 GB para los pesos (~2,8B parámetros), más overhead de activaciones y caché KV para contexto largo.
- El contexto de 262.144 tokens exige gestión eficiente de caché KV; con contexto completo la memoria crece de forma significativa incluso con solo 2 cabezas KV.
- GPU recomendadas: cualquier GPU con ≥8 GB para contexto corto en bf16 (RTX 3070/4060 Ti, RTX 4090); A100/H100 para contexto largo o experimentación a gran escala.
- Cabe en GPU de consumo: sí, en bf16 en GPUs de 8 GB o más para secuencias cortas; no se publican versiones GGUF ni cuantizadas.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa. Requiere cargar el checkpoint con el código del repositorio (https://github.com/Pranavharshans/Loom-MOE) usando `moe_model.py` y `train.py`; no es un modelo cargable con transformers.
- Latencia y throughput: no disponible para inferencia; el dato de entrenamiento es de ~95.000 tok/s en una B200.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Loom-MOE-2B-Stage2 | ~2,8B | ~0,78B | 262.144 | Apache-2.0 | PyTorch `.pt` (custom) | HF + repo GitHub |
| Qwen3.5-2B-Base (denso) | ~2B | ~2B | 262.144 | Apache-2.0 | safetensors (transformers) | HF |
| Loom-MOE-2B-Stage3 | ~2,8B | ~0,78B | 262.144 | Apache-2.0 | PyTorch `.pt` (custom) | HF + repo GitHub |

Frente al denso Qwen3.5-2B, Loom-MOE-2B-Stage2 reduce parámetros activos por token pero pierde calidad de forma notable en conocimiento (MMLU) y matemáticas (GSM8K). Frente a Loom-MOE-2B-Stage3, este checkpoint es una etapa intermedia previa al annealing final, por lo que se espera un rendimiento inferior al de la versión final de la serie.

## Limitaciones y advertencias

- Checkpoint de investigación, no de producción: conocimiento y matemáticas claramente por debajo del denso Qwen3.5-2B (GSM8K cae de 67,0 a 17,4).
- Entrenado solo con texto y con datos mayoritariamente en inglés; el codificador visual de Qwen3.5 no está incluido.
- Sin ajuste de seguridad ni alineación: puede generar texto incorrecto, sesgado o inseguro.
- Tool calling no fiable: sobre-rechazo (no-call) en BFCL.
- No es cargable con transformers: requiere el código del repositorio para construir el modelo y cargar el `state_dict`.
- Evaluaciones del harness propio del proyecto, no verificadas por leaderboards.
- Licencia Apache-2.0, pero los datos de entrenamiento tienen sus propias licencias (ODC-BY, CC-BY-4.0, MIT, Apache-2.0, OpenMDW-1.1) y varios contienen texto generado por otros modelos abiertos; conviene revisar los términos upstream antes de uso comercial.
- Sin versiones cuantizadas publicadas; el despliegue eficiente en GPUs de consumo queda por resolver.

## Enlaces

- Hugging Face: https://huggingface.co/Praha-Labs/Loom-MOE-2B-Stage2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Repositorio de código, logs y project log: https://github.com/Pranavharshans/Loom-MOE
