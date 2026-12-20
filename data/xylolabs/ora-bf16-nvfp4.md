# Xylolabs/Ora-BF16-NVFP4

## Resumen

Ora-BF16-NVFP4 es una versión cuantizada en formato NVFP4 (FP4 E2M1) del modelo Amazon-FAR/Ora-BF16, publicada por Xylolabs. Ora es un modelo visión-lenguaje-acción (VLA) de 9B parámetros construido sobre Qwen3.5-9B que razona en texto y controla dos brazos robóticos a 30 Hz. Esta variante aplica cuantización ModelOpt NVFP4 a las 248 proyecciones lineales del decodificador de texto en sus 32 capas, dejando intactos el codificador visual, los embeddings, el lm_head, las normalizaciones y los ficheros del tokenizador de acciones.

La relevancia de esta ficha radica en que combina un modelo robótico multimodal con una cuantización agresiva de 4 bits pensada para acelerar la inferencia en GPUs NVIDIA con soporte NVFP4 (como H200 o Blackwell), reduciendo el tamaño del checkpoint a 8.938 GB. El modelo hereda la licencia Apache 2.0 del modelo base y está orientado a despliegues conversacionales de robótica que requieren control de acción en tiempo real junto con razonamiento en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal visión-lenguaje-acción basado en Qwen3.5-9B (decodificador de 32 capas) |
| Parametros totales | 9B (según model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1) con grupo de 16 en las 248 proyecciones lineales del decodificador; W4A16 y W4A4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Ora-BF16-NVFP4 es una cuantización del checkpoint Amazon-FAR/Ora-BF16 (revisión `88b958391a`), que a su vez es un export en BF16 sin cuantizar de la política Ora basada en Qwen3.5-9B. El modelo combina un codificador visual (333 tensores, no cuantizados) con un decodificador de texto de 32 capas cuyas 248 proyecciones lineales se han cuantizado a ModelOpt NVFP4 con grupo de 16 y escalas por bloque (`weight`, `weight_scale`, `weight_scale_2`, `input_scale`). Los embeddings, el lm_head, las normas y el tokenizador de acciones de Ora permanecen sin modificar.

La calibración se realizó sobre un corpus multilingüe de texto, código y chat de 128x512 sin solapamiento con los conjuntos de evaluación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si hubo fases de RLHF o DPO en el modelo base. La innovación técnica destacable es la cuantización NVFP4 a nivel de proyección con dos modos de precisión (W4A16 y W4A4), que permite ejecutar el modelo en GPUs con aceleración FP4 manteniendo una concordancia Top-1 superior al 91% frente al checkpoint BF16.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural (hereda las capacidades del decodificador Qwen3.5-9B).
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante el codificador visual intacto.
- Control de acciones robóticas: el modelo emite tokens de acción para dos brazos robóticos a 30 Hz.
- Razonamiento multimodal: combina observaciones visuales con texto para planificar y ejecutar acciones.
- Soporte conversacional multi-turno (etiqueta `conversational`).
- Capacidades de agente VLA (vision-language-action) para robótica.
- No se ha documentado soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Control de robots manipuladores: el modelo puede generar comandos de acción para dos brazos robóticos a 30 Hz a partir de observaciones de cámara y texto, siendo adecuado para tareas de manipulación en entornos controlados.
- Automatización de laboratorio: integrado en un bucle de percepción-acción, el modelo interpreta instrucciones en lenguaje natural y observaciones visuales para ejecutar tareas repetitivas con brazos robóticos.
- Asistente robótico conversacional: gracias a su naturaleza conversacional y multimodal, puede atender consultas en lenguaje natural mientras controla el robot, útil en entornos de atención al público o domésticos.
- Prototipado de políticas VLA: investigadores pueden usar el checkpoint cuantizado para evaluar políticas robóticas en GPUs con soporte NVFP4 sin necesidad de disponer de BF16 completo, reduciendo el tamaño a 8.938 GB.
- Evaluación de cuantización en robótica: el modelo sirve como referencia para medir el impacto de NVFP4 (W4A16 vs W4A4) en tareas de control de acción frente al checkpoint BF16.
- Despliegue en entornos de inferencia con vLLM: el modelo se sirve con `vllm serve Xylolabs/Ora-BF16-NVFP4 --quantization modelopt_fp4`, adecuado para pipelines de robótica que requieren baja latencia en GPUs NVIDIA modernas.
- Investigación en razonamiento multimodal: el decodificador de texto puede emplearse para tareas de image-text-to-text en las que se requiera un modelo de 9B con cuantización de 4 bits.

## Benchmarks y rendimiento

Los únicos datos de benchmarks publicados comparan las variantes NVFP4 frente al checkpoint BF16 en PyTorch sobre NVIDIA H200, midiendo divergencia KL y concordancia Top-1 en tres conjuntos (WikiText-2 80x512, chat-templated 39x512 y held-out 40x512):

| Build | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL | Mean Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 8.938 GB | 0.029963 | 92.05% | 0.030679 | 92.50% | 0.024932 | 91.04% | 0.028525 | 91.86% | 5/7 |
| Xylolabs NVFP4 (W4A4) | 8.938 GB | 0.084153 | 86.90% | 0.078001 | 87.73% | 0.074749 | 84.66% | 0.078968 | 86.43% | 5/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 8.938 GB en disco; se requiere VRAM adicional para el codificador visual, el tokenizador de acciones y las cachés de atención. No se especifica un valor exacto de VRAM en la información disponible.
- GPU recomendadas: NVIDIA H200 (usada para la evaluación de precisión). El formato NVFP4 requiere GPUs con soporte de aceleración FP4 (arquitecturas Blackwell o posteriores); no se garantiza funcionamiento en GPUs sin soporte NVFP4.
- Cabe en GPU consumer: no disponible. No se confirma compatibilidad con RTX 4090 u otras GPUs consumer sin aceleración FP4 nativa.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando documentado). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El modelo base controla robots a 30 Hz, pero no se publican cifras de latencia para esta variante cuantizada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ora-BF16-NVFP4 | 9B | no disponible | Mean Top-1 91.86% (W4A16) frente a BF16 | Apache 2.0 | Hugging Face (0 descargas) |
| Amazon-FAR/Ora-BF16 | 9B | no disponible | Referencia BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de Qwen3.5-9B ni de otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce divergencia frente al BF16: el modo W4A4 reduce la concordancia Top-1 a 86.43% (frente a 91.86% en W4A16), lo que puede afectar a tareas robóticas sensibles.
- El modelo está diseñado para GPUs con soporte NVFP4; en hardware sin aceleración FP4 el rendimiento puede degradarse o no ser viable.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de esta variante.
- El modelo base es un VLA robótico; su uso en producción con robots reales requiere validación de seguridad y no debe asumirse comportamiento fiable fuera de los dominios evaluados.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE y la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.
- El tamaño del repo (9.1 GB) y el checkpoint (8.938 GB) son coherentes con un modelo de 9B en 4 bits, pero no se verifica el recuento de parámetros.
- No se documentan capacidades de tool calling, agentes multi-paso ni modo thinking en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Revisión upstream: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713
- Repositorio GitHub upstream: https://github.com/amazon-far/Ora
- Web del proyecto: https://ora-omni.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Colección de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Repositorio de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: https://huggingface.co/Xylolabs/Ora-BF16-NVFP4/blob/main/BENCHMARKS.md
- CSV de precisión: https://huggingface.co/Xylolabs/Ora-BF16-NVFP4/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/Ora-BF16-NVFP4/blob/main/MANIFEST
