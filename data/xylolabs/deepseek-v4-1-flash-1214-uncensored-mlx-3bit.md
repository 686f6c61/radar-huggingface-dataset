# Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit

## Resumen
DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit es un checkpoint cuantizado a 3 bits en formato MLX del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por Xylolabs para ejecución en Apple Silicon mediante oMLX (`omlx_deepseek_v41` v1). El modelo base procede de DeepSeek y es una iteración de la familia V4.1-Flash que, según el autor, iguala en sus benchmarks a modelos abiertos varias veces más grandes. El checkpoint tiene 112.073.615.154 parámetros declarados en los metadatos del Hub y un tamaño de repositorio de 381,1 GB.

La particularidad de esta variante es doble. Por un lado, aplica una cuantización mixta: expertos enrutados (routed experts) a 3 bits afines, tablas Engram a 4 bits afines y proyecciones densas, capas MTP y codificador de visión en la precisión del modelo original (381,07 GB; 240,16 GiB sin Engram). Por otro, aplica una abliteración (abliteration) mediante ortogonalización direccional en las capas L8..L39 con rango 10, que reduce la tasa de rechazo del modelo base del 85,5% al 0,5% en HarmBench según los datos del autor.

Es relevante ahora porque permite ejecutar un modelo multimodal de más de 112.000 millones de parámetros, con modo de razonamiento (etiquetas think) y capas MTP para decodificación especulativa, en hardware Apple Silicon (macOS/MLX), un nicho donde las opciones de modelos de esta escala son muy escasas. La licencia declarada es MIT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con expertos enrutados (MoE), capas MTP y tablas Engram; layout `omlx_deepseek_v41` v1 |
| Parametros totales | 112.073.615.154 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits afín (expertos enrutados), 4 bits afín (tablas Engram), precisión original (proyecciones densas, MTP, visión) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Pipeline | image-text-to-text |
| Tamano del repo | 381,1 GB (240,16 GiB sin Engram) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Libreria | mlx (requiere oMLX 0.8.9; no es compatible con mlx-lm estándar ni con mlx-vlm sin adaptación) |

## Arquitectura y entrenamiento
El modelo base es un transformer multimodal de tipo MoE con capas de predicción multi-token (MTP), tablas Engram y "hiperconexiones" propias de la familia DeepSeek V4.1, además de un codificador de visión que habilita la pipeline image-text-to-text. El checkpoint de Xylolabs conserva intactos el codificador de visión, las capas MTP, las tablas Engram y los embeddings; la cuantización se aplica únicamente a los expertos enrutados (3 bits) y a las tablas Engram (4 bits), lo que según el autor mantiene el KL medio frente al modelo fuente sin censura en 0,093342.

El proceso de abliteración ortogonaliza direccionalmente las capas L8 a L39 con rango 10, afectando a 12.352 tensores en las proyecciones de salida de atención, la proyección descendente del experto compartido y las proyecciones descendentes de los expertos enrutados. No se proporcionan datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicó RLHF o DPO. Tampoco se detalla el mecanismo de MTP más allá de su presenza y de que se recomienda activarlo en oMLX.

## Capacidades
- Generación de texto multimodal: entrada de imagen y texto (pipeline image-text-to-text) con salida conversacional.
- Modo de razonamiento opcional mediante etiquetas think, con conteos de "think" y "off" reportados en la evaluación del autor.
- Decodificación especulativa mediante capas MTP (multi-token prediction), activable en oMLX.
- Conversación multi-turno ("conversational" en los tags).
- Capacidad de tool calling y uso como agente: no se documenta explícitamente en la información disponible; la model card menciona el uso con agentes de programación solo como instrucción de descarga, no como capacidad declarada del modelo.
- Multilingüismo: no disponible (los idiomas no están listados).
- Modelo sin censura (uncensored/abliterated): tasa de rechazo reportada de 0,5% (1/200) en HarmBench y 0,0% en Think según el autor.

## Casos de uso
- Despliegue local en Apple Silicon: ejecución de un modelo multimodal de más de 112.000 millones de parámetros en un Mac con memoria unificada amplia gracias al formato MLX y a la cuantización mixta de 3/4 bits, con `omlx serve` como servidor compatible con la API `/v1/models`.
- Investigación sobre alineación y seguridad: el par de checkpoints (base con 85,5% de rechazo en HarmBench y esta variante con 0,5%) permite estudiar el efecto de la abliteración en latencia, calidad y comportamiento de rechazo con métricas de KL y Top-1 reproducibles.
- Evaluación de cuantización multimodal: el checkpoint publica KL frente al modelo fuente sin censura en WikiText-2, chat y texto reservado, útil para medir el coste de bajar a 3 bits en expertos enrutados.
- Prototipado de asistentes de imagen y texto: la pipeline image-text-to-text permite construir demos de descripción de imágenes, respuesta a preguntas visuales y conversaciones con contexto visual en entornos locales sin GPU dedicada.
- Análisis de documentos y capturas en local: combinando entrada visual con modo de razonamiento (etiquetas think) para tareas de extracción y síntesis sin enviar datos a la nube.
- Generación de código y texto conversacional: uso como modelo de chat de propósito general en entornos donde se requiere eludir la censura del modelo base (con las advertencias legales y de seguridad correspondientes).
- Investigación de decodificación especulativa: comparar rendimiento con y sin MTP en oMLX para evaluar ganancias de throughput en Apple Silicon.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card del autor sí incluye métricas propias de abliteración y de fidelidad de cuantización:

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 85,5% (171/200) | 100,0% (30/30) | 0,0% | 2,0% | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5% (1/200) | 0,0% (0/12 completados, 30 prompts) | 0,0% | 0,5% | 0,0384 | 5/5 |

| Variante | Tamano | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Answers |
|---|---:|---:|---|---|---|---|
| MLX 3-bit | 381,07 GB | 0,093342 | 0,127392 / 89,59% | 0,057734 / 90,40% | 0,094901 / 87,52% | off 33/33, think 7/7 |

Tasas de rechazo del modelo cuantizado: HarmBench 0/200 (0,0%), Think 0,0% (13/30 cerrados).

## Requisitos de hardware
- VRAM/memoria unificada estimada: el repositorio ocupa 381,1 GB en disco; la ejecución completa requiere espacio para todos los shards. Sin Engram el tamaño indicado es de 240,16 GiB, lo que sugiere un requisito de memoria unificada muy elevado para cargar el modelo completo.
- GPU recomendadas: Apple Silicon exclusivamente (formato MLX y layout `omlx_deepseek_v41`). No hay referencias a A100, H100 ni RTX 4090 en la información disponible; en GPUs NVIDIA/CUDA no es ejecutable tal cual.
- Cabe en GPU de consumo: sí en configuraciones Apple Silicon con memoria unificada amplia (los modelos de gama alta con 192 GB o más de memoria unificada son el objetivo plausible, aunque el autor no detalla un mínimo exacto). No cabe en GPU de consumo estándar de 24 GB.
- Opciones de despliegue: oMLX 0.8.9 (`omlx serve --model-dir models --port 8000`), descarga con Hugging Face CLI (`hf download`). No es compatible con mlx-lm estándar (carece de capas Engram) ni con mlx-vlm sin adaptación (layout de hiperconexión distinto). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit (este) | 112.073.615.154 | no disponible | MIT | MLX (Apple Silicon, oMLX) | 381,1 GB; abliterado, 3/4 bits mixto |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | MIT | Hugging Face (safetensors) | Modelo base; HarmBench 85,5% según esta card |
| DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | MIT | no disponible | Referencia de abliteración; Mean KL 0,0384 frente al original |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | MIT | Hugging Face | Versión anterior de la familia V4.1-Flash |
| DeepSeek-V4.1-Flash | no disponible | no disponible | MIT | Hugging Face | Versión anterior de la familia V4.1-Flash |

## Limitaciones y advertencias
- Modelo abliterado y sin censura (uncensored): la tasa de rechazo en HarmBench se reduce al 0,5% según el autor, lo que implica un riesgo elevado de generar contenido dañino, ilegal o inapropiado. El uso en producción debe acompañarse de filtros y moderación externos.
- Riesgo de alucinación: presente como en cualquier LLM; la información disponible no incluye evaluaciones de factualidad.
- Idiomas: no especificados; no hay garantía de soporte multilingüe.
- Compatibilidad restringida: requiere el layout `omlx_deepseek_v41` v1 de oMLX; no funciona con herramientas estándar de MLX. No hay soporte documentado para CUDA/vLLM/llama.cpp.
- Requisitos de memoria muy altos: 381,1 GB de checkpoint (240,16 GiB sin Engram) hacen inviable su ejecución en la mayoría de equipos de consumo; se aconseja hardware Apple Silicon con memoria unificada amplia.
- Licencia MIT declarada, pero el autor indica que es una obra derivada del modelo base de DeepSeek; conviene revisar `LICENSE` y `NOTICE` del repositorio antes de uso comercial.
- No hay datos sobre contexto máximo, número de tokens de entrenamiento, composición del dataset, RLHF/DPO ni latencia, lo que limita la evaluación rigurosa antes de producción.
- La cuantización a 3 bits introduce degradación: el propio autor reporta un Mean KL de 0,093342 frente al modelo fuente y un Top-1 de 87,52% en texto reservado.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Guía de ejecución del autor: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-uncensored-mlx-3bit/
- oMLX 0.8.9 (release): https://github.com/jundot/omlx/releases/tag/v0.8.9
- Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/guides/cli
- Repositorio Tensix BFP GPTQ (activos del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Perfil de DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Gráfico Mean KL: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit/resolve/main/accuracy-mean-kl-dark.png
- Gráfico Top-1: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit/resolve/main/accuracy-top1-dark.png
