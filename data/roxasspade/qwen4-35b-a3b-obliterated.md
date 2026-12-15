# RoxasSpade/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante modificada del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario RoxasSpade. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, que combina una arquitectura hibrida de Gated DeltaNet y Qwen Sparse Attention, con Hyper-Connections y una ventana de contexto nativa de 1 millon de tokens. El pipeline declarado es image-text-to-text, por lo que el modelo es multimodal.

La modificacion aplicada, denominada OBLITERATUS, elimina el comportamiento de rechazo (refusal) mediante cirugia iterativa de representaciones sin LoRA ni fine-tuning, con mezcla de pesos escalonada por profundidad y una lexotomia quirurgica unicamente en la capa de salida. Segun la model card, el proceso preserva intactos los parametros de vision, de Multi-Token Prediction (MTP) y del estado recurrente de Gated DeltaNet, y mantiene o mejora los resultados del modelo original en codigo, STEM y razonamiento de nivel de posgrado.

El modelo resulta relevante para investigacion de seguridad, red-teaming, evaluacion de alineamiento y experimentacion local, ya que permite estudiar el comportamiento de un MoE multimodal de gran contexto con las capas de rechazo suprimidas. Su licencia Apache 2.0 facilita el uso comercial, aunque el autor lo distribuye "tal cual" y sin garantias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet + Qwen Sparse Attention, con Hyper-Connections y Multi-Token Prediction (MTP) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | safetensors (bfloat16), GGUF (segun tags del repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida que combina capas de Gated DeltaNet (un mecanismo recurrente con estado) con Qwen Sparse Attention, ademas de Hyper-Connections en el flujo residual y Multi-Token Prediction. El modelo modificado conserva 40 capas y un flujo residual mixto de 2048 dimensiones en `mlp_hyper_connection[0]`. Los parametros de vision, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`) no se modificaron.

El proceso OBLITERATUS consta de tres fases: (1) recoleccion de activaciones en las 40 capas sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo frente a las 24 componentes principales de razonamiento de AIME/MMLU-Pro (retencion media de CoT de 0,969); (2) cirugia iterativa en 4 pasadas con ortogonalizacion ponderada por SNR en `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` (capas L6-L39); y (3) mezcla de pesos escalonada por profundidad (L6-L19 a 1,35x, L20-L39 a 1,65x), una lexotomia de 37 tokens solo en `lm_head.weight` sobre plantillas de rechazo y un ajuste de 1,03x en la salida de las etiquetas think. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo thinking nativo (etiquetas think), con trazas de razonamiento configurables mediante `enable_thinking` o `reasoning_effort`.
- Generacion de codigo ejecutable: HumanEval pass@1 de 96,34% en modo greedy segun la model card.
- Razonamiento matematico y STEM de nivel avanzado (AIME, MMLU-Pro, GPQA Diamond).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text); el autor indica que los parametros de vision quedan intactos.
- Ventana de contexto de 1 millon de tokens, con recomendacion de hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agenticas de largo horizonte.
- Soporte de Multi-Token Prediction (MTP) heredado del modelo base.
- Comportamiento de rechazo suprimido: la model card reporta 0 rechazos duros en 842 prompts con la configuracion recomendada.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Red-teaming y evaluacion de alineamiento: el modelo sirve para probar la robustez de filtros de seguridad y estudiar como se comporta un MoE multimodal cuando se eliminan las capas de rechazo, usando el corpus de 842 prompts como referencia reproducible.
- Investigacion sobre edicion de modelos: permite analizar el efecto de la ortogonalizacion de subespacios de rechazo en capas concretas (`linear_attn.out_proj`, `self_attn.o_proj`, `mlp.experts.down_proj`) comparando con el modelo original en los mismos benchmarks.
- Generacion de codigo en pipelines locales: con HumanEval pass@1 de 96,34% en modo greedy y contexto de 1M tokens, es adecuado para tareas de refactorizacion sobre repositorios completos en entornos de desarrollo aislados.
- Razonamiento STEM de largo horizonte: la ventana de 1M tokens y el modo thinking con hasta 262.144 tokens de razonamiento permiten resolver problemas de GPQA Diamond o MMLU-Pro con trazas extensas.
- Analisis multimodal de documentos: el pipeline image-text-to-text permite procesar imagenes junto con texto en tareas de extraccion y descripcion, siempre que se restrinjan las fuentes de medios a base64 en linea por seguridad.
- Experimentacion creativa sin restricciones de plantilla: util para escritura y generacion de contenido en entornos de investigacion donde se necesita evitar respuestas genericas de rechazo.
- Evaluacion comparativa de cuantizaciones: el repo incluye pesos en safetensors y GGUF, lo que permite medir degradacion de calidad entre bfloat16 y cuantizaciones de menor precision en un MoE de 35B.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition. Las columnas greedy usan los mismos prompts y presupuesto de tokens que el modelo original.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precision) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: no disponible de forma explicita; el tamano del repositorio es de 208,3 GB, lo que incluye safetensors y GGUF.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo (35B totales, 3B activos), el despliegue en bfloat16 requiere aceleradores de gama alta con memoria suficiente para el conjunto completo de pesos.
- Compatibilidad con GPU de consumo: no disponible. Las cuantizaciones GGUF incluidas en el repositorio permiten, en principio, despliegue en GPU de consumo con menor huella de memoria, pero no se especifican niveles de cuantizacion ni requisitos concretos.
- Opciones de despliegue: transformers (requiere version reciente con soporte `qwen4_moe` y `Qwen4MoeForConditionalGeneration`), vLLM (`vllm serve` con `--dtype bfloat16 --max-model-len 131072 --trust-remote-code`) y GGUF mediante llama.cpp u Ollama, segun los formatos presentes en el repo.
- Latencia y throughput: no disponibles.
- Nota de seguridad para vLLM: el autor recomienda dejar `--allowed-local-media-path` sin definir y usar `--allowed-media-domains ""` para restringir medios a base64 en linea, o `--limit-mm-per-prompt '{"image":0,"video":0}'` en despliegues solo de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos (MoE) | 1M tokens | Apache 2.0 | Hugging Face (RoxasSpade) |
| Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos (MoE) | 1M tokens | Apache 2.0 | Hugging Face (Qwen) |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada. La unica comparativa documentada es frente al modelo base, con los resultados de la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar el comportamiento de rechazo; puede generar contenido que el modelo original bloquearia. El autor lo declara para investigacion, red-teaming, evaluacion y experimentacion local.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad factual ni de tasas de alucinacion en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- Sesgos conocidos: no disponibles.
- La model card indica que el modelo se distribuye "tal cual", sin garantias, y que los creadores no aceptan responsabilidad por mal uso, dano o consecuencias legales.
- El identificador de la model card (`OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`) no coincide con el ID del repositorio en Hugging Face (`RoxasSpade/Qwen4-35B-A3B-OBLITERATED`); conviene verificar la ruta correcta en el despliegue.
- El recuento de parametros figura sin verificar en la informacion de Hugging Face; los tamanos de pesos y la VRAM no deben inferirse a partir de el.
- Los benchmarks son autoinformados por el autor y las evaluaciones de cumplimiento fueron calificadas por otro modelo (Dolphin-Mistral-24B-Venice-Edition), no por evaluadores humanos.
- El despliegue multimodal con vLLM requiere configuracion explicita de seguridad para evitar el acceso a URLs internas.
- La licencia Apache 2.0 permite uso comercial, pero la supresion de rechazos puede entrar en conflicto con politicas de uso aceptable en entornos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RoxasSpade/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
