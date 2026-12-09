# Shiftedx/Qwopus3.8-27B-Flash-NVFP4-MTP

## Resumen

Qwopus3.8-27B-Flash NVFP4 + MTP es una conversión cuantizada del modelo Qwopus3.8-27B-Flash, publicada por el usuario Shiftedx. Se trata de una adaptación de precisión reducida (NVFP4, es decir, FP4 con escalas de bloque) pensada para ejecutarse en una única GPU de consumo RTX 5090 con 32 GB de VRAM. El modelo base es un transformer de la familia Qwen3.8 (tag `qwen3_8`), con 14.732.516.864 parámetros reales según los pesos safetensors, y esta conversión omite la torre de visión para quedarse en modo solo texto.

La relevancia de esta ficha está en su perfil de despliegue: cuantización NVFP4 con ModelOpt 0.46, decodificación especulativa nativa MTP (multi-token prediction) y soporte para SGLang, lo que permite alcanzar velocidades de 138-160 tokens/s en streaming sobre hardware de consumo. El checkpoint conserva las 15 tensores MTP nativos del modelo original y declara `language_model_only=true`.

El modelo está licenciado bajo Apache-2.0, soporta cinco idiomas (inglés, chino, español, ruso y japonés) y está orientado a generación de texto conversacional con soporte de tool calling y parser de razonamiento Qwen3. La calidad tras la cuantización no ha sido evaluada de forma amplia según la propia model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8), con MTP nativo para decodificación especulativa |
| Parametros totales | 14.732.516.864 (14,73 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (perfil de 131K); también validado en perfil de 32K |
| Tipos de cuantizacion | NVFP4 (FP4 con escalas de bloque, group size 16) en 400 módulos; KV cache en FP8 E4M3 |
| Idiomas soportados | en, zh, es, ru, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards, 19,67 GB de tensores) |

## Arquitectura y entrenamiento

El modelo base Qwopus3.8-27B-Flash es un transformer de la familia Qwen3.8. Esta versión concreta es una conversión de precisión: ModelOpt 0.46 cuantizó 400 módulos a NVFP4 con tamaño de grupo 16, usando 512 muestras de CNN/DailyMail de 512 tokens como calibración. El resultado son dos shards que suman 19,67 GB de tensores, incluyendo los 15 tensores MTP nativos del modelo original. La torre de visión fue eliminada, por lo que el checkpoint es solo texto.

La innovación técnica principal es la combinación de cuantización NVFP4 con decodificación especulativa nativa MTP (3 pasos, top-k 1, 4 tokens de borrador) sobre SGLang. Esto permite que un modelo de ~14,7 mil millones de parámetros quepa en 32 GB de VRAM con residencia GPU de aproximadamente 27,6 GB y solo 4,9 GiB de RAM de host, sin offload de pesos. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO aplicado.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino, español, ruso y japonés.
- Razonamiento con parser de razonamiento Qwen3 (`--reasoning-parser qwen3`).
- Tool calling / function calling mediante el parser `qwen3_coder`.
- Decodificación especulativa nativa MTP para acelerar la inferencia.
- Soporte de contexto largo de hasta 131.072 tokens.
- Capacidad de visión: no disponible en esta conversión (torre de visión omitida).
- Capacidad de audio: no disponible.

## Casos de uso

- Asistente conversacional de contexto largo: con 131K tokens de ventana, el modelo puede mantener conversaciones multi-turno con documentos extensos adjuntos, adecuado para atención al cliente o análisis de contratos.
- Generación de código en producción: el soporte de tool calling y el parser `qwen3_coder` permiten integrarlo en pipelines de CI/CD y agentes de código.
- Despliegue en estación de trabajo con RTX 5090: al caber en 32 GB de VRAM con ~27,6 GB de residencia, es viable para prototipado e inferencia local sin clúster.
- Procesamiento de documentos largos: la ventana de 131K tokens y el rendimiento medido (100.008 tokens de prompt en 26,1 s) lo hacen apto para resumen y extracción sobre corpus extensos.
- Agentes multi-paso: el razonamiento con parser Qwen3 y el tool calling permiten construir agentes que encadenan llamadas a herramientas.
- Servicio de inferencia de baja latencia: con 138-160 tok/s en streaming sobre una sola GPU, es adecuado para aplicaciones interactivas con requisitos de latencia ajustados.
- Traducción y generación multilingüe entre los cinco idiomas soportados.

## Benchmarks y rendimiento

Resultados publicados por el autor en una RTX 5090 con SGLang, MTP-3 nativo y KV en FP8 E4M3 (mediana de tres ejecuciones tras un calentamiento):

| Carga de trabajo | Resultado |
|---|---|
| Prosa emparejada, decodificación en streaming | 138,73 tok/s |
| Prompt de código reproducible, streaming | 159,63 tok/s |
| Salida de 512 tokens, perfil 32K | 121,28–127,52 tok/s |
| Salida de 512 tokens, perfil 131K | 117,84–126,09 tok/s |
| 100.008 tokens de prompt + 8 de salida | 26,143 s |
| 128.008 tokens de prompt + 8 de salida | 40,365 s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; la model card indica que la calidad tras la cuantización no ha sido evaluada de forma amplia.

## Requisitos de hardware

- VRAM estimada: ~27,6 GB de residencia GPU en la configuración medida (RTX 5090 de 32 GB).
- RAM de host: ~4,9 GiB adicionales, sin offload de pesos.
- GPU recomendada: RTX 5090 (32 GB) como objetivo de diseño; no se documentan otras GPU.
- GPU de consumo: sí, cabe en una RTX 5090; no se confirma compatibilidad con GPU de menos VRAM.
- Despliegue: SGLang con el perfil fijado del autor (`--attention-backend flashinfer`, `--kv-cache-dtype fp8_e4m3`, `--speculative-algorithm EAGLE`, `--max-running-requests 1`).
- Latencia y throughput: 138,73 tok/s en prosa y 159,63 tok/s en código; 26,1 s para 100K tokens de prompt y 40,4 s para 128K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwopus3.8-27B-Flash NVFP4 + MTP (este) | 14,73 mil millones | 131.072 | Apache-2.0 | Hugging Face, SGLang |
| Qwopus3.8-27B-Flash (base) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a modelos similares.

## Limitaciones y advertencias

- La calidad tras la cuantización NVFP4 no ha sido evaluada de forma amplia; el autor lo indica explícitamente.
- La torre de visión fue omitida: el modelo no procesa imágenes pese al tag `image-text-to-text` del repo.
- Configuración de un solo request activo (`--max-running-requests 1`): no está pensada para servir múltiples usuarios concurrentes.
- El pool físico de prompt y salida en el perfil de 131K es de 129.241 tokens, ligeramente inferior a la ventana nominal de 131.072.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan evaluaciones de sesgo.
- Compatibilidad limitada a SGLang con el perfil fijado; no se documenta soporte para vLLM, llama.cpp u Ollama.
- Requiere GPU de 32 GB (RTX 5090) para la configuración medida; no se garantiza funcionamiento en hardware inferior.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwopus3.8-27B-Flash.

## Enlaces

- Hugging Face: https://huggingface.co/Shiftedx/Qwopus3.8-27B-Flash-NVFP4-MTP
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.8-27B-Flash/tree/44d24e8cb20ceb3cdf4fe200b5a0afd970ee748a
- Release evaluada: https://huggingface.co/Shiftedx/Qwopus3.8-27B-Flash-NVFP4-MTP/tree/e46dcfbe1aef581743509edb3a3c2c8934c3942d
- Benchmarks y metodología: https://github.com/shiftedx/Qwen3.8-27B-RTX5090-SGLang-DFlash/blob/c62a18ada2801d30368f6d150d25f7f4df5dba69/benchmarks/RESULTS.md#native-mtp-nvfp4-evidence
- Perfil SGLang fijado: https://github.com/shiftedx/Qwen3.8-27B-RTX5090-SGLang-DFlash/blob/c62a18ada2801d30368f6d150d25f7f4df5dba69/profiles/rtx5090-native-mtp-nvfp4.env.example
