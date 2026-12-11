# SlayerLab/Slayer1B-1.10-Instruct-SFT-mix-v3

## Resumen

Slayer1B-1.10-Instruct-SFT-mix-v3 es un ajuste fino supervisado (SFT) de parámetros completos sobre el checkpoint Slayer1B 1.10 (step-21450) de 1.073.912.851 parámetros, desarrollado por SlayerLab. Se trata de un lanzamiento de investigación experimental que entrena al modelo base en seguimiento de instrucciones, matemáticas, llamada a herramientas (tool calling) y conversación en polaco e inglés, empleando 91.525 conversaciones públicas que suman 46,1 millones de tokens supervisados del asistente. Es la cuarta iteración de una serie de experimentos SFT (mix_v0 a mix_v3).

El modelo emplea una arquitectura transformer de 20 capas con dimensión de embeddings de 2048, 16 cabezas de atención, activación SwiGLU, normalización RMSNorm, RoPE con theta 5e5, QK-norm, value residual y embeddings atados (tied embeddings). La longitud de contexto es de 4096 tokens y utiliza un tokenizador propio denominado Slayer v6 con 32.768 tokens. No se trata de una arquitectura nativa de `transformers`, sino que requiere el código de modelo incluido en el repositorio para su carga.

Su relevancia es limitada y de carácter puramente investigador: el propio autor advierte que no es el asistente recomendado de SlayerLab, que rinde peor que Slayer1B-1.10-Instruct-30.11 en IFEval (22,0 frente a 32,7) y GSM8K (8,3 frente a 11,9), y que solo mejora en la decisión de invocar una herramienta. Además, no está ajustado en seguridad y el 23 % de las respuestas en IFEval caen en bucles de repetición bajo decodificación voraz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (20 capas, d=2048, 16 cabezas, SwiGLU, RMSNorm, RoPE θ=5e5, QK-norm, value residual, tied embeddings) |
| Parámetros totales | 1.073.912.851 (1,07B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, bfloat16, `head.weight` atado a `tok.weight`); requiere código propio (`train_gpt_ref_r23.py`, `model_io.py`, `chatfmt.py`) |
| Tokenizador | Slayer v6 (32.768 tokens) |
| Checkpoint base | SlayerLab/Slayer1B-1.10-checkpoints @ 0d58660f, step-21450 |
| Formato de chat | ChatML + Hermes-style (`<tools>`, `<tool_call>`, `<tool_response>`) |
| Tamaño del repo | 2,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 20 capas con dimensión de 2048 y 16 cabezas de atención, que incorpora SwiGLU en las capas feed-forward, RMSNorm, RoPE con theta 5e5, QK-norm, value residual y embeddings atados entre la cabeza de salida y el embedding de tokens. El entrenamiento se realizó con un ajuste fino de parámetros completos (full-parameter fine-tune) usando el entrenador nativo incluido en el repositorio (`slayer/train.py`), con pérdida de entropía cruzada calculada únicamente sobre los tokens del asistente, sin empaquetado (no packing) y con microbatches agrupados por longitud que garantizan al menos un ejemplo de herramienta por microbatch.

Los hiperparámetros principales fueron: 1,0 época y 1352 pasos de optimizador, 79,6 millones de tokens totales de los cuales 46,1 millones son supervisados, batch efectivo de `mb_tokens=8192` con `accum=8` (65.536 tokens con padding por paso), tasa de aprendizaje 5e-5 con schedule WSD (5 % de warmup, 25 % de decaimiento lineal hasta 0,0), optimizador AdamW con betas (0,9, 0,95), weight decay 0,01 y grad clip 1,0. El entrenamiento se ejecutó en una única NVIDIA A100 PCIe de 40 GB durante aproximadamente 2 horas y 35 minutos. La pérdida de validación evolucionó de 1,009 a 0,547 en `val_tool_loss` y de 1,686 a 1,403 en `val_chat_loss`.

En cuanto a los datos, la mezcla `mix_v3` emplea exclusivamente fuentes públicas, sin filas de licencia no comercial, sin salidas de modelos cerrados (Claude, Gemini, modelos de la API de OpenAI) y sin salidas de Llama. Los modelos profesores que aparecen son Qwen3-8B, Qwen3-32B, Qwen3-235B, GPT-OSS-120B, DeepSeek V4.1 Flash, Bielik y modelos Mistral (a través de `polskie-sprawy`). El 12 % de las filas de chat incluyen una lista de herramientas declarada cuyo objetivo permanece como respuesta en texto plano, lo que enseña al modelo a abstenerse de invocar herramientas cuando no procede. Respecto a `mix_v2`, se sustituyeron las soluciones de Llama-3.1-405B por soluciones de Qwen3-8B para MATH train, una muestra de AQuA-RAT y la mitad de GSM8K train, conservando solo las soluciones cuyo resultado final coincide con la clave del dataset. La otra mitad de GSM8K train se transformó en llamadas reales a la herramienta `calculator`, convirtiendo cada anotación `<<48/4=12>>` en una llamada resuelta por una calculadora exacta. También se amplió el seguimiento de instrucciones con las 26.874 indicaciones únicas de la parte cacheada de Nemotron IF v3 (frente a 16.000) y se añadieron las indicaciones de IFEval a la descontaminación por coincidencia exacta.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y polaco, con formato ChatML.
- Seguimiento de instrucciones (instruction following) entrenado sobre Nemotron IF v3 y otros conjuntos.
- Razonamiento matemático con formato de respuesta terminado en la línea `#### <answer>`.
- Llamada a herramientas (tool calling) en formato Hermes-style con `<tools>`, `<tool_call>` y `<tool_response>`.
- Uso de una herramienta `calculator` declarada con esquema `{"expression": "..."}` que devuelve `{"expression": "...", "result": ...}` para pasos aritméticos.
- Abstención de invocación de herramientas: el 12 % de las filas de chat incluyen herramientas declaradas con objetivo en texto plano, enseñando al modelo cuándo no llamar.
- Conversación bilingüe pl/en, con inglés dominante (88 % de los objetivos supervisados son en inglés).
- No dispone de modo de razonamiento explícito, visión, audio ni otras modalidades.

## Casos de uso

- Investigación sobre SFT y mezclas de datos: el modelo y su dataset (`SlayerLab/slayer1b-sft-mix-v3`) están publicados y documentados, lo que permite reproducir el efecto de cambiar profesores (Qwen3-8B frente a Llama-3.1-405B) o de convertir anotaciones matemáticas en llamadas a calculadora, comparando contra `mix_v2`.
- Estudio de la decisión de invocar herramientas: al estar entrenado explícitamente para abstenerse cuando hay herramientas declaradas pero no se requieren, sirve como banco de pruebas para evaluar la precisión de selección de herramienta en modelos pequeños.
- Experimentos de tool calling con calculadora: útil para medir si un modelo de 1,07B puede delegar pasos aritméticos en una herramienta externa y componer la respuesta final, en lugar de calcular internamente.
- Evaluación de bucles de repetición: dado que el 23 % de las respuestas en IFEval entran en bucle bajo decodificación voraz, el modelo es un caso de estudio para técnicas de mitigación (penalización de repetición, muestreo, detención temprana).
- Prototipado de asistentes en polaco con recursos limitados: con 1,07B parámetros y pesos en bfloat16 (aproximadamente 2,1 GB), permite experimentar con conversación en polaco en una sola GPU, asumiendo que el rendimiento en polaco es inferior al de inglés.
- Comparación de checkpoints de la familia Slayer1B: sirve para contrastar `mix_v3` frente a `Instruct-30.11` e `Instruct-08.12` en paneles de evaluación propios, especialmente en IFEval y GSM8K.
- Docencia y reproducción de pipelines SFT: el repositorio incluye entrenador nativo, utilidades de E/S de modelo y formato de chat, lo que facilita usarlo como ejemplo didáctico de ajuste fino supervisado con pérdida solo en tokens del asistente.

## Benchmarks y rendimiento

Los únicos datos comparativos publicados en la información disponible son los del aviso del autor frente a Slayer1B-1.10-Instruct-30.11:

| Benchmark | Slayer1B-1.10-Instruct-SFT-mix-v3 | Slayer1B-1.10-Instruct-30.11 |
|---|---|---|
| IFEval | 22,0 | 32,7 |
| GSM8K | 8,3 | 11,9 |
| Decisión de invocar herramienta | Mejor que Instruct-30.11 (sin cifra publicada) | Peor que mix_v3 (sin cifra publicada) |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible. El modelo `Slayer1B-1.10-Instruct-08.12` no fue medido con este panel.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,1 GB solo para pesos, más memoria para activaciones y caché KV; en la práctica, unos 3-4 GB para contexto de 4096 tokens.
- GPU recomendadas: el entrenamiento se realizó en 1× NVIDIA A100 PCIe de 40 GB, pero la inferencia cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 4070), siempre que se use el código de carga incluido en el repositorio.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es una arquitectura nativa de `transformers`. La carga se realiza con `train_gpt_ref_r23.py`, `model_io.py` y `chatfmt.py`, y la generación con la función `generate` del propio repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Slayer1B-1.10-Instruct-SFT-mix-v3 | 1,07B | 4096 | 22,0 | 8,3 | Apache-2.0 | Hugging Face (código propio) |
| Slayer1B-1.10-Instruct-30.11 | 1,07B | No disponible | 32,7 | 11,9 | No disponible en la información | Hugging Face |
| Slayer1B-1.10-Instruct-08.12 | 1,07B | No disponible | No medido con este panel | No medido con este panel | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks de otras familias de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Lanzamiento experimental de investigación: el autor indica explícitamente que no es el asistente recomendado de SlayerLab y que no debe desplegarse ante usuarios finales.
- Rendimiento inferior a Slayer1B-1.10-Instruct-30.11 en IFEval (22,0 frente a 32,7) y GSM8K (8,3 frente a 11,9); solo mejora en la decisión de invocar herramienta.
- No está ajustado en seguridad (not safety-tuned), por lo que puede producir contenido inapropiado o dañino.
- El 23 % de las respuestas en IFEval caen en bucles de repetición bajo decodificación voraz, lo que exige estrategias de mitigación en producción.
- Los objetivos supervisados son un 88 % en inglés, por lo que el chat en polaco es más débil que en inglés.
- No es una arquitectura nativa de `transformers`: requiere el código del repositorio para cargar y generar, y no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Contexto limitado a 4096 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- Riesgo de alucinación inherente a un modelo de 1,07B, agravado en matemáticas y en tool calling fuera de distribución.
- Licencia Apache-2.0 permite uso comercial, pero las advertencias del autor desaconsejan el despliegue en producción ante usuarios finales.
- La pérdida de validación no es comparable con la de `mix_v2` porque el conjunto de validación es el split de `mix_v3`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Slayer1B-1.10-Instruct-SFT-mix-v3
- Modelo base: https://huggingface.co/SlayerLab/Slayer1B-1.10
- Dataset de entrenamiento: https://huggingface.co/datasets/SlayerLab/slayer1b-sft-mix-v3
- Asistente recomendado de la familia: https://huggingface.co/SlayerLab/Slayer1B-1.10-Instruct-30.11
- Otro checkpoint de la familia: https://huggingface.co/SlayerLab/Slayer1B-1.10-Instruct-08.12
- Profesor matemático citado: https://huggingface.co/Qwen/Qwen3-8B
- Checkpoints del modelo base: `SlayerLab/Slayer1B-1.10-checkpoints` (referencia @ 0d58660f, step-21450)
