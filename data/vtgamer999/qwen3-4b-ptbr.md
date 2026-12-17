# Vtgamer999/Qwen3-4B-PTBR

## Resumen

Qwen3-4B-PTBR es un ajuste fino (fine-tune) mediante QLoRA del modelo Qwen/Qwen3-4B-Instruct-2507, realizado por el usuario Vtgamer999 y publicado en Hugging Face. Su objetivo es adaptar el modelo base a portugués de Brasil para conversación, escritura creativa y roleplay, manteniendo un tamaño de 4.000 millones de parámetros que permite ejecutarlo en portátiles convencionales mediante cuantización GGUF Q4_K_M (aproximadamente 2,5 GB en disco).

El modelo hereda la arquitectura transformer del Qwen3-4B-Instruct-2507, con modo "non-thinking" activado por defecto (el template se renderiza con `enable_thinking=False`). El ajuste se realizó sobre un conjunto de datos SFT en portugués de Brasil procedente de múltiples fuentes (Canarim-Instruct, evol-instruct-portuguese, oasst2, orpo-dpo-mix, aurora-dataset-roleplay, entre otras), con filtros de deduplicación, longitud máxima de 2048 tokens y eliminación de recusas genéricas.

La relevancia de este modelo radica en que ofrece una opción ligera y desplegable localmente para aplicaciones en portugués de Brasil, con artefactos listos para Ollama, LM Studio y llama.cpp, además de un adaptador LoRA para uso con Transformers. Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, y su licencia es personalizada ("apache-2.0-com-dados-mistos"), lo que requiere revisión antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507, modo non-thinking) |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento corta a 2048 tokens; el modelo base Qwen3-4B-Instruct-2507 soporta contexto mayor, pero no se especifica en la ficha) |
| Tipos de cuantizacion | GGUF Q4_K_M (~2,5 GB), GGUF Q8_0 (opcional), QLoRA 4-bit nf4 (durante entrenamiento) |
| Idiomas soportados | Portugués (pt, pt-BR) |
| Licencia | "apache-2.0-com-dados-mistos" (licencia personalizada, etiquetada como "other") |
| Formato de pesos | GGUF (Q4_K_M, Q8_0), adaptador LoRA (safetensors presumiblemente), tokenizer y chat template |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3-4B-Instruct-2507, un transformer de 4.000 millones de parámetros en modo non-thinking. El ajuste se realizó con QLoRA en 4 bits (nf4, double quantization), con rango LoRA r=32, alpha=64, dropout 0,05 aplicado a los módulos `q`, `k`, `v`, `o`, `gate`, `up` y `down`. Se entrenó durante 2 épocas con tasa de aprendizaje 1,5e-4 (cosine), warmup del 3%, un ejemplo por GPU con acumulación de 16, `adamw_8bit` y gradient checkpointing. La pérdida se calculó únicamente sobre los tokens del asistente.

Los datos SFT en portugués de Brasil provienen de: `dominguesm/Canarim-Instruct-PTBR-Dataset` (5k filtrados), `FreedomIntelligence/evol-instruct-portuguese` (2k), `OpenAssistant/oasst2` subconjunto pt-BR (500), `BornSaint/orpo-dpo-mix-40k_portuguese` columna `chosen` (1k), `traderpedroso/PTBR-Opus-4.6-Reasoning-chatml` solo respuesta final sin bloque de razonamiento (1,2k), `wilsondesouza/aurora-dataset-roleplay-ptbr` (1,2k), `marcosremar2/pt-br-roleplay` (1,2k) y `BornSaint/dreamer_storyteller_portuguese` (hasta 500). Se aplicaron filtros de deduplicación, límites de longitud por turno y conversación, corte a 2048 tokens, eliminación de recusas genéricas y de marcadores de chat especiales crudos.

La exportación se realizó mediante merge en fp16, conversión con `convert_hf_to_gguf.py` y cuantización con `llama-quantize` a Q4_K_M (y Q8_0 opcional). El modo thinking está desactivado deliberadamente, ya que la base 2507 es non-thinking.

## Capacidades

- Generación de texto en portugués de Brasil con mayor adherencia al idioma, tono y estilo que el modelo base.
- Escritura creativa y roleplay, con datos específicos de roleplay en portugués de Brasil.
- Conversación multi-turno (el template de chat se renderiza sin bloque de razonamiento).
- Razonamiento y código: heredados del modelo base Qwen3-4B-Instruct-2507, aunque con el techo de razonamiento del base.
- Soporte de tool calling / function calling: heredado del modelo base (no se detalla en la ficha).
- Capacidades multilingües: limitadas al portugués según la ficha (idioma declarado: pt).
- Modo thinking: desactivado de forma explícita (`enable_thinking=False`).

## Casos de uso

- Asistente conversacional en portugués de Brasil para atención al cliente: el modelo puede gestionar conversaciones multi-turno con un tono natural en pt-BR, y su tamaño de 4B permite desplegarlo en hardware modesto con Ollama o llama.cpp.
- Roleplay y ficción interactiva: el ajuste incluye datos específicos de roleplay en portugués de Brasil, lo que lo hace adecuado para personajes consistentes y narrativa creativa con temperatura 0,9–1,0.
- Escritura creativa y generación de historias: los datasets de story-telling y roleplay en pt-BR permiten generar relatos y diálogos con estilo local.
- Despliegue local en portátiles: el GGUF Q4_K_M (~2,5 GB) se ejecuta en equipos consumer con Ollama, LM Studio o llama.cpp, sin necesidad de GPU dedicada.
- Prototipado rápido de aplicaciones en pt-BR: el adaptador LoRA y el tokenizer incluidos permiten cargar el modelo con Transformers y PEFT para experimentación en notebooks.
- Evaluación y ajuste reproducible: el repositorio incluye `colab_treino.ipynb`, `train_ptbr.py`, `eval_prompts.jsonl` (24 prompts de evaluación manual) y `requirements.txt`, lo que facilita reproducir el entrenamiento en una T4 de Colab gratuita.
- Fine-tuning adicional sobre el adaptador: al incluir el adaptador LoRA separado, se puede continuar el ajuste sobre el modelo base sin partir de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en disco para GGUF Q4_K_M; el consumo en VRAM depende de la longitud de contexto y del backend, pero es compatible con GPUs consumer de 6–8 GB.
- GPU recomendadas: T4 (usada para el entrenamiento), RTX 3060/4060 o superiores para inferencia cómoda; también funciona en CPU con llama.cpp.
- Cabe en GPU consumer: sí, en GPUs con 6 GB o más de VRAM para Q4_K_M; Q8_0 requiere más memoria.
- Opciones de despliegue: Ollama (con `Modelfile` incluido), LM Studio, llama.cpp (`llama-server -m Qwen3-4B-PTBR-Q4_K_M.gguf -c 8192`), Transformers + PEFT (con el adaptador LoRA).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-4B-PTBR (este) | 4B | No disponible (entrenamiento a 2048) | "apache-2.0-com-dados-mistos" (other) | Hugging Face, GGUF + LoRA |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible en la ficha | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (sugerido por el autor para subir el techo) | 8B | No disponible en la ficha | Apache 2.0 (presumible) | Hugging Face |
| Qwen/Qwen3-14B (sugerido por el autor) | 14B | No disponible en la ficha | Apache 2.0 (presumible) | Hugging Face |

El autor indica que, para subir el techo de razonamiento, se puede ejecutar el mismo pipeline con `BASE_MODEL=Qwen/Qwen3-8B` (cabe en T4), `Qwen/Qwen3-14B` (GPU 24 GB) o `Qwen/Qwen3-32B` (32 GB+). No se dispone de comparativas con otros fine-tunes en portugués de Brasil en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de 4B: el techo de razonamiento es el del modelo base; no es equivalente a modelos de mayor tamaño como ChatGPT o similares, según el propio autor.
- El modo thinking está desactivado de forma deliberada; no genera bloques de razonamiento explícito.
- El contexto de entrenamiento se corta a 2048 tokens; las secuencias más largas se descartan, lo que puede limitar el rendimiento en contextos extensos.
- La licencia es personalizada ("apache-2.0-com-dados-mistos", etiquetada como "other"); es necesario revisar los términos antes de uso comercial.
- El modelo está orientado exclusivamente al portugués de Brasil; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación inherente a modelos de 4B; se recomienda temperatura baja (0,3) para respuestas factuales.
- El repositorio tiene 0 descargas y 0 likes, y los archivos de pesos pueden no estar disponibles si la ejecución de Colab no se ha realizado; la ficha indica que, si los pesos no aparecen, hay que seguir la sección "Como treinar".
- No se han publicado benchmarks que validen el rendimiento del ajuste frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Vtgamer999/Qwen3-4B-PTBR
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Colab (referenciado en la ficha): https://colab.research.google.com
- Tokens de Hugging Face: https://huggingface.co/settings/tokens
