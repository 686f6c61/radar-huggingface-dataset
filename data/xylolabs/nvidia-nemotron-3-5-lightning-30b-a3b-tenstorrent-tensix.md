# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix

## Resumen

Este repositorio contiene una cuantización del modelo NVIDIA Nemotron-3.5 Lightning 30B-A3B, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitectura Blackhole). No se trata de un modelo nuevo, sino de una conversión de los pesos BF16 originales de NVIDIA a formatos de coma flotante en bloque (BFP4 y BFP8) empaquetados para el stack tt-metal/ttnn, de modo que puedan ejecutarse de forma nativa sobre hardware Tensix sin pasar por GPUs.

El modelo base es un transformer híbrido de tipo MoE (mezcla de expertos) con 30B parámetros totales y 3B activos por token, lo que lo sitúa en la categoría de modelos "lightning" pensados para inferencia de bajo coste. La cuantización reduce el peso empaquetado a 19,5 GB, frente a los 63,2 GB del repositorio completo, manteniendo una divergencia KL media de 0,0328 respecto al BF16 en 8.188 posiciones de texto en inglés y coreano.

La relevancia de esta ficha radica en que es una de las pocas conversiones públicas de un modelo de NVIDIA para aceleradores Tensix, un ecosistema emergente alternativo a CUDA. Incluye scripts de empaquetado y verificación, y reporta métricas de prefill y decodificación sobre un chip Blackhole de una placa p300c, lo que permite evaluar el rendimiento real en hardware no-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE (implementación NemotronHForCausalLM) |
| Parametros totales | 30B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (expertos enrutados), BFP8 (atención, Mamba-2 in/out, experto compartido), resto bf16/float32 |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (empaquetados para Tensix, carpeta `bfp4/`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina capas de atención con capas Mamba-2 (state space model), según se deduce de las referencias a "attention, Mamba-2 in/out" en la model card. La implementación en Transformers es `NemotronHForCausalLM`, disponible a partir de Transformers 5.23.0. La componente MoE tiene 30B parámetros totales con 3B activos, lo que reduce el coste computacional por token a aproximadamente una décima parte del total.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La model card de esta conversión no detalla el proceso de entrenamiento del modelo base, solo el proceso de cuantización: los tensores MTP (multi-token prediction) opcionales se excluyen y `num_nextn_predict_layers` se fija a cero. La innovación técnica destacable es el uso de coma flotante en bloque (block floating point) con formatos bfloat4_b y bfloat8_b propios de ttnn, empaquetados mediante las herramientas `pack_tensix.py` y `verify_grid.py` del proyecto tensix-bfp-gptq v0.1.0.

## Capacidades

- Generación de texto autoregresiva en seis idiomas (inglés, español, francés, alemán, italiano y japonés).
- Razonamiento y respuesta a instrucciones mediante plantilla de chat (`apply_chat_template`).
- Inferencia sobre NPU Tensix (Blackhole) con decodificación eager y sin MTP.
- Ejecución también en Transformers estándar con `dtype="bfloat16"` y `device_map="auto"`, lo que permite validar los pesos en GPU/CPU antes de desplegarlos en Tensix.
- Capacidad de verificación numérica: los scripts incluidos permiten comparar la salida en dispositivo con la de Transformers (30 de 32 tokens greedy idénticos, los otros 2 dentro de un paso de bfloat16).
- Soporte de tool calling, agentes o modos de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tensix para inferencia de bajo consumo: el modelo cuantizado ocupa 19,5 GB empaquetados y consume 46,6 W en decodificación sobre un chip Blackhole, lo que lo hace adecuado para entornos con restricciones energéticas donde una GPU no es viable.
- Validación de pipelines de cuantización: los scripts `pack_tensix.py` y `verify_grid.py` permiten comprobar que los pesos empaquetados coinciden bit a bit con los originales, útil para equipos que desarrollan sus propias conversiones BFP.
- Prototipado en Transformers antes de portar a Tensix: al poder cargarse con `AutoModelForCausalLM` en bfloat16, se puede evaluar la calidad del modelo en GPU estándar y después mover los mismos pesos al dispositivo.
- Generación de texto multilingüe en producción: con soporte para seis idiomas, puede emplearse en sistemas de atención al cliente o generación de contenido en europeo y japonés, siempre que el contexto requerido no supere el límite del modelo base (no documentado aquí).
- Investigación en eficiencia de MoE: los 3B parámetros activos sobre 30B totales permiten estudiar el equilibrio entre calidad y coste computacional en arquitecturas híbridas atención/Mamba-2.
- Benchmarking de aceleradores alternativos: sirve como carga de trabajo de referencia para comparar el rendimiento de Tensix Blackhole frente a GPUs en tareas de prefill y decode con prompts de 512 tokens.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip de placa p300c, batch 1, decodificación eager sin MTP, relojes de fábrica, media de 3 ejecuciones:

| Metrica | Valor |
|---|---|
| Prefill pp512 (tok/s) | 101 |
| Primer token con prompt de 512 tokens (ms) | 5.072,8 |
| Decode tg128 (tok/s) | 13,9 |
| Decode a profundidad 4096 (tok/s) | 11,1 |
| Potencia en decode (W) | 46,6 |
| KL media a BF16 | 0,0328 (8.188 posiciones, WikiText-2 test y Wikipedia coreana) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el objetivo es NPU Tensix; en GPU, los pesos empaquetados ocupan 19,5 GB, por lo que se necesita al menos 24 GB de VRAM para cargarlos en bfloat16 con overhead.
- GPU recomendadas: no especificadas en la información; para la validación en Transformers se sugiere una GPU con 24 GB o más (RTX 4090, A100, H100).
- Hardware objetivo: NPU Tenstorrent Blackhole (un chip de placa p300c), con TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0.
- Cabe en consumer GPU: no confirmado; el tamaño empaquetado de 19,5 GB sugiere que una RTX 4090 (24 GB) podría cargarlo, pero no hay datos de latencia en GPU.
- Opciones de despliegue: Transformers 5.23.0 (con `NemotronHForCausalLM`), tt-metal/ttnn para Tensix, herramientas `tensix-runner` y `tensix-bfp-gptq`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 101 tok/s y decode de 13,9 tok/s en Blackhole; primer token a 5.072,8 ms con prompt de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B (BF16) | 30B | 3B | no disponible | OpenMDW-1.1 | GPU |
| Este repositorio (BFP4 para Tensix) | 30B | 3B | no disponible | OpenMDW-1.1 | NPU Tensix Blackhole |
| Alternativas de 30B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad para comparar con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia media de KL de 0,0328 respecto al BF16; no es una copia exacta y puede degradar tareas sensibles a la precisión numérica.
- Los tensores MTP están excluidos y `num_nextn_predict_layers` se fija a cero, por lo que no se puede usar decodificación especulativa multi-token con estos pesos.
- El rendimiento reportado corresponde a un único chip Blackhole con batch 1 y relojes de fábrica; no hay datos de escalado multi-chip ni de batch mayor.
- La licencia OpenMDW-1.1 se hereda del modelo base; es necesario revisar sus términos para uso comercial, ya que la model card no detalla restricciones adicionales.
- No se documenta la longitud de contexto soportada, lo que impide planificar aplicaciones con ventanas largas.
- El repositorio tiene 155 descargas y 0 likes en el momento de la ficha, lo que indica una validación comunitaria muy limitada.
- Los sesgos conocidos del modelo base no se detallan en la información disponible.
- El riesgo de alucinación no se cuantifica en la model card; se debe evaluar empíricamente antes de usar en producción.
- La ejecución en Tensix requiere versiones muy concretas del stack (TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0), lo que limita la portabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramienta tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
