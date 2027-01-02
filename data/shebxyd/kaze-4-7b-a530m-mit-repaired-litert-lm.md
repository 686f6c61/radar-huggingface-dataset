# shebxyd/Kaze-4.7B-A530M-MIT-Repaired-LiteRT-LM

## Resumen
Kaze-4.7B-A530M-MIT-Repaired-LiteRT-LM es la distribucion cuantizada en formato LiteRT-LM (`.litertlm`) del modelo `shebxyd/Kaze-4.7B-A530M-MIT-Repaired`, una variante MoE de arquitectura Qwen2MoeForCausalLM con 4.725 millones de parametros totales y aproximadamente 530 millones activos por token. El modelo lo desarrolla el usuario shebxyd y esta pensado para ejecucion en dispositivo (edge), gracias a la receta de cuantizacion `dynamic_wi8_afp32` con embedder externalizado, que reduce el artefacto a 4.55 GiB (ratio 0.26, unas 3.9 veces mas pequeno que el checkpoint en FP32 de 17.62 GiB).

El problema que resuelve es el despliegue de un modelo MoE de 4.7B parametros en hardware de consumo o embebido con un runtime especifico de Google (LiteRT-LM, `litert-torch 0.12.0`), manteniendo una ventana de cache de 4096 tokens. Segun la model card, el checkpoint fuente corresponde a la fase 2 de entrenamiento, con 72.1M tokens de CPT (continued pre-training) mas SFT con SeqKD, y tiene licencia MIT, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha es doble: por un lado documenta una distribucion de un modelo poco difundido (12 descargas, 1 like) y por otro muestra el estado de las herramientas de exportacion LiteRT-LM locales. La informacion disponible es escasa en idiomas declarados (tags `es` y `en` en la model card, pero el campo de idiomas de la API aparece como no disponible) y no hay datos de benchmarks publicados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE tipo Qwen2MoeForCausalLM: 23 capas, 31 expertos top-2 + experto compartido |
| Parametros totales | 4,725,196,288 |
| Parametros activos | ~530M |
| Longitud de contexto | 4096 tokens (cache_length de la exportacion) |
| Tipos de cuantizacion | `dynamic_wi8_afp32` (pesos int8, activaciones FP32); en el repo GGUF hermano hay 20 cuantizaciones |
| Idiomas soportados | es, en (segun tags y model card; el campo de idiomas de la API figura como no disponible) |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM); el checkpoint BF16 esta en el repo base y las versiones GGUF en el repo GGUF |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen2MoeForCausalLM, una mezcla de expertos con 23 capas, 31 expertos en rutado top-2 y un experto compartido. Con 4.725 millones de parametros totales y unos 530 millones activos por token, la inferencia consume un coste computacional equivalente a un modelo denso de aproximadamente 530M mientras almacena pesos de 4.7B, lo que explica el interes por desplegarlo en hardware limitado.

El entrenamiento documentado corresponde a una segunda fase: 72.1M tokens de CPT seguidos de SFT con SeqKD (sequence-level knowledge distillation). En el checkpoint fuente en BF16 se reportan dos metricas de validacion: sobre `val_distilled.jsonl`, loss 1.4813, PPL 4.40 y entropia 1.8324 nats; sobre `val_final.jsonl`, loss 2.5584, PPL 12.91 y entropia 2.5836 nats. No se especifica la composicion del dataset, el ratio de datos sinteticos del SeqKD ni si hubo RLHF o DPO. La exportacion a LiteRT-LM se realizo con `litert-torch 0.12.0` (funcion `export_hf`) aplicando un parche en modo eager para evitar las operaciones `aten.histc` y `aten._assert_async`, con `externalize_embedder=True` y `cache_length=4096`.

## Capacidades
- Generacion de texto autorregresiva en espanol e ingles (segun idiomas declarados).
- Razonamiento basico y respuesta conversacional, entrenado con SFT y SeqKD.
- Capacidad de mezcla de expertos para mejorar la relacion capacidad/coste en inferencia.
- Ejecucion en dispositivo via runtime LiteRT-LM.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta multilingue mas alla de es/en.
- No se documenta vision, audio, ni modo de pensamiento (thinking mode).

## Casos de uso
- Asistente local sin conexion: el `.litertlm` de 4.55 GiB cabe en dispositivos con 8 GB de RAM/VRAM, permitiendo un asistente conversacional en espanol con contexto de 4096 tokens sin depender de la nube.
- Autocompletado y redaccion en aplicaciones de escritorio: con 530M parametros activos, la generacion por token es barata, adecuada para sugerencias de texto en tiempo casi real.
- Clasificacion y etiquetado de texto en lote: al ser un MoE con bajo coste activo, puede procesar grandes volumentes de documentos en entornos con GPU modesta o CPU.
- Prototipado y evaluacion de modelos Qwen2MoE en entornos edukatives o de investigacion con presupuesto de recursos reducido.
- Despliegue en bordes industriales o rasberry-like con QT/Android via LiteRT, para tareas de resumen y extraccion de informacion de documentos internos.
- Extension fine-tuning: desde el repo base BF16 se pueden aplicar adapters LoRA en espanol y luego re-exportar a LiteRT-LM, integrantdo el bucle de desarrollo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Unicamente se reportan metricas de loss y perplejidad del checkpoint fuente:

| Conjunto de validacion | Loss | PPL | Entropia |
|---|---:|---:|---:|
| `val_distilled.jsonl` | 1.4813 | 4.40 | 1.8324 nats |
| `val_final.jsonl` | 2.5584 | 12.91 | 2.5836 nats |

No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware
- VRAM/RAM estimada: artefacto `model.litertlm` de 4.55 GiB; con overhead de runtime y KV cache de 4096 tokens se recomienda al menos 6-8 GB de memoria.
- GPU recomendadas: no especificadas por el autor. Por tamano y formato LiteRT-LM encaja en GPU de gama media y en SoCs con aceleracion (Adreno, Mali, Edge TPU).
- Cabe en consumer GPU: si, cualquier GPU con 8 GB o mas de VRAM (por ejemplo RTX 3060/4060 en adelante).
- Opciones de despliegue: runtime LiteRT-LM (obligatorio para el formato `.litertlm`); para otras rutas de despliegue usar el repo BF16 con vLLM/Transformers o el repo GGUF con llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (MoE de ~4.7B con ~530M activos en formato LiteRT). Como referencia basada en el tamano arquitectonico, podrian considerarse otros MoE pequenos como Qwen1.5-MoE-A2.7B, pero no hay datos de rendimiento del modelo para establecer una comparacion rigurosa.

## Limitaciones y advertencias
- Datos de benchmarks ausentes: no hay MMLU, HumanEval ni similares, por lo que las capacidades reales de razonamiento y codigo son desconocidas.
- PPL alta en `val_final.jsonl` (12.91) frente a `val_distilled.jsonl` (4.40), lo que sugiere posible sobreajuste a los datos de destilacion y peor generalizacion en datos fuera de distribucion.
- Riesgo de alucinacion no cuantificado; el modelo usa SeqKD, lo que puede reforzar respuestas del teacher incluso cuando son incorrectas.
- Contexto limitado a 4096 tokens en la exportacion LiteRT-LM.
- Idiomas limitados a es/en segun la model card, tarea insuficiente para uso multilingue real.
- Licencia MIT permite uso comercial y modificaciones, sin restricciones de atribucion adicionales mas alla de las estandar de MIT.
- El modelo tiene 12 descargas y 1 like; no hay evidencia comunitaria de estabilidad en produccion.
- La exportacion empleo un parche eager en `litert-torch 0.12.0`, por lo que otras versiones podrian no reproducir el artefacto.
- No se documenta soporte de tool calling ni agentes, por lo que no debe asumirse en integraciones de pipelines.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/shebxyd/Kaze-4.7B-A530M-MIT-Repaired-LiteRT-LM
- Repo base BF16: https://huggingface.co/shebxyd/Kaze-4.7B-A530M-MIT-Repaired
- Repo GGUF: https://huggingface.co/shebxyd/Kaze-4.7B-A530M-MIT-Repaired-GGUF
- Runtime LiteRT-LM: no disponible (no se proporciona enlace en la informacion)
- Paper o blog: no disponible
