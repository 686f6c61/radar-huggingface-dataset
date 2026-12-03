# TreeLoys/microRL-20M-TinyStories

## Resumen

microRL-20M-TinyStories es un modelo de lenguaje decoder-only de 19,58 millones de parámetros entrenado desde cero por el desarrollador independiente TreeLoys. Su propósito no es competir en capacidades generales, sino servir como banco de pruebas (testbed) ligero y reproducible para experimentos de aprendizaje por refuerzo sobre modelos de lenguaje. Está entrenado exclusivamente sobre el corpus TinyStories V2 (curado con GPT-4), por lo que genera narrativas infantiles simples en inglés.

La relevancia técnica del modelo reside en su extrema accesibilidad: se entrenó en aproximadamente 93 minutos sobre una única GPU de consumo de 2017 (NVIDIA P106-100, 6 GB, arquitectura Pascal) con un bucle de PyTorch plano, sin frameworks de entrenamiento distribuido. Emplea una arquitectura estilo Llama (RoPE, SwiGLU, RMSNorm, pre-norm) con 18 capas, dimensión oculta 256, 8 cabezas de atención y una longitud de contexto de 512 tokens, junto con un tokenizador BPE byte-level propio de 20 000 entradas.

El checkpoint publicado corresponde a 3000 pasos de optimizador, tras haber visto 49,15 millones de tokens (aproximadamente 0,09 épocas del corpus de 531 millones de tokens). El autor indica explícitamente que la pérdida seguía descendiendo al detener el entrenamiento, de modo que el modelo está infraentrenado de forma deliberada y debe interpretarse como punto de partida para fine-tuning con RL, no como modelo final.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parámetros totales | 19 580 160 (19,58 M); 14,46 M sin embeddings |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente fp16/fp32) |
| Idiomas soportados | inglés (en) |
| Licencia | CDLA-Sharing-1.0 |
| Formato de pesos | safetensors (clase nativa LlamaForCausalLM) |

Detalles adicionales de arquitectura: atención causal con RoPE (theta 10 000), 8 cabezas × 32 dimensiones; FFN SwiGLU con dimensión intermedia 704; RMSNorm (eps 1e-5) en configuración pre-norm; 18 capas; hidden size 256; embeddings de entrada y salida atados (tied); sin sesgos. Vocabulario de 20 000 tokens BPE byte-level entrenado desde cero. Tokens especiales: `[BOS]`, `[EOS]`, `[UNK]`, `[PAD]`, `<|user|>`, `<|bot|>` (los dos últimos reservados para instruction tuning futuro y nunca vistos en entrenamiento).

## Arquitectura y entrenamiento

El modelo sigue el diseño Llama adaptado a escala minúscula: 18 bloques transformer con atención causal multi-cabeza (8 cabezas de 32 dimensiones), RoPE con theta 10 000, normalización RMSNorm pre-norm y FFN SwiGLU de dimensión intermedia 704. El vocabulario de 20 000 tokens se entrenó sobre una mezcla de TinyStories (150 MB), WikiText-103 (120 MB), resúmenes de arXiv (80 MB) y OpenAssistant/oasst1 (60 MB); sin embargo, el modelo solo se preentrenó con TinyStories, por lo que aproximadamente 11 000 de las 20 000 entradas del vocabulario (mayoritariamente piezas no inglesas y técnicas) nunca se activaron durante el entrenamiento.

El preentrenamiento usó TinyStoriesV2-GPT4-train.txt, con cada historia enmarcada como `[BOS] … [EOS]` y ventanas aleatorias de 512 tokens. Se ejecutaron 3000 pasos con AdamW (lr 3e-3, betas 0,9/0,95, weight decay 0,1, 100 pasos de warm-up, decaimiento coseno hasta 0), clipping de norma global 1,0 y precisión mixta fp16 con autocast y GradScaler, manteniendo atención y softmax en fp32 por la ausencia de bf16 en Pascal. El lote efectivo fue de 32 secuencias × 512 tokens = 16 384 tokens por paso (8 por pasada × 4 de acumulación de gradiente), alcanzando unos 9 400 tokens/s y 1,73 s por paso. No se aplicó RLHF ni DPO; el modelo es un checkpoint base.

## Capacidades

- Generación de texto narrativo simple en inglés, orientado a historias infantiles con vocabulario y estructuras sintácticas sencillas.
- Continuación de prompts con coherencia local a corto plazo (dentro de la ventana de 512 tokens).
- Modelo base sin instruction tuning: no sigue instrucciones de forma fiable ni mantiene diálogos multi-turno.
- Tokens `<|user|>` y `<|bot|>` reservados en el tokenizador para un futuro ajuste de instrucciones, pero no aprendidos.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe prácticamente nula: entrenado solo en inglés y con la mayor parte del vocabulario no inglesa sin activar.
- Adecuado como entorno controlado para experimentos de RL, análisis de curvas de pérdida y comparación de algoritmos de ajuste.

## Casos de uso

- Banco de pruebas para experimentos de RL: su tamaño (19,58 M parámetros) y su entrenamiento en una GPU de 6 GB permiten ejecutar ciclos completos de fine-tuning con RL (PPO, GRPO, DPO) en hardware de consumo, comparando algoritmos con bajo coste computacional.
- Investigación educativa sobre entrenamiento de LLM: sirve para reproducir el pipeline completo (tokenizador, preentrenamiento, evaluación en bits por byte) en una sola GPU, con tiempos de iteración de minutos.
- Evaluación de técnicas de ajuste de instrucciones: los tokens `<|user|>` y `<|bot|>` ya reservados permiten experimentar con instruction tuning sobre una base mínima y medir el efecto en la perplejidad.
- Generación de cuentos infantiles sintéticos: puede producir narrativas cortas en inglés para aumentar datasets de investigación sobre modelos pequeños, aunque con calidad limitada por el infraentrenamiento.
- Estudio de tokenizadores: al incluir un vocabulario BPE de 20 000 entradas entrenado sobre una mezcla multilingüe y técnica, permite analizar la relación entre cobertura del vocabulario y rendimiento efectivo del modelo.
- Comparación de eficiencia arquitectónica: su configuración Llama a escala 20M facilita medir throughput, uso de memoria y latencia en GPUs antiguas (Pascal) frente a arquitecturas alternativas.
- Docencia y divulgación: ejemplo reproducible de entrenamiento desde cero con PyTorch plano, útil para cursos sobre fundamentos de LLM.

## Benchmarks y rendimiento

El autor publica evaluación en bits por byte (menor es mejor) sobre 150 historias de validación de TinyStories V1 y V2, puntuando cada modelo con su propio tokenizador:

| Modelo | Parámetros totales | bits/byte V1 valid | bits/byte V2 valid |
|---|---|---|---|
| TinyStories-1M | 3,7 M | 0,581 | 0,648 |
| TinyStories-3M | 8,3 M | 0,439 | 0,512 |
| microRL-20M (este) | 19,6 M | 0,491 | 0,500 |
| TinyStories-8M | 19,7 M | 0,355 | 0,422 |
| TinyStories-28M | 52,0 M | 0,304 | 0,362 |
| TinyStories-33M | 68,5 M | 0,305 | 0,363 |

Comparación con modelos comunitarios de la Hub (etiqueta TinyStories, hasta 50 M parámetros, solo modelos cargables con AutoModelForCausalLM estándar):

| Modelo | Parámetros totales | bits/byte V1 valid | bits/byte V2 valid |
|---|---|---|---|
| xxparthparekhxx/tinystories-33m (ONNX, sin KV cache) | 33,1 M | 0,333 | 0,404 |
| SupraLabs/StorySupra-10M | 12,6 M | 0,387 | 0,482 |
| microRL-20M (este) | 19,6 M | 0,491 | 0,500 |
| nkthebass/tinybrainbot-10m-v2-base | 9,9 M | 0,529 | 0,554 |
| PicoKittens/PicoStories-853K | 0,9 M | 0,583 | 0,685 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (19,58 M parámetros ≈ 40 MB de pesos, más overhead de activaciones y caché KV para 512 tokens).
- Entrenamiento original: 2,7 GB de pico en una NVIDIA P106-100 de 6 GB (Pascal, sm_61), con fp16 y atención en fp32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GTX 1060, RTX 2060, RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe holgadamente en GPU de consumo, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (nativo, sin trust_remote_code), text-generation-inference (etiqueta endpoints_compatible), y previsiblemente llama.cpp u Ollama si se convierte a GGUF (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput: no se publican cifras de inferencia; el entrenamiento alcanzó ~9 400 tokens/s en P106-100, lo que da una referencia del orden de magnitud.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | bits/byte V2 valid | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microRL-20M-TinyStories | 19,58 M | 512 | 0,500 | CDLA-Sharing-1.0 | Hugging Face, safetensors |
| TinyStories-8M (oficial) | 19,7 M (real, con vocab sin atar) | no disponible en la información | 0,422 | no disponible en la información | Hugging Face |
| TinyStories-28M (oficial) | 52,0 M (real) | no disponible en la información | 0,362 | no disponible en la información | Hugging Face |
| SupraLabs/StorySupra-10M | 12,6 M | no disponible | 0,482 | no disponible | Hugging Face |
| xxparthparekhxx/tinystories-33m | 33,1 M | no disponible | 0,404 | no disponible | Hugging Face (ONNX) |

El modelo oficial TinyStories-8M, del mismo tamaño real, obtiene mejor bits por byte (0,422 frente a 0,500 en V2), lo que refleja el infraentrenamiento deliberado de microRL-20M (0,09 épocas frente al entrenamiento completo de los oficiales). Su ventaja competitiva no es el rendimiento sino la reproducibilidad y el coste de entrenamiento.

## Limitaciones y advertencias

- Modelo infraentrenado de forma deliberada: solo 0,09 épocas del corpus y 3000 pasos; la pérdida seguía bajando al detenerse. La calidad de generación es limitada y propensa a incoherencias más allá de frases cortas.
- Entrenado exclusivamente en inglés sobre TinyStories; no es fiable en otros idiomas ni en dominios técnicos, pese a que el tokenizador incluya vocabulario multilingüe no activado.
- Ventana de contexto muy corta (512 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- No sigue instrucciones ni mantiene diálogos: es un modelo base, no un asistente. Los tokens de rol están reservados pero no aprendidos.
- Riesgo elevado de alucinación y de generar texto repetitivo o sin sentido, especialmente fuera del estilo de cuento infantil.
- Sesgos: al entrenarse solo con TinyStories (curado por GPT-4), hereda los sesgos y simplificaciones de ese corpus; no se documentan análisis de sesgo.
- Licencia CDLA-Sharing-1.0: permite uso comercial y modificación, pero exige compartir las modificaciones bajo la misma licencia; conviene revisar las condiciones exactas antes de integrarlo en producción.
- No apto para producción en tareas de usuario final; su uso previsto es investigación y experimentación con RL.
- El repositorio no incluye pesos cuantizados (GGUF, GPTQ, AWQ), por lo que el despliegue en llama.cpp u Ollama requiere conversión previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TreeLoys/microRL-20M-TinyStories
- Paper TinyStories: https://huggingface.co/papers/2305.07759
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset arXiv abstracts: https://huggingface.co/datasets/gfissore/arxiv-abstracts-2021
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Modelo comparativo SupraLabs/StorySupra-10M: https://huggingface.co/SupraLabs/StorySupra-10M
- Modelo comparativo nkthebass/tinybrainbot-10m-v2-base: https://huggingface.co/nkthebass/tinybrainbot-10m-v2-base
- Modelo comparativo PicoKittens/PicoStories-853K: https://huggingface.co/PicoKittens/PicoStories-853K
- Modelo comparativo xxparthparekhxx/tinystories-33m: https://huggingface.co/xxparthparekhxx/tinystories-33m
