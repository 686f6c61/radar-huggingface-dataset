# wh-wh-wh/Qwen3.8-27B-gguf-train-agent-lora

## Resumen

Qwen3.8-27B-gguf-train-agent-lora es un adaptador LoRA de rango 16 publicado por el usuario wh-wh-wh, entrenado directamente sobre una versión cuantizada en GGUF (AD-IQ1_M) del modelo Qwen/Qwen3.8-27B mediante Unsloth con la opción `gguf_packed=True`. El objetivo del experimento es demostrar que es viable aplicar entrenamiento LoRA sobre una base fuertemente cuantizada sin fundir ni descomprimir los pesos, obteniendo además una mejora medible en tareas de agentes con llamadas a herramientas multi-turno.

El adaptador se entrenó con secuencias de 8.192 tokens, `assistant_only_loss` y un presupuesto de 79.691.776 parámetros entrenables repartidos sobre las proyecciones `q,k,v,o` y `gate,up,down` de las 64 capas del modelo base. El repositorio (0,5 GB) incluye únicamente los pesos del adaptador en safetensors y en GGUF f16, junto con los scripts de entrenamiento y exportación; no contiene la base.

Su relevancia ahora es metodológica: valida una ruta de personalización de bajo coste de VRAM (pico de ~18,75 GB durante el entrenamiento en una RTX 2080 Ti de 22 GB) para modelos de 27B densos, algo hasta ahora poco documentado en configuraciones de cuantización extrema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer denso de 64 capas (48 GDN + 16 full attention, arquitectura qwen35) |
| Parametros totales | No disponible para el adaptador; base de 27B; 79.691.776 parámetros entrenables en la LoRA (r=16, alpha=16) |
| Parametros activos | No aplica (modelo base denso) |
| Longitud de contexto | 8.192 durante el entrenamiento; inferencia con `-c 131072` según el comando de ejemplo |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (PEFT) y GGUF f16; el base de referencia se usa en AD-IQ1_M; `--cache-type-k q4_0 --cache-type-v q4_0` en el ejemplo |
| Idiomas soportados | No disponible |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE, SPDX: LicenseRef-MITNC-1.0) para el adaptador; base Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA), GGUF f16 (LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer denso de 27B con arquitectura qwen35, compuesta por 64 capas con atención híbrida: 48 capas de tipo GDN y 16 capas de atención completa. La LoRA cubre los módulos `{q,k,v,o}_proj` y `{gate,up,down}_proj` en todas las capas. Se entrenó con Unsloth GGUF packed LoRA (`gguf_packed=True`), sin fusionar la base, sobre la cuantización AD-IQ1_M de AtomicChat/Qwen3.8-27B-GGUF. Configuración: r=16, alpha=16, dropout 0, secuencia 8.192, `assistant_only_loss`, `packing=False`, optimizador `adamw_torch_fused`, LR 1e-4 con cosine y warmup 10, batch efectivo de 4, gradient checkpointing, fp32 forzado por Unsloth sobre sm75 (capas GDN protegidas por FORCE_FLOAT32) y 982 pasos para una época. La exportación usó `save_pretrained_gguf(..., save_method="lora", quantization_method="f16")`.

El entrenamiento se realizó en una NVIDIA GeForce RTX 2080 Ti de 22 GB con pico de ~18,75 GB y una media de ~119 s/it, sobre Windows, Python 3.12, PyTorch 2.14.1+cu132, CUDA 13.2, Triton 3.7.1, Unsloth 2026.12.9 y Transformers 5.24.0. El repositorio incluye dos parches para habilitar la combinación GGUF packed + PEFT (`patch_gguf_embedding.py` y `patch_peft_gguf.py`) y el comando de servicio en llama-server con KV cache cuantizado en q4_0, decodificación especulativa draft-mtp y DRY (multiplier 0,8, base 1,75).

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.8-27B.
- Llamada a herramientas (tool calling / function calling) en conversaciones multi-turno, área donde el autor reporta la mejora principal frente al base.
- Ejecución de tareas de agente con varios pasos de razonamiento y uso de herramientas encadenadas.
- Compatibilidad nativa con llama.cpp (`--lora`, `--jinja`, `--chat-template-file`, `--reasoning-format none`).
- Soporte de decodificación especulativa draft-mtp y penalización DRY desde el servidor.
- Entrenamiento adicional de adaptadores sobre la base cuantizada sin recomputar pesos.
- Capacidades multilingües: no disponibles en la documentación del repositorio.

## Casos de uso

- Agentes de soporte técnico con múltiples herramientas: una ventana de hasta 131.072 tokens en llama-server permite mantener un historial largo con llamadas a APIs de tickets, estado de pedidos y documentación, y la LoRA mejora la tasa de éxito de las secuencias de tool calling.
- Orquestación de agentes en un entorno local de bajo coste: el adaptador funciona sobre la cuantización AD-IQ1_M, por lo que puede servirse en una GPU de gama media sin necesidad de cargar el modelo de 27B en fp16.
- Despliegue en llama.cpp con KV cache cuantizado (q4_0) para servidores con memoria limitada: la combinación de `--cache-type-k q4_0 --cache-type-v q4_0` y `--kv-unified` reduce el consumo manteniendo el contexto largo.
- Servicio multi-cliente con `-np 3` y `--cont-batching`: permite atender tres peticiones concurrentes con batching continuo, adecuado para backends internos de asistentes.
- Prototipado de ajuste fino sobre modelos cuantizados: los scripts `train.py` y `export_lora_gguf.py` sirven de plantilla reproducible para otras tareas de dominio con secuencias de 8.192 tokens.
- Integración en pipelines de generación de código asistida por herramientas: `assistant_only_loss` entrena solo las respuestas del asistente, lo que resulta adecuado para adaptar el modelo a formatos de salida estructurados de un IDE o de un ejecutor de scripts.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. El autor menciona que, en una evaluación propia de tareas de agente con herramientas multi-turno, el adaptador supera al base en tasa de aprobación y que es la mayor ganancia entre tres LoRA entrenados a 8K, pero no se incluyen cifras ni nombre de la suite.

Por otra parte, la única métrica de rendimiento publicada es de entrenamiento: pico de ~18,75 GB de VRAM y ~119 s/it en una RTX 2080 Ti (22 GB, sm75).

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma directa; depende del tamaño del base (27B) y de la cuantización elegida (AD-IQ1_M en el ejemplo del autor).
- VRAM para entrenamiento: ~18,75 GB de pico con la configuración descrita (r=16, secuencia 8.192, grad_accum 4, fp32, gradient checkpointing).
- GPU recomendadas: RTX 2080 Ti 22 GB es la plataforma donde se validó el entrenamiento. Para inferencia del base de 27B en cuantizaciones bajas cabe en tarjetas de 16-24 GB; para fp16 se necesita ≥54 GB.
- Cabe en GPU de consumo: sí, en GPUs con ≥16 GB con cuantizaciones agresivas; el adaptador en sí es de tamaño reducido (r=16 sobre 64 capas) y apenas añade huella.
- Opciones de despliegue: llama.cpp / llama-server (comando del README con `--lora`, `--jinja`, chat template y decodificación especulativa draft-mtp); vLLM, TGI y Ollama no están mencionados en la documentación.
- Latencia y throughput: no disponibles; el ejemplo usa `-np 3`, batching continuo y flash attention (`-fa on`) pero no se publican métricas.
- Requisitos software en entrenamiento: Unsloth 2026.12.9, Transformers 5.24.0, PyTorch 2.14.1+cu132, CUDA 13.2, Triton 3.7.1, Python 3.12, Windows.

## Comparativa con modelos similares

| Modelo | Tipo | Ámbito donde se aplica | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-gguf-train-agent-lora (este) | LoRA r=16 sobre base cuantizada AD-IQ1_M | Base Qwen/Qwen3.8-27B (apache-2.0) | MITNC-1.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B | Modelo base denso 27B | Sin adaptador | Apache-2.0 | Hugging Face |
| AtomicChat/Qwen3.8-27B-GGUF | Cuantizaciones GGUF del mismo base (incluye AD-IQ1_M) | Base cuantizada | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la información proporcionada, por lo que no es posible establecer diferencias de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El adaptador se entrenó sobre una cuantización AD-IQ1_M, no sobre los pesos originales en fp16/bf16; su comportamiento fuera de esa base cuantizada no está documentado.
- Secuencia de entrenamiento de 8.192 tokens: más allá de ese rango la LoRA no ha sido adaptada, aunque se anuncie servicio con 131.072 con KV cache cuantizado.
- Entrenamiento de una sola época (982 pasos) con `packing=False` y grad_accum 4; el autor no publica evaluaciones fuera de su propia prueba.
- Licencia MITNC-1.0 con cláusula no-Anthropic: prohibido a Anthropic, PBC y afiliados cualquier uso (entrenamiento, evaluación, generación de datos); las obras derivadas deben heredar la cláusula. Cualquier uso comercial por terceros distintos está permitido según el texto.
- El repositorio solo contiene el adaptador y los scripts: no incluye la base; es obligatorio descargar `Qwen/Qwen3.8-27B` o la cuantización de `AtomicChat/Qwen3.8-27B-GGUF` con licencia propia.
- Los scripts de entrenamiento y exportación se distribuyen "descomentados" y requieren dos parches (memmap de embeddings y GGUF packed con PEFT), lo que reduce la reproducibilidad directa.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; sin validación externa de terceros.
- Depende de versiones concretas de Unsloth y Transformers; el propio autor documenta que Unsloth fuerza fp32 para qwen3_5 en sm75, lo que limita el rendimiento y la portabilidad.
- Riesgo de alucinación en tareas de agentes no cuantificado: no se publican métricas de tasa de error ni de uso incorrecto de herramientas.
- Idiomas soportados no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wh-wh-wh/Qwen3.8-27B-gguf-train-agent-lora
- Base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Base cuantizada usada para el entrenamiento: https://huggingface.co/AtomicChat/Qwen3.8-27B-GGUF
- Licencia (archivo dentro del repo): https://huggingface.co/wh-wh-wh/Qwen3.8-27B-gguf-train-agent-lora/blob/main/LICENSE
- Herramienta de entrenamiento referida: Unsloth (no se aporta URL en la información disponible)
- Runtime de inferencia referido: llama.cpp (no se aporta URL en la información disponible)
