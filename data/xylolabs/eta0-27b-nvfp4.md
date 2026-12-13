# Xylolabs/ETA0-27B-NVFP4

## Resumen

ETA0-27B-NVFP4 es una versión cuantizada en formato NVFP4 del modelo multimodal OpenMOSS-Team/ETA0-27B (27.356.728.560 parámetros), publicada por Xylolabs. Se trata de un checkpoint de tipo image-text-to-text orientado a conversación, construido sobre la familia arquitectónica qwen3_5 y empaquetado en el formato `compressed-tensors` `nvfp4-pack-quantized`. El objetivo es ofrecer el modelo base de 27B con pesos de 4 bits (FP4) manteniendo la máxima fidelidad respecto al original en BF16, reduciendo el tamaño del repositorio a 19,744 GB.

La cuantización aplica 400 proyecciones lineales NVFP4 distribuidas en las 64 capas del decodificador, con escalas globales unificadas para `gate_proj`/`up_proj`, mientras preserva en BF16 bit-exacto el `lm_head`, `embed_tokens`, las proyecciones de atención lineal (`linear_attn.in_proj_a/b`) y la totalidad de los 333 tensores del codificador visual. La metodología combina Full-Hessian Block-OBS con GPTQ intra-bloque, refit de escalas E4M3 y descenso por coordenadas, lo que según el autor reduce el error cuadrático medio completo un 75,09% frente a una cuantización RTN del mismo tamaño.

Es relevante para desarrolladores que necesiten desplegar un modelo multimodal de ~27B en entornos con VRAM limitada, ya que el peso en FP4 permite alojarlo en GPUs de gama alta de consumo o profesionales con menos memoria que un BF16 equivalente, manteniendo una divergencia KL baja respecto a la referencia (0,018646 en WikiText-2 y 0,038864 en chat). El checkpoint se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia qwen3_5, con 64 capas de decodificador y codificador visual |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4 evaluados); pesos empaquetados `uint8` NVFP4 con escalas FP8 E4M3 y escalas globales FP32; componentes en BF16 bit-exacto |
| Idiomas soportados | no disponible (la model card menciona evaluación multilingüe en held-out, sin listado de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato `compressed-tensors` `nvfp4-pack-quantized` (2 shards, 19,744 GB) |

## Arquitectura y entrenamiento

El modelo base ETA0-27B es un transformer multimodal de tipo image-text-to-text con 64 capas de decodificador y un codificador visual cuyos 333 tensores se conservan intactos en BF16 en esta versión cuantizada. La arquitectura pertenece a la familia qwen3_5 e incluye proyecciones de atención lineal (`linear_attn.in_proj_a/b`) que el cuantizador mantiene en BF16 bit-exacto, junto con `lm_head`, `embed_tokens` y las normas. El checkpoint upstream incluía 15 tensores `mtp.*` (multi-token prediction) que se omiten en esta release (`mtp_num_hidden_layers: 0`) porque todos los pesos de `mtp.layers.0.*` eran idénticamente cero, ahorrando 0,85 GB sin alterar los logits de salida.

El proceso de cuantización, desarrollado por Xylolabs, aplica Full-Hessian Block-OBS combinado con GPTQ intra-bloque, refit de escalas E4M3 y descenso por coordenadas sobre 400 proyecciones lineales del decodificador. No se dispone de información sobre los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. La evaluación de precisión se realizó en una NVIDIA H200 (SM90) con PyTorch y `transformers 5.27.0`, usando pesos desquantizados en proceso (W4A16) y hooks de emulación software de cuantización de activaciones FP4 (W4A4), comparando contra la referencia BF16 completa en GPU.

## Capacidades

- Generación de texto conversacional multi-turno, según el pipeline image-text-to-text y la etiqueta `conversational`.
- Procesamiento de imagen y texto combinados (image-text-to-text): el codificador visual se conserva íntegro en BF16, por lo que las capacidades de visión del modelo base se mantienen sin degradación por cuantización.
- Razonamiento y generación de código: la evaluación held-out incluye code y prose, con KL de 0,035709 y top-1 del 93,96%.
- Capacidades multilingües: la model card reporta evaluación en un conjunto held-out multilingüe, aunque no detalla los idiomas concretos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un modelo multimodal de 27B en GPUs con VRAM limitada: el peso en FP4 (19,744 GB en disco) permite alojar el modelo en tarjetas profesionales de 24-48 GB, algo inviable con el BF16 equivalente, manteniendo una KL de 0,018646 en WikiText-2 respecto a la referencia.
- Asistentes conversacionales con contexto de imágenes: el codificador visual en BF16 bit-exacto permite tareas de descripción de imágenes, VQA y diálogo sobre documentos visuales sin pérdida de calidad en la rama visual.
- Procesamiento de documentación técnica y código: la evaluación held-out sobre código y prosa (top-1 del 93,96%) respalda su uso en resumen y generación de código en pipelines de desarrollo.
- Evaluación comparativa de técnicas de cuantización: el checkpoint incluye CSV de precisión por tamaño (`accuracy-by-size.csv`) y comparación con `llama.cpp Q4_K_M`, útil como referencia para investigar el impacto de NVFP4 frente a otras cuantizaciones.
- Inferencia en producción con `compressed-tensors`: al estar empaquetado en formato `nvfp4-pack-quantized` compatible con `transformers`, se integra en stacks que ya soportan este formato para servir modelos cuantizados.
- Investigación en cuantización de modelos multimodales: la preservación bit-exacta de la rama visual y de las proyecciones de atención lineal sirve como caso de estudio de qué componentes conviene dejar en alta precisión.

## Benchmarks y rendimiento

Resultados de precisión reportados por el autor (evaluación en proceso, H200 SM90, `transformers 5.27.0`), comparados contra la referencia BF16 completa en GPU:

| Metrica | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 0,018646 | 94,28% | 0,038864 | 94,85% | 0,035709 | 93,96% | 38/40 (BF16 38/40; 0 regresiones) |
| W4A4 (emulado) | no disponible en tabla | no disponible | no disponible | no disponible | no disponible | no disponible | 39/40 (0 regresiones) |

Datos adicionales de la model card: reducción del 75,09% del MSE completo frente a RTN del mismo tamaño; KL media de 3 textos de 0,031073 para W4A16 y 0,065139 para W4A4; comparación con `llama.cpp Q4_K_M` de 0,37x (W4A16) y 0,79x (W4A4). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 19,744 GB en disco; en W4A16 se requiere aproximadamente esa cifra más el overhead de activaciones y contexto, por lo que se necesitan del orden de 22-28 GB de VRAM según longitud de contexto.
- GPU recomendadas: NVIDIA H200 (usada para la evaluación), A100 y H100 para despliegue en servidor; GPUs profesionales de 24-48 GB para estaciones de trabajo.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (por ejemplo, RTX 4090 de 24 GB) siempre que el contexto sea moderado; en GPUs de 16 GB no cabe sin offloading.
- Opciones de despliegue: `transformers` con soporte `compressed-tensors` (formato nativo del checkpoint); el autor no reclama ejecución en motores de serving externos. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponible; la model card solo aporta ratios relativos frente a `llama.cpp Q4_K_M` (0,37x W4A16 y 0,79x W4A4), sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/ETA0-27B-NVFP4 | 27,36B | no disponible | NVFP4 `compressed-tensors` (19,744 GB) | apache-2.0 | Hugging Face |
| OpenMOSS-Team/ETA0-27B (base) | 27,36B | no disponible | BF16 safetensors | apache-2.0 | Hugging Face |
| `llama.cpp Q4_K_M` del mismo modelo | 27,36B | no disponible | GGUF Q4_K_M | apache-2.0 | no disponible como release de Xylolabs; usado solo como baseline de comparación |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce divergencia respecto al BF16: KL de 0,018646 en WikiText-2 y 0,038864 en chat, con top-1 del 94,28% y 94,85% respectivamente; no es una réplica exacta del modelo base.
- La evaluación W4A4 se realizó con emulación software de activaciones FP4 en SM90, no con kernels nativos de producción; el rendimiento real en W4A4 puede diferir.
- El autor no reclama haber ejecutado el modelo en ningún motor de serving externo (vLLM, llama.cpp, TGI); la integración en producción con estos stacks no está verificada.
- Riesgo de alucinación y sesgos: no documentados específicamente para este checkpoint; heredados del modelo base ETA0-27B, cuya model card no se detalla en la información disponible.
- Idiomas soportados no especificados: aunque se evaluó en un conjunto multilingüe, no hay listado de idiomas ni garantías de calidad fuera de los evaluados.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en contextos largos.
- Se omiten los tensores `mtp.*` (multi-token prediction); si algún flujo de inferencia dependía de decodificación especulativa con MTP, no estará disponible en este checkpoint.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los ficheros `LICENSE` y `NOTICE` del repositorio para obligaciones de atribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- BENCHMARKS.md: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gráfico de KL media por modo: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Gráfico de top-1 por modo: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4/resolve/main/accuracy-top1-dark.png
