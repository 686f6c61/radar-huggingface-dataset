# ray0rf1re/HyperNix.3-mini

## Resumen
HyperNix.3-mini es un modelo de lenguaje decoder-only de 48,7 millones de parámetros desarrollado por ray0rf1re, entrenado desde cero sobre 873,66 millones de tokens (aproximadamente 17,9 tokens por parámetro) utilizando exclusivamente una tarjeta gráfica de consumo GTX 1080 durante 12 días y 3 horas. Emplea una arquitectura propia denominada hyperNix0x-v2, con 8 capas, dimensión de modelo 512, atención con query agrupada (GQA 8/2), SwiGLU, RMSNorm y RoPE, además de un vocabulario BPE a nivel de byte de 32.000 tokens entrenado específicamente sobre el corpus.

El modelo se distribuye como checkpoint base (no instruido, sin RLHF ni alineación) y su propósito principal no es competir en tareas de conocimiento o razonamiento, sino servir como artefacto reproducible y honesto de un entrenamiento completo en hardware asequible. Su contexto máximo es de 512 tokens, lo que limita su aplicabilidad en producción, pero lo hace útil para experimentación, docencia e investigación sobre pipelines de preentrenamiento de bajo coste.

Es relevante ahora porque demuestra que es viable entrenar un modelo desde inicialización aleatoria hasta pesos finales en una GPU Pascal sin bf16, con fp32, y con un tokenizador propio, todo reproducible mediante scripts incluidos en el repositorio. La licencia Apache 2.0 facilita su reutilización y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hyperNix0x-v2 (decoder-only transformer: 8 capas, d_model 512, GQA 8/2, SwiGLU, RMSNorm, RoPE) |
| Parametros totales | 48.706.048 (48,7M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y model.pt (PyTorch); tokenizador compatible con transformers |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer decoder-only con normalización RMSNorm en modo pre-norm, embeddings posicionales rotatorios (RoPE con theta 100.000), atención con query agrupada (8 cabezas de query y 2 de key-value, ratio 4:1, dimensión de cabeza 64) y bloque feed-forward SwiGLU con dimensión intermedia 2203. Los embeddings de entrada están atados a la cabeza de salida, y la matriz de embeddings representa aproximadamente el 34% de todos los parámetros. El vocabulario es un BPE a nivel de byte de 32.000 tokens, entrenado desde cero sobre el mismo corpus.

El entrenamiento se realizó sobre el dataset HuggingFaceFW/fineweb-edu con 873.660.416 tokens, en precisión fp32 (la GTX 1080 no soporta bf16 y ejecuta GEMM en fp16 a 1/64 de velocidad), durante 12 días y 3 horas, con un coste computacional aproximado de 2,55e17 FLOPs. No hubo destilación, fine-tuning de checkpoints ajenos ni RLHF/DPO. Una innovación destacable es la inclusión de una nota técnica sobre atención con ventana deslizante: el modelo se entrenó con `use_sliding_window=false` y la versión de `hypernix.training.brewer` usada combinaba máscaras causal y de ventana con `torch.maximum`, lo que permitía fuga de futuro en capas impares si se activaba SWA; el script de entrenamiento incluye una corrección y desactiva SWA por defecto.

## Capacidades
- Generación de texto autoregresiva (completado de texto), únicamente en inglés.
- No es un modelo instruido: no sigue instrucciones, no mantiene conversaciones ni responde preguntas de forma fiable.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multimodales (visión, audio) ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.
- Entrenado con contexto máximo de 512 tokens, lo que restringe tareas que requieran contexto largo.
- Su valor práctico reside en la reproducibilidad y en servir como base para experimentación, no en tareas de conocimiento o sentido común.

## Casos de uso
- Investigación sobre preentrenamiento de bajo coste: el modelo y sus scripts permiten reproducir un pipeline completo (tokenizador, arquitectura, entrenamiento, evaluación) en una sola GPU de consumo, útil para estudiar decisiones de diseño como GQA, SwiGLU o RoPE a pequeña escala.
- Docencia en arquitecturas transformer: con 8 capas y 48,7M de parámetros, el modelo es lo bastante pequeño para inspeccionar pesos, activaciones y atención en un portátil o en una GPU modesta, facilitando explicaciones prácticas de GQA, RMSNorm o embeddings atados.
- Experimentación con tokenizadores propios: al incluir un BPE de 32.000 tokens entrenado desde cero, sirve para comparar decisiones de tokenización frente a tokenizadores preentrenados en tareas de modelado de lenguaje a pequeña escala.
- Generación de texto de dominio específico tras fine-tuning: aunque el checkpoint base no sigue instrucciones, puede adaptarse mediante fine-tuning supervisado en un corpus concreto (por ejemplo, titulares o descripciones de producto) con coste reducido.
- Evaluación comparativa de harness: el repositorio incluye `bench_hypernix3_mini.py` con lm-evaluation-harness v0.4.13, útil como ejemplo reproducible de cómo medir perplejidad y tareas de opción múltiple en modelos pequeños.
- Pruebas de despliegue en hardware limitado: al ocupar 0,19 GB en fp32, puede ejecutarse en CPU, en GPUs integradas o en tarjetas antiguas para validar pipelines de inferencia (PyTorch, hypernix) antes de escalar a modelos mayores.
- Estudio de fallos de atención con ventana deslizante: la nota técnica sobre la máscara combinada con `torch.maximum` convierte al modelo en un caso práctico para analizar bugs sutiles en implementaciones de atención.

## Benchmarks y rendimiento
Los datos publicados corresponden a una evaluación parcial con `--limit 500` (500 documentos por tarea) mediante lm-evaluation-harness v0.4.13, en zero-shot, con precisión normalizada por longitud (`acc_norm`) en tareas de opción múltiple y perplejidad a nivel de palabra en wikitext. Las cifras de referencia son las de un modelo aleatorio, no las de otros modelos entrenados.

| Tarea (0-shot) | hypernix.3-mini | Aleatorio |
|---|---|---|
| hellaswag | no disponible (—) | 25 |
| arc_easy | no disponible (—) | 25 |
| arc_challenge | no disponible (—) | 25 |
| piqa | no disponible (—) | 50 |
| winogrande | no disponible (—) | 50 |
| openbookqa | no disponible (—) | 25 |
| lambada_openai | no disponible (—) | no disponible |
| wikitext (perplejidad ↓) | 13503,4 | no disponible |

| Huella | hypernix.3-mini |
|---|---|
| Parámetros | 48,7M |
| Pesos en fp32 | 0,19 GB |
| VRAM pico en decodificación de 1 stream | no disponible |
| Tokens/s en decodificación | no disponible |

El autor indica explícitamente que, con 48,7M de parámetros y 0,87B de tokens, obtener puntuaciones cercanas al azar en las tareas de opción múltiple más difíciles es el resultado esperado y no un defecto. No se han publicado cifras de benchmarks frente a modelos comparables en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,19 GB en fp32 para los pesos; el consumo total con activaciones y caché KV es bajo, aunque no se documenta la cifra exacta de VRAM pico.
- GPU recomendadas: el modelo se entrenó en una NVIDIA GTX 1080 (Pascal, sin bf16); para inferencia cabe en cualquier GPU con al menos 1 GB de VRAM, incluidas tarjetas integradas y GPUs de consumo antiguas.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna o antigua (GTX 1080, RTX 20/30/40, etc.) e incluso en CPU.
- Opciones de despliegue: la librería `hypernix` (función `preheat_brewed`), PyTorch puro con `BrewerModel` y `transformers.AutoTokenizer`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se han publicado comparativas con otros modelos en la información disponible. El autor menciona que el modelo es "varias veces más pequeño" que las líneas base más pequeñas consideradas, pero no identifica ni aporta cifras de dichos modelos. Como referencia estructural, se trata de un modelo de 48,7M de parámetros con contexto de 512 tokens y licencia Apache 2.0, una combinación poco habitual entre modelos publicados, por lo que no se dispone de alternativas directamente comparables con datos verificables en la información disponible.

## Limitaciones y advertencias
- Es un modelo base sin instrucción, chat, RLHF ni alineación: no sigue instrucciones y no responde preguntas de forma fiable.
- Riesgo elevado de alucinación y de generar texto incoherente, especialmente fuera de dominios representados en fineweb-edu.
- Contexto máximo de 512 tokens, insuficiente para tareas que requieran ventanas largas.
- Solo inglés; no hay capacidades multilingües documentadas.
- Rendimiento cercano al azar en tareas de conocimiento y sentido común, según el propio autor.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está diseñado para producción sin fine-tuning previo.
- Advertencia técnica importante: el modelo se entrenó con `use_sliding_window=false`; activar la atención con ventana deslizante en la versión de `hypernix.training.brewer` usada durante el entrenamiento provoca fuga de futuro en capas impares debido a la combinación de máscaras con `torch.maximum`. Debe cargarse con SWA desactivada o con la versión corregida del script.
- Los benchmarks publicados son parciales (`--limit 500`) y deben tratarse como indicativos.
- El repositorio tiene muy poca tracción (54 descargas, 1 like) y no se documenta soporte de la comunidad ni mantenimiento continuado; el autor indica una nueva versión (`Compactbot/hypernix-3.1-mini`).

## Enlaces
- Hugging Face: https://huggingface.co/ray0rf1re/HyperNix.3-mini
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Nueva versión indicada por el autor: https://huggingface.co/Compactbot/hypernix-3.1-mini
- Banner del modelo: https://huggingface.co/spaces/ray0rf1re/HyperNix/resolve/main/banner.png
