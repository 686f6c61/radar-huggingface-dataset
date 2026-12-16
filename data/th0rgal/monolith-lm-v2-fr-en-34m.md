# th0rgal/monolith-lm-v2-fr-en-34m

## Resumen

Monolith LM v2 (bilingual FR/EN 33.6M) es un modelo de lenguaje causal compacto entrenado desde cero por el desarrollador th0rgal para alimentar el autocorrector neuronal y la puntuación de siguiente palabra totalmente offline de la aplicación Monolith Keyboard en Android. Con 33.563.136 parámetros y una arquitectura Llama densa de 8 capas, está diseñado específicamente para ejecutarse en proceso dentro de una app Android sin conexión a red, con un contenedor de 33 MiB en cuantización de 8 bits.

El modelo se entrenó sobre 450 millones de tokens con una mezcla equilibrada de francés (45%, fineweb-2), inglés (45%, fineweb-edu) y un 10% de conversación y code-switching (oasst2 más frases sintéticas bilingües). Su ventana de contexto es de solo 256 tokens, suficiente para puntuar prefijos cortos y ramas de candidatos en un teclado predictivo.

Su relevancia radica en demostrar que un LM de decenas de millones de parámetros, cuantizado a 8 bits y con kernels ARMv8.2-A SDOT, puede ofrecer corrección y predicción de palabras en menos de 10 ms p50 en un dispositivo móvil de gama alta (Snapdragon 8 Elite), reduciendo las falsas correcciones un 60,6% frente a un sistema basado en reglas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM densa (8 capas decoder, hidden_size 512, GQA 8 query / 4 KV heads, SwiGLU intermediate_size 1536, RoPE theta 10000.0, rms_norm_eps 1e-5) |
| Parametros totales | 33.563.136 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (max_position_embeddings) |
| Tipos de cuantizacion | FP16 (safetensors), 8-bit HQ8 (lean-infer), F32 (lean-infer) |
| Idiomas soportados | Ingles y frances (bilingue, incluye franglais y code-switching) |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP16), lean-infer v2 HQ8 (8-bit), lean-infer v2 F32 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso estilo Llama con 8 capas, dimensión oculta de 512, 8 cabezas de consulta y 4 cabezas KV (GQA), capa SwiGLU de dimensión intermedia 1536, embeddings atados y vocabulario de 16.384 tokens mediante un tokenizador BPE byte-level bilingüe FR/EN. La ventana de contexto máxima es de 256 posiciones, coherente con su uso previsto en puntuación de prefijos cortos de teclado.

El entrenamiento partió de cero sobre 450 millones de tokens (13.732 actualizaciones × 32.768 tokens por actualización, 449.970.176 tokens objetivo) con AdamW, schedule coseno de learning rate 6e-4 a 6e-5, 400 pasos de warmup y autocast BF16, completado en 2 horas y 33 minutos sobre una NVIDIA DGX Spark (GB10). El corpus no incluye registros personales de escritura: 45% francés de fineweb-2, 45% inglés de fineweb-edu y 10% de oasst2 más frases sintéticas conversacionales y de desarrollador. No se menciona RLHF ni DPO en la información disponible.

La innovación técnica destacable está en el runtime lean-infer: un trie de ramas con prefijo compartido y kernels ARMv8.2-A SDOT que permiten puntuar hasta 12 ramas de candidatos en 5,6–8,1 ms p50 (9,35 ms p95) en un Motorola Razr 60 Ultra (Snapdragon 8 Elite), con paridad top-1 12/12 frente a FP32 en el contenedor HQ8.

## Capacidades

- Generación de texto causal y puntuación de probabilidad de secuencias (log-probabilities por token).
- Puntuación de candidatos de autocorrección y siguiente palabra en teclados predictivos.
- Manejo bilingüe inglés/francés, incluyendo franglais, elisiones y jerga técnica de desarrollador.
- Detección implícita de errores tipográficos y acentos (recuperación de typos y acentos del 82,95% en el benchmark del autor).
- Integración en proceso con lean-infer para ejecución offline en Android.
- No dispone de tool calling, modo thinking, visión, audio ni capacidades de agente multi-paso documentadas.

## Casos de uso

- Autocorrección offline en teclados Android: el modelo puntúa ramas de candidatos con el trie de prefijo compartido de lean-infer en menos de 10 ms p50, integrándose en el flujo de escritura sin salida a red.
- Predicción de siguiente palabra en apps de mensajería: con contexto de 256 tokens se cubren prefijos de frase típicos de chat y se ordenan candidatos mediante log-probabilidad acumulada.
- Soporte bilingüe FR/EN en un mismo teclado: la mezcla 45/45/10 de francés, inglés y conversación permite manejar cambios de idioma dentro de una frase (franglais) sin cambiar de modelo.
- Detección de identificadores y código: el benchmark del autor reporta 0/400 violaciones en identificadores protegidos, útil para no "corregir" nombres de variables o rutas técnicas al escribir en apps de desarrollo.
- Prototipado de rankers de candidatos en investigación: el checkpoint safetensors estándar permite evaluar modelos de lenguaje pequeños en tareas de puntuación de secuencias con transformers en PyTorch.
- Reentrenamiento para otros idiomas: el repositorio monolith-keyboard incluye instrucciones para entrenar desde cero y empaquetar un bundle .linfer propio.
- Evaluación comparativa de cuantización en dispositivos: los contenedores HQ8 y F32 permiten medir degradación de calidad y latencia en ARM.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Benchmark de teclado sealed_acceptance (n = 5.200, FR/EN/franglais/tech/elisión) | Falsas correcciones: 41,25/1.000 (solo reglas) → 16,25/1.000 (-60,6%) |
| Recuperación de typos y acentos (mismo benchmark) | 75,50% → 82,95% |
| Violaciones de identificadores protegidos | 0/400 |
| Latencia de puntuación de 12 ramas (Snapdragon 8 Elite, HQ8) | 5,6–8,1 ms p50; 9,35 ms p95 |
| Paridad top-1 HQ8 vs FP32 | 12/12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~128 MiB en FP32, ~64 MiB en FP16, ~33 MiB en HQ8 (según tamaños de los contenedores publicados).
- GPU recomendadas: no requiere GPU; está diseñado para CPU ARMv8.2-A con SDOT en Android. En escritorio puede ejecutarse en CPU o en cualquier GPU consumer.
- Cabe holgadamente en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en dispositivos móviles de gama media-alta.
- Opciones de despliegue: transformers (PyTorch), lean-infer (Android en proceso), text-generation-inference (etiqueta endpoints_compatible). No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: 5,6–8,1 ms p50 para 12 ramas de candidatos en Snapdragon 8 Elite con HQ8; no hay datos de throughput en escritorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Monolith LM v2 FR/EN 34M | 33,6M | 256 | EN, FR | no disponible | Hugging Face + repo Android |
| SmolLM2-135M | 135M | 8.192 | EN (principalmente) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 | multilingüe | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2.048 | EN | Apache 2.0 | Hugging Face |

Los modelos comparables de la categoría sub-100M son escasos; SmolLM2-135M es el más cercano en tamaño pero no está especializado en teclado ni en francés. Monolith LM v2 sacrifica contexto (256 tokens) y tamaño para optimizar latencia en dispositivo y precisión en puntuación de candidatos bilingües.

## Limitaciones y advertencias

- Contexto muy corto (256 tokens): no es apto para generación de texto largo, resúmenes ni conversaciones multi-turno extensas.
- Entrenado exclusivamente en inglés y francés; no soporta español ni otros idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial sin contactar al autor.
- Riesgo de alucinación inherente a un LM entrenado sobre 450M tokens, aunque su uso previsto (puntuación de candidatos) reduce la exposición a generación libre.
- Sesgos desconocidos: no se documenta análisis de sesgos del corpus fineweb-2/fineweb-edu/oasst2.
- El rendimiento en teclado se midió con el ranker específico de Monolith Keyboard; extrapolar a otras aplicaciones requiere validación propia.
- No hay soporte documentado para tool calling, agentes ni multimodalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/th0rgal/monolith-lm-v2-fr-en-34m
- Repositorio Monolith Keyboard: https://github.com/Th0rgal/monolith-keyboard
- Instrucciones de entrenamiento: https://github.com/Th0rgal/monolith-keyboard/tree/main/training
- Runtime lean-infer: https://github.com/Th0rgal/lean-infer
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
