# Stelkzar/Uni-Merge-Qwen3.5-4B-General-10in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-4B-General-10in1-GGUF es la conversión a formato GGUF del modelo inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1, un modelo de 4.326.350.848 parámetros derivado de Qwen/Qwen3.5-4B. Lo publica el usuario Stelkzar en Hugging Face y está pensado para su uso con llama.cpp y otros runners compatibles con GGUF. La versión distribuida es solo de texto: no incluye proyector de visión (`mmproj`), únicamente los pesos del modelo de lenguaje.

El aporte principal de esta conversión es doble: por un lado, ofrece cuantizaciones Q8_0 y Q4_K_M listas para consumir en entornos de inferencia local; por otro, conserva la cabeza MTP (multi-token prediction) del modelo original (`blk.32.*`, `nextn_predict_layers = 1`, 15 tensores), lo que permite activar decodificación especulativa sin necesidad de un modelo borrador separado en los runners que lo soportan.

Es relevante para desarrolladores que quieren desplegar un modelo conversacional de ~4,3 mil millones de parámetros en hardware modesto con pesos derivados de Qwen3.5 y con capacidades de predicción multi-token. La conversión se hizo desde los safetensors bfloat16 originales con `llama-quantize` (build b13733), sin imatrix y sin reentrenamiento. La licencia es `other`, sujeta a los términos upstream, e incluye pesos de llamaindex/OCRia-1 con restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B; no se detalla variante concreta) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (file_type 7), Q4_K_M (file_type 15) |
| Idiomas soportados | inglés y chino (etiquetas `en`, `zh` oficiales del repo) |
| Licencia | other (`uni-merge-upstream-terms`, restricciones comerciales por OCRia-1) |
| Formato de pesos | GGUF |

Detalle de ficheros:

| Fichero | Tamano | Formato | SHA-256 |
|---|---|---|---|
| Uni-Merge-Qwen3.5-4B-General-10in1-Q8_0.gguf | 4,29 GiB (4.610.580.096 bytes) | Q8_0 GGUF | `850ba8cd09b6e2c24af60738f5bd10d4dea52f198fa4e4add6f4a613c1fa81a2` |
| Uni-Merge-Qwen3.5-4B-General-10in1-Q4_K_M.gguf | 2,62 GiB (2.815.894.560 bytes) | Q4_K_M GGUF | `e6a6c9be6fbb1475f7fa1f11b37369369592f1405716e2752183540ecd545887` |

## Arquitectura y entrenamiento

La arquitectura base es un transformer derivado de Qwen/Qwen3.5-4B, con 4.326.350.848 parámetros. Esta versión GGUF conserva la cabeza de predicción multi-token (MTP) del modelo original: 15 tensores con prefijo `blk.32.*` y `nextn_predict_layers = 1`. Esa cabeza permite activar decodificación especulativa integrada en runners compatibles, evitando la necesidad de cargar un draft model adicional.

No se ha reentrenado el modelo en esta conversión: los pesos se convirtieron desde los safetensors bfloat16 de inclusionAI y se cuantizaron con `llama-quantize` (build b13733). La cuantización Q4_K_M se aplicó desde BF16 sin matriz de importancia (imatrix). No hay detalles en la información disponible sobre dataset de entrenamiento, método de fusión (merge), volumen de tokens, ni sobre si se aplicaron RLHF o DPO. La model card remite al paper arXiv:2612.38977 para la lista completa de checkpoints fusionados, benchmarks y citación.

## Capacidades

- Generación de texto conversacional en inglés y chino (etiquetas `en`, `zh`).
- Modelo solo de texto: no incluye proyector multimodal (`mmproj`) ni capacidades de visión.
- Decodificación especulativa integrada mediante la cabeza MTP conservada, en runners que soporten multi-token prediction.
- Al ser un merge "10 in 1" de checkpoints generales, se orienta a tareas generales de lenguaje; no se detallan capacidades específicas de código, matemáticas o tool calling en la información disponible.
- Compatible con endpoints de inferencia estándar (`endpoints_compatible` como etiqueta del repo).
- No se documenta soporte explícito de function calling, agentes o razonamiento multi-paso en la model card.

## Casos de uso

- Asistente conversacional local en escritorio: el Q4_K_M de 2,62 GiB permite ejecutarlo en una GPU consumer con 6-8 GiB de VRAM o incluso en CPU, gestionando diálogos multi-turno en inglés o chino.
- Prototipado rápido con llama.cpp: la distribución GGUF evita lidiar con safetensors y conversiones, ideal para pruebas de prompt engineering y evaluación cualitativa.
- Generación de texto en entornos con restricciones de memoria: el Q8_0 de 4,29 GiB ofrece mayor fidelidad numérica cuando se dispone de 8 GiB o más de VRAM.
- Servicio de chat de bajo coste: con ~4,3 B de parámetros y decodificación especulativa vía MTP, se obtiene un throughput razonable en GPUs modestas sin modelo borrador adicional.
- Integración en aplicaciones embebidas o edge: el tamaño reducido del Q4_K_M lo hace viable en dispositivos con 4-6 GiB de RAM/VRAM en modo CPU o híbrido.
- Evaluación de técnicas de merge de modelos: útil para investigadores que quieran reproducir o comparar el rendimiento del merge 10-en-1 de Uni-Merge frente a checkpoints individuales.
- Base para fine-tuning posterior (LoRA) en tareas generales en inglés/chino, partiendo de la versión BF16 upstream y usando este repo como referencia de formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al paper arXiv:2612.38977 y a la ficha de inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1 para benchmarks detallados del modelo base, pero no se incluyen tablas ni cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (incluyendo overhead de KV cache, que depende de la longitud de contexto no especificada):
  - Q4_K_M (2,62 GiB en disco): ~3,5-4,5 GiB en ejecución.
  - Q8_0 (4,29 GiB en disco): ~5-6 GiB en ejecución.
- GPUs recomendadas: RTX 3060 12 GiB, RTX 4070, RTX 4090, A10, L4, A100 o H100; para Q4_K_M también GPUs de 8 GiB como RTX 3070/4060 Ti.
- Cabe en GPU consumer: sí. Q4_K_M cabe en GPUs de 6-8 GiB; Q8_0 requiere 8 GiB o más para contexto moderado.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio, Jan y otros runners que carguen GGUF; la decodificación especulativa vía MTP requiere soporte específico del runner.
- Latencia y throughput estimados: no disponible en la información proporcionada (depende de la GPU, cuantización y longitud de contexto). El uso de MTP puede mejorar la velocidad en runners compatibles, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Stelkzar/Uni-Merge-Qwen3.5-4B-General-10in1-GGUF | 4,33 B | no disponible | Q8_0, Q4_K_M | other (términos upstream) | GGUF |
| inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1 | 4,33 B | no disponible | BF16 (upstream) | other (upstream) | safetensors |
| Qwen/Qwen3.5-4B | ~4 B | no disponible | bfloat16 | no disponible en la ficha | safetensors |
| llamaindex/OCRia-1 | no disponible | no disponible | no disponible | OpenRAIL-M modificada (restricciones comerciales) | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: `other` con términos `uni-merge-upstream-terms`; los pesos fusionados incluyen llamaindex/OCRia-1, con licencia OpenRAIL-M modificada que restringe uso comercial y servicios competidores. Revisar todos los términos upstream antes de producción.
- Solo texto: no soporta visión ni entrada multimodal; no hay `mmproj`.
- Idiomas: únicamente inglés y chino según las etiquetas; calidad en castellano no está verificada ni soportada oficialmente.
- Longitud de contexto no documentada; puede limitar casos de uso que requieran ventanas largas.
- Riesgo de alucinación inherente a modelos de ~4 B de parámetros, agravado con cuantización Q4_K_M en tareas sensibles.
- La conversión no aplicó imatrix; la calidad de Q4_K_M puede ser inferior a cuantizaciones con matrix calibrada en tareas de precisión.
- La decodificación especulativa vía MTP solo funciona en runners con soporte de `nextn_predict_layers`; en otros casos la cabeza MTP queda inactiva.
- La model card indica ausencia explícita de aval por parte de inclusionAI, Qwen ni del autor del checkpoint upstream.
- El modelo procede de un merge 10-en-1; el comportamiento puede ser menos predecible que el de un modelo base entrenado end-to-end, y no se publican benchmarks específicos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Stelkzar/Uni-Merge-Qwen3.5-4B-General-10in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint OCRia-1 referenciado en licencia: https://huggingface.co/llamaindex/OCRia-1
- Licencia OCRia-1: https://huggingface.co/Stelkzar/Uni-Merge-Qwen3.5-4B-General-10in1-GGUF/blob/main/LICENSE-OCRia-1.txt
- Paper citado: arXiv:2612.38977
