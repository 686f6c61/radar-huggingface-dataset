# SLM-Records/SupraLabs__Supra2-Medium-Base

## Resumen

Supra2-Medium Base es un modelo de lenguaje decoder-only de 25,37 millones de parámetros entrenado desde cero por SupraLabs sobre 20.000 millones de tokens de texto web en inglés procedente de FineWeb-Edu (`sample-100BT`). Utiliza la arquitectura Qwen3 (identificador `qwen3-d07-h512-i0896`) con 7 capas, dimensión oculta de 512, atención multi-cabeza completa y un tokenizador propio de 16.384 tokens. La ventana de contexto es de 1.024 tokens.

El modelo se ha diseñado para explorar la eficiencia extrema en parámetros y datos: se entrenó con una ratio de aproximadamente 800 tokens por parámetro, muy por encima de los ratios habituales de preentrenamiento, lo que lo convierte en un objeto de estudio para investigaciones sobre escalado eficiente en datos y para despliegues en dispositivos con memoria severamente restringida. Su repo ocupa aproximadamente 0,1 GB en safetensors.

Es relevante ahora porque demuestra que un modelo de 25M puede competir con versiones anteriores de 50M de la misma familia en benchmarks estándar (PIQA 59,14 frente a 0,62 del Supra-50M-Base), y porque la familia Supra2 fija un vocabulario compacto compartido y una implementación estándar de transformers, lo que facilita su uso educativo e investigación reproducible. Es un modelo base: no ha recibido ajuste por instrucciones, chat ni alineación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3), `qwen3-d07-h512-i0896` |
| Parámetros totales | 25.371.008 (25,37M; ~20M no-embedding) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No documentados; los pesos se publican en bfloat16 y el repo en safetensors es compatible con cuantización estándar de transformers |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), librería transformers |

Parámetros arquitectónicos adicionales: hidden size 512, 7 capas, 8 cabezas de atención (MHA), head dim 64, tamaño intermedio SwiGLU 896, vocabulario 16.384, RoPE θ=10.000, RMSNorm con ε=10⁻⁶, embeddings atados, atención completa sin sliding window, implementación SDPA.

## Arquitectura y entrenamiento

Se trata de un transformer causal estándar con atención multi-cabeza completa (MHA) dentro de la ventana de 1.024 tokens, sin ventana deslizante ni mecanismos híbridos. A diferencia de los modelos más grandes de Supra2, que emplean attention con query grouping (GQA), esta versión usa MHA por simplicidad a esta escala. Los embeddings de entrada y salida están atados, el vocabulario se limita a 16.384 tokens (compartido entre los modelos pequeños de la familia Supra2) y la normalización es RMSNorm con posiciones codificadas mediante RoPE (θ=10.000).

El preentrenamiento emplea el 100% de `HuggingFaceFW/fineweb-edu` (`sample-100BT`), 20B tokens tokenizados con el tokenizer propio de 16k, concatenados en un flujo plano `uint16` y empaquetados en bloques contiguos de 1.024 tokens sin padding ni document masking (las secuencias pueden cruzar fronteras de documento). El optimizador es AdamW fusionado (β₁=0,9, β₂=0,95, ε=10⁻⁸), LR pico de 3×10⁻³ con decaimiento coseno hasta el 10% del pico, 1.000 pasos de warmup, batch micro de 32 con acumulación 4 (batch efectivo de 256 secuencias, 262.144 tokens por paso), weight decay 0,1, clipping de gradiente 1,0 y precisión mixta BF16 + TF32. Se entrenó en 2 GPU con DDP (RTX 5060 Ti 16 GB + RTX 5060 8 GB) usando Liger Kernel, bucketing DDP de 10 MB y `gradient_as_bucket_view`. La pérdida final de entrenamiento fue de 3,2469. No se documenta RLHF, DPO ni ninguna fase de alineación.

## Capacidades

- Generación de texto en inglés mediante modelado causal puro (continuación de prefijos).
- Modelado de lenguaje de dominio web educativo en inglés, con buena puntuación relativa en tareas de sentido común y comprensión elemental (PIQA, HellaSwag, ARC).
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de uso agéntico o razonamiento multi-paso.
- Uso monolingüe en inglés; no hay datos de multilingüismo.
- No dispone de modo de razonamiento ni etiquetas think.
- No tiene visión, audio ni modalidades adicionales.
- Al ser un modelo base sin instrucciones, no responde a comunicación conversacional ni a system prompts.

## Casos de uso

- Investigación sobre escalado eficiente en datos: permite reproducir experimentos de ratio tokens/parámetro (~800 tokens/parámetro) en hardware doméstico, sirviendo de punto de partida controlado para analizar cómo afectan datos, vocabulario y profundidad en el rendimiento a 25M de parámetros.
- Despliegue en edge con memoria muy limitada: con 25M de parámetros en bfloat16 (~50 MB de pesos) cabe en microcontroladores de gama alta, SoC integrados y dispositivos con menos de 256 MB de RAM, donde modelos de miles de millones de parámetros son inviables.
- Evaluación educativa de transformer: al ser un modelo completo pero mínimo (7 capas, 8 cabezas, vocab 16k), sirve para explicar y experimentar con atención, RoPE, RMSNorm y embeddings atados sin las restricciones de cómputo de modelos grandes.
- Fine-tuning ligero de tareas concretas en inglés: al ser un base model pequeño y con licencia Apache 2.0, se puede adaptar fácilmente a clasificación de texto, continuación de código o dominio específico en entornos con un único GPU consumer.
- Generación de texto en pipelines de bajo coste: como completador de texto para autocompletado básico, generación de descripciones cortas o plantillas, donde la ventana de 1.024 tokens y una latencia muy reducida priorizan el rendimiento por coste frente a la calidad máxima.
- Prototipado rápido de infraestructura: por su carga ligera en transformers y compatibilidad con text-generation-inference, permite validar endpoints, despliegues y pipelines antes de sustituir el modelo por uno mayor de la familia Supra2 o por otros modelos.

## Benchmarks y rendimiento

Evaluados con EleutherAI LM-Eval Harness (acc_norm):

| Modelo | PIQA | HellaSwag | ARC-Easy | ARC-Challenge |
|---|---|---|---|---|
| Supra-50M-Base (50M) | 0,62 | 0,32 | 0,46 | 0,25 |
| Supra2-Medium-Base (25M) | 59,14 | 29,29 | 41,84 | 23,72 |
| Supra2-100M-Base (100M) | 0,65 | 0,36 | 0,48 | 0,25 |

Final Train Loss: 3,2469 (sin pérdida de evaluación disponible).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 50-60 MB en bfloat16, más el overhead de activaciones y KV cache para 1.024 tokens (del orden de unos pocos MB); en cuantizaciones de 8 o 4 bits, los pesos bajarían a ~25 MB y ~13 MB respectivamente.
- GPU recomendadas: no necesita GPU dedicada; sirve cualquier GPU consumer (incluida la RTX 3060, RTX 4060, RTX 5060 o incluso iGPU) y funciona en CPU con razonable latencia por su tamaño. El autor entrenó en RTX 5060 Ti 16 GB y RTX 5060 8 GB.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos ~100 MB de VRAM libre, e incluso en dispositivos edge y CPUs.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (el repo etiqueta `text-generation-inference` y `endpoints_compatible`), y conversión estándar a GGUF para llama.cpp u Ollama si se requiere cuantización, aunque el autor no proporciona pesos GGUF.
- Latencia y throughput: no disponibles; por tamaño, se espera generación a decenas o cientos de tokens por segundo en GPUs consumer y en CPU moderna, pero no hay datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Comentarios |
|---|---|---|---|---|
| Supra2-Medium-Base | 25,37M | 1.024 | Apache 2.0 | Base model, inglés, tokenizer 16k |
| Supra-50M-Base | 50M | No disponible | Apache 2.0 (familia SupraLabs) | Modelo genérico anterior; PIQA 0,62, HellaSwag 0,32, ARC-Easy 0,46, ARC-Challenge 0,25 |
| Supra2-100M-Base | 100M | No disponible | Apache 2.0 (familia SupraLabs) | Modelo más grande de la familia; PIQA 0,65, HellaSwag 0,36, ARC-Easy 0,48, ARC-Challenge 0,25 |
| Qwen3 (familia base de la arquitectura) | Varios tamaños | No disponible | Apache 2.0 | Referencia arquitectónica; los detalles de los modelos Qwen3 pequeños no están en la información disponible |

Comparativa detallada con otras alternativas de 25M (Pythia, SmolLM, TinyLlama) no disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin instrucciones, chat ni alineación: no sigue instrucciones ni participa en conversaciones de forma fiable.
- Riesgo alto de alucinación y repetición: la muestra del autor muestra bucles y frases incoherentes; se recomienda `repetition_penalty`, `no_repeat_ngram_size`, `temperature` baja y `top_p`/`top_k` ajustados.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado solo en inglés y sobre fineweb-edu; el rendimiento en español u otros idiomas será degradado.
- Sesgos conocidos no documentados en la información disponible, pero hereda sesgos del corpus web educativo.
- Licencia Apache 2.0 permite uso comercial, pero la falta de alineación y la calidad limitada lo hacen inadecuado para aplicaciones de cara al público sin supervisión.
- Errores de tokenización y cruce de documentos en el preentrenamiento (sin document masking) pueden introducir artefactos de frontera en contextos de 1.024 tokens.
- No hay datos de evaluación de sesgos, toxicidad ni robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/SupraLabs__Supra2-Medium-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Repositorio paralelo estándar de la familia Supra2 (referencia del repo): https://huggingface.co/SupraLabs
