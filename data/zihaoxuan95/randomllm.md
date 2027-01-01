# zihaoxuan95/randomllm

## Resumen

RandomLLM v1 es un paquete de checkpoints de inferencia publicado por el autor zihaoxuan95 (repositorio GitHub asociado: zihaoxuan/randomllm-v1) que acompaña al artículo «RandomLLM: How Little Randomness Does a Strong Lottery Ticket Need?» (ICLR 2027). El bundle reúne 24 modelos principales: 16 variantes RandomLLM con rangos 1, 2, 4 y 8, cuatro baselines TicketLLM y cuatro baselines densos LLaMA, repartidos en cuatro escalas (0.110B, 0.335B, 0.7B/0.729B y 3B). El conjunto completo de pesos ocupa 40.04 GB.

El modelo aborda la pregunta de cuánta aleatoriedad necesita un strong lottery ticket: en lugar de entrenar pesos densos, RandomLLM combina una fuente aleatoria compartida en FP32 con máscaras empaquetadas de 2 bits, de modo que el checkpoint almacena únicamente las máscaras y reconstruye los pesos efectivos en tiempo de carga. Es relevante ahora porque ofrece una metodología reproducible de compresión y poda estructural con evaluación unificada y libre de fugas (Split C), además de un manifiesto (`manifest.json`) que permite descargar un solo checkpoint en vez de los 40 GB completos.

No se dispone de información sobre el pipeline declarado, la licencia, los idiomas soportados ni la longitud de contexto en los metadatos de Hugging Face ni en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo LLaMA (baselines densos y variantes con máscaras empaquetadas de 2 bits) |
| Parámetros totales | Cuatro escalas: 0.110B, 0.335B, 0.7B (configuración 0.729B) y 3B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Máscaras empaquetadas de 2 bits con fuente aleatoria compartida en FP32; inferencia en FP32 con autocast bf16 (`amp_bf16`) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `model.pt` para baselines densos y `packed.pt` para modelos enmascarados (formato Composer/PyTorch, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Los checkpoints siguen la arquitectura LLaMA en cuatro escalas (0.110B, 0.335B, 0.7B/0.729B y 3B). Los baselines densos almacenan pesos convencionales en `model.pt`. Las variantes TicketLLM y RandomLLM aplican máscaras de poda; en RandomLLM la máscara se empaqueta a 2 bits y los pesos efectivos se materializan a partir de una fuente aleatoria compartida reconstruida en FP32, con rangos configurables de 1, 2, 4 y 8 mediante `variables.rank` en los overlays `scripts/train/yamls/overlays/{ticketllm,randomllm}.yaml`. El cargador `mask_io.load_v1` verifica los hashes de los ficheros antes de reconstruir los pesos.

El entrenamiento se realizó con Composer y LLM Foundry (entorno indicado en el repositorio). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La evaluación se realiza sobre el split retenido unificado Split C (33 MB), publicado como dataset independiente, con un evaluador en `amp_bf16` que descarga solo los checkpoints solicitados.

## Capacidades

- Modelado de lenguaje autorregresivo (tag `language-modeling`), en el rango de 0.110B a 3B parámetros.
- Poda estructural mediante máscaras de 2 bits con fuente aleatoria compartida (RandomLLM) y comparación frente a TicketLLM y baselines densos.
- Rangos de máscara configurables (1, 2, 4 y 8) para estudiar el compromiso entre compresión y calidad.
- Evaluación reproducible con el script `scripts/eval/eval_hf_release.py` sobre Split C.
- Carga selectiva de checkpoints mediante `snapshot_download` y `manifest.json`.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio o modo de pensamiento.

## Casos de uso

- Investigación en lottery tickets y poda: reproducir los resultados del artículo comparando RandomLLM con TicketLLM y LLaMA denso en las cuatro escalas, usando el evaluador unificado sobre Split C.
- Estudio de compresión de checkpoints: medir cuánto ocupa un modelo cuando se almacenan solo máscaras de 2 bits más una fuente aleatoria compartida, frente a un `model.pt` denso.
- Experimentos de ablación sobre el rango de máscara: entrenar o evaluar configuraciones con `variables.rank` en 1, 2, 4 y 8 para trazar la curva calidad-compresión.
- Benchmarking metodológico: usar los cuatro baselines densos LLaMA como referencia controlada en experimentos de poda con el mismo tokenizador y configuración.
- Reproducibilidad de resultados académicos: descargar un único checkpoint (por ejemplo, `0.335B-r4`) con `snapshot_download` y ejecutar la inferencia con `mask_io.load_v1` verificando hashes.
- Validación de infraestructura de evaluación: probar pipelines de evaluación en `amp_bf16` con autocast y precisión FP32 en matmul (`torch.set_float32_matmul_precision("highest")`) antes de escalar a modelos mayores.
- Docencia y formación: ilustrar el concepto de strong lottery ticket con modelos pequeños (0.110B, 0.335B) que caben en una GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una tabla principal de 24 modelos y un evaluador sobre Split C, pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. La model card indica que el uso de memoria en GPU incluye los pesos expandidos, es decir, la reconstrucción completa de los pesos efectivos a partir de las máscaras de 2 bits.
- El bundle completo ocupa 40.04 GB en disco; cada checkpoint individual se descarga por separado con `manifest.json`.
- GPU recomendadas: no disponibles. El ejemplo de la model card asume un único dispositivo CUDA para el modelo 0.335B de rango 4.
- Encaje en GPU consumer: no confirmado en la información disponible; por escala (0.110B a 3B) los modelos pequeños serían candidatos, pero no hay datos de VRAM medidos.
- Opciones de despliegue: el flujo soportado es Composer y LLM Foundry con PyTorch (`model.pt`/`packed.pt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato no es safetensors ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RandomLLM v1 (este paquete) | 0.110B / 0.335B / 0.7B / 3B | No disponible | No disponible | No disponible | Hugging Face (24 checkpoints, 40.04 GB) |
| TicketLLM (baseline incluido) | 0.110B / 0.335B / 0.7B / 3B | No disponible | No disponible | No disponible | Incluido en el mismo repositorio |
| LLaMA denso (baseline incluido) | 0.110B / 0.335B / 0.7B / 3B | No disponible | No disponible | No disponible | Incluido en el mismo repositorio |

No se dispone de datos de rendimiento ni de licencia para establecer comparaciones cuantitativas con modelos externos de la misma categoría.

## Limitaciones y advertencias

- No se especifica licencia: el uso comercial queda sin autorización explícita y debe consultarse con el autor antes de cualquier despliegue productivo.
- No se declaran idiomas soportados; el comportamiento multilingüe es desconocido.
- No se indica la longitud de contexto, dato crítico para aplicaciones de contexto largo.
- Los ficheros `packed.pt` omiten las puntuaciones de máscara en coma flotante: para reanudar entrenamiento hay que conservar los checkpoints de entrenamiento originales.
- La memoria en GPU incluye los pesos expandidos, por lo que el ahorro de disco de las máscaras de 2 bits no se traduce necesariamente en ahorro de VRAM durante la inferencia.
- El formato de pesos es específico de Composer/LLM Foundry y requiere el código del repositorio y `mask_io.py`; no es directamente compatible con stacks de inferencia estándar.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, y los checkpoints se publicaron en diciembre de 2026: se trata de artefactos de investigación sin validación comunitaria extensa.
- Los resultados del artículo están pendientes de revisión (ICLR 2027); las afirmaciones de rendimiento deben verificarse de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zihaoxuan95/randomllm
- Manifiesto de ficheros: https://huggingface.co/zihaoxuan95/randomllm/blob/main/manifest.json
- Código: https://github.com/zihaoxuan/randomllm-v1
- Dataset de evaluación (Split C): https://huggingface.co/datasets/zihaoxuan95/randomllm-heldout-c
- Artículo citado: «RandomLLM: How Little Randomness Does a Strong Lottery Ticket Need?» (ICLR 2027); no se proporciona URL del paper en la información disponible.
