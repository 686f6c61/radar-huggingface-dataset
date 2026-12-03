# teapotai/teapot1beta

## Resumen

Teapot 1 (identificador `teapotai/teapot1beta`) es un modelo de lenguaje causal de 138 millones de parámetros desarrollado por teapotai, derivado de la familia SmolLM2 de Hugging Face. Su particularidad no es el tamaño, sino la integración de un mecanismo de recuperación (retrieval) directamente en el checkpoint: el modelo incluye un "teapot embedding" en los tensores `embedder.*` que permite empaquetar, puntuar y ordenar turnos previos de la conversación (usuario, asistente y herramienta) antes de generar la respuesta, todo dentro de la misma llamada a `generate`.

El problema que aborda es el de la memoria conversacional y el RAG ligero en modelos pequeños: en lugar de depender de un vector store externo, el modelo selecciona y trunca los turnos relevantes a una ventana de empaquetado de 2048 tokens, aplicando una puntuación de similitud coseno más un sesgo de recencia aprendible. El checkpoint por defecto (`main`) corresponde a una copia SFT de diagnóstico sobre la base de preentrenamiento de 57B tokens, con una puntuación F1 de 0,458 en la evaluación interna "teapot-chat".

Es relevante ahora porque demuestra una vía poco explorada para dotar de memoria a modelos de menos de 200M de parámetros sin infraestructura adicional, y porque su licencia MIT y su tamaño permiten experimentación en hardware de consumo. No obstante, el propio autor lo marca explícitamente como "en desarrollo, no listo para producción".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal, GQA, SwiGLU, RoPE (θ = 500.000) |
| Parametros totales | 138.437.376 (embeddings atados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (ventana de empaquetado) |
| Tipos de cuantizacion | no disponible (pesos guardados en float32 safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32, solo inferencia; sin estados AdamW) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 16 capas con dimensión oculta 768, atención GQA con 12 cabezas de consulta y 4 de clave-valor (dimensión de cabeza 64), MLP SwiGLU con dimensión intermedia 2048 y embeddings atados. Usa el tokenizador de SmolLM/SmolLM2 con vocabulario de 49.152 tokens y plantilla de chat Jinja de SmolLM2-Instruct (token de parada `<|im_end|>`). La innovación principal es el "teapot embedding": un recuperador incluido en el propio checkpoint que, en cada llamada a `generate`, empaqueta los turnos previos de usuario/asistente/herramienta; si todos caben en 2048 tokens se mantienen en orden conversacional, y si no, se puntúan con `cosine + b · i/(N-1)` (donde `b` es el sesgo de recencia aprendible `rag_recency_bias`) y se conservan los 32 mejores. El sistema y el último mensaje del usuario siempre se preservan. Tras la generación, `model.last_retrieval` expone las puntuaciones, los fragmentos empaquetados y el orden.

El preentrenamiento (en curso, run `teapot-SmolLM2-135M-2191bc`) usa un schedule coseno sobre 66B tokens, con 2% de warmup, LR pico 3e-3 y suelo 0,1×. La mezcla de datos es FineWeb-Edu 40%, DCLM-Edu 15%, FineMath 15%, InfiWebMath 10%, Stack-Edu 10% y Cosmopedia 10%. Cada 3B tokens se escribe un checkpoint base nombrado y una copia SFT de sonda de aproximadamente 126,5M tokens con formato de chat `smollm`; estas copias son diagnósticos, no la mezcla final de asistente. La receta completa prevé además un puente de 4B tokens y un SFT dedicado que aún no se han publicado. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto causal en inglés con plantilla de chat SmolLM2-Instruct.
- Recuperación y empaquetado automático de turnos previos (RAG conversacional) integrado en el checkpoint mediante el teapot embedding.
- Puntuación de relevancia de fragmentos con similitud coseno y sesgo de recencia aprendible, con exposición de resultados vía `model.last_retrieval`.
- Soporte de mensajes con rol `tool`, lo que permite inyectar resultados de herramientas en el contexto de recuperación.
- Uso mediante `pipeline("text-generation")` con paso de `messages` para activar el flujo de empaquetado, puntuación y caché.
- Compatibilidad con `AutoModel` y `AutoModelForCausalLM` a través de `auto_map` y `trust_remote_code=True`.
- Capacidades multilingües: solo inglés declarado.
- No se documentan capacidades de visión, audio, modo "thinking" explícito ni function calling estructurado más allá del rol `tool`.

## Casos de uso

- Asistente conversacional con memoria acotada: el modelo selecciona automáticamente los turnos previos más relevantes cuando la conversación supera los 2048 tokens, lo que permite mantener coherencia en diálogos largos sin un vector store externo.
- RAG ligero en el borde (edge): al llevar el recuperador en el propio checkpoint, puede desplegarse en entornos con recursos limitados donde no es viable mantener una base de datos vectorial separada.
- Chatbot de atención al cliente de dominio acotado: la inyección de turnos con rol `tool` permite insertar fichas de producto o respuestas de API y dejar que el modelo las priorice por relevancia y recencia.
- Prototipado e investigación de mecanismos de retrieval: el acceso a `last_retrieval["scores"]` y `["order"]` facilita analizar cómo influyen la similitud y el sesgo de recencia en la selección de contexto.
- Generación asistida en tareas educativas: el preentrenamiento incluye un 25% de datos matemáticos (FineMath e InfiWebMath), lo que lo hace adecuado para experimentos de razonamiento aritmético básico en inglés.
- Generación de código en entornos de prueba: el 10% de Stack-Edu en el preentrenamiento permite experimentar con autocompletado o explicación de fragmentos, siempre fuera de producción.
- Evaluación comparativa de plantillas de chat: al publicar revisiones SFT con la plantilla SmolLM2-Instruct, sirve para estudiar el efecto del formato conversacional en modelos pequeños.

## Benchmarks y rendimiento

La model card solo reporta una métrica interna de evaluación, la puntuación F1 en "teapot-chat", que compara copias SFT de sonda sobre distintas bases de preentrenamiento:

| Revision | F1 teapot-chat |
|---|---|
| `pretrain-57B-sft` (`main`) | 0,458 |
| `pretrain-63B-sft` | 0,379 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 138M parámetros en float32, los pesos ocupan aproximadamente 0,55 GB; en float16 o bfloat16 bajaría a unos 0,28 GB, más el overhead de activaciones y caché KV para 2048 tokens (modesto, del orden de centenas de MB).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 lo ejecutan sin problema (las de gama alta quedan enormemente sobredimensionadas).
- Cabe holgadamente en GPU de consumo, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada; no se han publicado conversiones a GGUF, por lo que llama.cpp u Ollama requerirían conversión manual. vLLM y TGI no están documentados para esta arquitectura personalizada (`model_type: teapot`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Recuperación integrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Teapot 1 (este) | 138M | 2048 | Sí (teapot embedding) | MIT | Hugging Face, `trust_remote_code` |
| SmolLM2-135M | 135M | 8192 | No | Apache 2.0 | Hugging Face, transformers nativo |
| Qwen2.5-0.5B | 494M | 32.768 | No | Apache 2.0 | Hugging Face, transformers nativo |

Frente a SmolLM2-135M, del que deriva, Teapot 1 añade el recuperador integrado pero reduce la ventana de contexto a 2048 tokens y exige código remoto. Frente a Qwen2.5-0.5B, Teapot 1 es casi cuatro veces más pequeño y con contexto mucho menor, aunque incorpora memoria conversacional que Qwen no ofrece de serie. No se dispone de comparaciones de rendimiento en benchmarks estándar.

## Limitaciones y advertencias

- El autor declara explícitamente el modelo como "en desarrollo, no listo para casos de uso en producción".
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Ventana de contexto de 2048 tokens, muy inferior a la de modelos contemporáneos de tamaño similar.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código de arquitectura incluido en el repositorio; conviene auditar `modeling_teapot.py` antes de usarlo.
- Riesgo de alucinación inherente a un modelo de 138M parámetros con preentrenamiento aún incompleto (66B tokens planificados, SFT final no publicado).
- Las copias SFT publicadas son "sondas" de diagnóstico, no la mezcla de asistente definitiva; el rendimiento conversacional puede ser inconsistente.
- El sesgo de recencia (`rag_recency_bias`) es aprendible y puede priorizar turnos recientes en detrimento de información antigua relevante.
- Licencia MIT: permite uso comercial, pero sin garantías; al ser un modelo en desarrollo, el soporte y la estabilidad de la API (`last_retrieval`, revisiones) no están garantizados.
- No hay variantes cuantizadas oficiales, lo que limita el despliegue en herramientas que esperan GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teapotai/teapot1beta
- Modelo referenciado en la model card: https://huggingface.co/teapotai/teapot1
- Familia SmolLM2 (Hugging Face): https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Repositorio de código de arquitectura: `modeling_teapot.py` dentro del propio repositorio de Hugging Face
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
