# SLM-Records/DedeProGames__Wisp-15M

## Resumen

Wisp-15M es un modelo de lenguaje de 15,5 millones de parámetros desarrollado por SLM-Records (publicado bajo el identificador DedeProGames__Wisp-15M en Hugging Face) y entrenado desde cero sobre 3.000 millones de tokens de texto web en inglés, código y matemáticas. Emplea una arquitectura LLaMA estándar de tipo decoder-only, por lo que se carga directamente con `LlamaForCausalLM` de `transformers` sin código personalizado. Forma parte de la familia Wisp, junto a Wisp-5M y un Wisp-60M planificado, todos ellos con el mismo tokenizador y el mismo orden de datos para permitir comparaciones directas entre tamaños.

El modelo es una base preentrenada, sin ajuste por instrucciones (no instruction-tuned). Su utilidad principal no es la precisión factual, que el propio autor advierte que no debe esperarse, sino servir como herramienta de investigación y docencia, como borrador para decodificación especulativa, para experimentos en dispositivo y como punto de partida para fine-tuning. Su contexto es de 2048 tokens y su licencia Apache 2.0, lo que facilita su reutilización sin restricciones comerciales.

Su relevancia actual radica en el coste de entrenamiento declarado: aproximadamente 5 dólares en Hugging Face Jobs sobre una única NVIDIA L4 durante 373 minutos, con un optimizador Muon combinado con AdamW. Es un ejemplo reproducible de entrenamiento de un modelo pequeño con técnicas modernas y de diseño deep-and-thin inspirado en MobileLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaMA-style decoder-only (pre-norm RMSNorm, RoPE con theta=10.000, SwiGLU MLP, grouped-query attention, sin sesgos, embeddings de entrada/salida atados) |
| Parametros totales | 15,531,840 (12,9M no-embedding) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones específicas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Detalles adicionales de arquitectura: hidden size de 320, 12 capas, 10 cabezas de atención, 2 KV heads y FFN de 864. Tokenizador BPE byte-level de 8.192 tokens, con dígitos separados individualmente y `<|endoftext|>` como BOS/EOS y separador de documentos. Compresión aproximada de 3,8 caracteres/token en texto web inglés y 3,0 en código.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura LLaMA decoder-only con formas deep-and-thin (siguiendo MobileLLM), que según el autor funcionan mejor que las formas wide-and-shallow a esta escala. Usa normalized pre-RMSNorm, embeddings posicionales rotatorios, MLP SwiGLU, atención de consultas agrupadas (GQA) con 2 KV heads y embeddings de entrada y salida atados. No tiene sesgos en las proyecciones.

El entrenamiento consumió 3.000 millones de tokens en 11.444 pasos de 262.144 tokens cada uno, con secuencia de 2048 tokens. El optimizador fue Muon para matrices ocultas (actualización Moonlight RMS-matched) combinado con AdamW para embeddings y normas, con un LR pico de 0,007 y weight decay de 0,1. El esquema de tasa de aprendizaje fue Warmup-Stable-Decay (1 % de warmup y decaimiento lineal durante el último 20 %). Se usó precisión mixta (bf16/fp16 con pesos maestros fp32) y `torch.compile`, sobre 1× NVIDIA L4 durante 373 minutos.

La mezcla de datos procede de un pool de 8.000 millones de tokens pretokenizado y mezclado una sola vez en ventanas de 2048 tokens: FineWeb-Edu (45 %, muestra sample-100BT), DCLM-Baseline (35 %, global-shard_01), The Stack v3 (12 %, 40 lenguajes populares, sin ficheros de vendor, <=64 KB) y FineMath (8 %, finemath-4plus). No se documenta RLHF ni DPO; es un modelo base preentrenado.

## Capacidades

- Generación de texto en inglés a partir de contexto (modelo base, no ajustado a instrucciones).
- Continuación de documentos y texto libre con `LlamaForCausalLM`.
- Generación de código y completado de fragmentos de Python y otros lenguajes presentes en The Stack v3.
- Razonamiento aritmético básico favorecido por la separación de dígitos del tokenizador.
- Expresiones matemáticas simples a partir de FineMath.
- Capacidad de borrador para decodificación especulativa.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo thinking, visión ni audio.
- Multilingüe limitado: únicamente inglés.

## Casos de uso

- Docencia e investigación en entrenamiento de LLM: permite reproducir pipelines completos de pretokenización, entrenamiento con Muon y evaluación sobre lm-evaluation-harness a coste mínimo (aprox. 5 USD), útil para universidades y cursos.
- Decodificación especulativa: el modelo puede actuar como draft de un modelo mayor en pipelines de inferencia que exijan aceleración, dado su tamaño reducido y su alineamiento con el tokenizador de la familia Wisp.
- Experimentos en dispositivo y edge: con 15,5M de parámetros cabe en CPU, móviles y microcontroladores, permitiendo pruebas de generación local sin GPU.
- Generación de código asistida muy ligera: completado de snippets en entornos restringidos mediante integración con librerías Python; no apto para producción sin fine-tuning previo.
- Fine-tuning como base experimental: sirve como punto de partida para investigaciones de ajuste supervisado (SFT) o DPO donde se requiera un coste computacional bajo.
- Investigación de alineamiento y calibración de métricas: la comparación directa con Wisp-5M y Wisp-60M permite estudiar leyes de escala con datos y orden compartidos.
- Prototipado rápido de pipelines de Hugging Face: su compatibilidad con text-generation-inference y endpoints permite validar integraciones sin coste de inferencia relevante.

## Benchmarks y rendimiento

Evaluación zero-shot con lm-evaluation-harness, con Pythia-70M como referencia publicada por EleutherAI:

| Tarea | Wisp-15M | Pythia-70M | Random |
|---|---|---|---|
| HellaSwag | 28,0 | — | 25,0 |
| ARC-Easy | 35,9 | 35,0 | 25,0 |
| ARC-Challenge | 22,0 | 22,1 | 25,0 |
| PIQA | 57,5 | 59,1 | 50,0 |
| WinoGrande | 51,1 | 52,8 | 50,0 |
| OpenBookQA | 26,2 | — | 25,0 |
| SciQ | 63,0 | 55,2 | 25,0 |
| LAMBADA | 21,3 | 18,5 | 0,0 |
| LAMBADA ppl | 112,7 | 142,4 | — |

Entropía cruzada en held-out (nats/token, menor es mejor):

| FineWeb-Edu | DCLM | Stack v3 | FineMath | Media |
|---|---|---|---|---|
| 2,914 | 3,167 | 1,461 | 2,275 | 2,454 |

La media ponderada por la mezcla de entrenamiento (45/35/12/8) es de 2,777. El código presenta una pérdida mucho menor al ser más predecible que la prosa.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en fp16/bf16 (15,5M de parámetros ≈ 31 MB de pesos en bf16, más overhead de activaciones y KV cache para 2048 tokens).
- GPU recomendada: cualquier GPU moderna; en CPU es viable con latencias aceptables.
- Cabe absolutamente en cualquier consumer GPU, incluida GTX 1050, RTX 2060, RTX 3050, RTX 4090; incluso en Raspberry Pi y móviles.
- Opciones de despliegue: transformers directamente, text-generation-inference, endpoints compatibles de Hugging Face, y conversión a GGUF/llama.cpp factible (no publicada en el repositorio).
- Latencia y throughput: no disponibles datos oficiales; por tamaño se espera inferencia en milisegundos por token en GPU y decenas de ms por token en CPU.
- Hardware de entrenamiento documentado: 1× NVIDIA L4, 373 minutos, aprox. 5 USD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wisp-15M | 15,5M | 2048 | 3B | Apache 2.0 | Hugging Face |
| Wisp-5M | 5,1M | 2048 | 3B | no disponible en esta ficha | Hugging Face (DedeProGames/Wisp-5M) |
| Wisp-60M (planificado) | 60,6M | 2048 | no disponible | no disponible | no disponible |
| Pythia-70M | 70M | 2048 | 300B (Pile) | Apache 2.0 | Hugging Face (EleutherAI) |

Wisp-15M tiene un volumen de entrenamiento sustancialmente menor que Pythia-70M (3B frente a 300B tokens), pero iguala o supera a Pythia-70M en varias tareas zero-shot a pesar de tener 4,5x menos parámetros (SciQ 63,0 vs 55,2; LAMBADA ppl 112,7 vs 142,4). En otras (PIQA, WinoGrande, ARC-Challenge) es ligeramente inferior.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones; no responde a instrucciones y no debe usarse como asistente.
- El autor advierte explícitamente de baja precisión factual: las generaciones pueden contener afirmaciones absurdas o contradictorias.
- Riesgo alto de alucinación dado el tamaño y los 3B tokens de entrenamiento.
- Contexto limitado a 2048 tokens, insuficiente para tareas con documentos largos.
- Únicamente inglés; cualquier prompt en otro idioma producirá salidas degradadas.
- No soporta tool calling, agentes, visión ni audio; no hay modo thinking.
- Vocabulario de 8.192 tokens: tokenización menos eficiente en inglés (3,8 car/token) y código (3,0 car/token) que modelos con vocabularios mayores.
- Aunque la licencia Apache 2.0 permite uso comercial, la calidad del modelo lo desaconseja en producción sin fine-tuning y validación.
- No se han publicado cuantizaciones GGUF o AWQ en el repositorio, aunque la conversión es viable.
- Al ser un modelo publicado recientemente (2026-12-31) y con 0 descargas y 0 likes, la comunidad no ha validado su comportamiento en entornos reales.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/DedeProGames__Wisp-15M
- Modelo relacionado Wisp-5M: https://huggingface.co/DedeProGames/Wisp-5M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM-Baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset The Stack v3: https://huggingface.co/datasets/HuggingFaceCode/stack-v3-train
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
