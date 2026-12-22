# webmp3/Sakura-Sage-A1.5-27B-GGUF

## Resumen

Sakura-Sage-A1.5-27B-GGUF es una cuantización comunitaria e independiente en formato GGUF del modelo InternScience/Sage-A1.5-27B, publicada por el usuario webmp3. No se trata de un lanzamiento oficial del autor original, sino de una conversión de un GGUF F16 ya existente (InternScience/Sage-A1.5-27B-F16-GGUF) a seis niveles de cuantización que van de Q2_K a Q8_0, reduciendo el peso de 54,7 GB en F16 hasta 10,9 GB en Q2_K.

El modelo base tiene 27,8 mil millones de parámetros (27.320.697.856 según los metadatos del Hub) y arquitectura `qwen35`, con pesos originales en safetensors. La ficha del repositorio incluye además el proyector de visión `Sage-A1.5-27B-mmproj.gguf` (0,9 GB) copiado sin cambios del repositorio F16 upstream, lo que habilita entrada de imágenes en llama.cpp mediante `llama-mtmd-cli`.

Su relevancia práctica es acotada: el repositorio tiene 4 descargas y 0 likes, no se ha publicado ningún benchmark, perplejidad ni puntuación de calidad, y el propio autor advierte de que la entrada de imágenes no se ha probado. Es útil como vía de despliegue local de un modelo de 27B en hardware de consumo, siempre que se acepte la ausencia de validación comparativa frente a otras cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35` (transformer) |
| Parametros totales | 27.320.697.856 (27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de servidor usa `-c 8192`) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (más proyector de visión GGUF) |

Detalle de ficheros y tamanos:

| Fichero | Tamano | Cuantizacion |
|---|---:|---|
| `Sakura-Sage-A1.5-27B-Q2_K.gguf` | 10,9 GB | Q2_K |
| `Sakura-Sage-A1.5-27B-Q3_K_M.gguf` | 13,5 GB | Q3_K_M |
| `Sakura-Sage-A1.5-27B-Q4_K_M.gguf` | 16,8 GB | Q4_K_M |
| `Sakura-Sage-A1.5-27B-Q5_K_M.gguf` | 19,5 GB | Q5_K_M |
| `Sakura-Sage-A1.5-27B-Q6_K.gguf` | 22,4 GB | Q6_K |
| `Sakura-Sage-A1.5-27B-Q8_0.gguf` | 29,0 GB | Q8_0 |
| `Sage-A1.5-27B-mmproj.gguf` | 0,9 GB | proyector de visión |

## Arquitectura y entrenamiento

La arquitectura declarada es `qwen35`, correspondiente a la familia Qwen y compatible con llama.cpp. El modelo base procede de InternScience/Sage-A1.5-27B, con 27,8 B de parámetros y pesos en safetensors. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineación: la model card del repositorio cuantizado no las detalla.

El proceso de esta publicación es una **recuantización de un GGUF existente**, no una conversión desde el checkpoint BF16/safetensors original. No se ejecutó calibración con matrices de importancia. Los presets de llama.cpp conservan algunos tensores en mayor precisión (360 tensores F32 en todos los ficheros), por lo que el reparto real de tipos por fichero es el siguiente:

| Fichero | Tensores por tipo |
|---|---|
| Q2_K | F32: 360, Q2_K: 358, Q3_K: 82, Q4_K: 65, Q6_K: 1 |
| Q3_K_M | F32: 360, Q3_K: 358, Q4_K: 141, Q5_K: 6, Q6_K: 1 |
| Q4_K_M | F32: 360, Q4_K: 439, Q6_K: 67 |
| Q5_K_M | F32: 360, Q5_K: 439, Q6_K: 67 |
| Q6_K | F32: 360, Q6_K: 506 |
| Q8_0 | F32: 360, Q8_0: 506 |

Se verificó la validez de la estructura GGUF y se realizó una prueba real de inferencia cargando cada fichero con llama.cpp y generando texto una vez. El build de referencia indicado es `b13335-c873d177e`.

## Capacidades

- Generación de texto conversacional (tag `conversational` en el Hub).
- Soporte de entrada de imágenes mediante el proyector `Sage-A1.5-27B-mmproj.gguf` y `llama-mtmd-cli`; el autor indica que la entrada de imágenes no se ha probado en esta release.
- Multilingüe limitado a inglés y chino según los metadatos de idioma.
- Compatible con servidor OpenAI en llama.cpp (`/v1`), lo que habilita integración con clientes que hablan ese protocolo.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o modo de pensamiento: no disponibles en la información proporcionada.

## Casos de uso

- **Despliegue local en estación de trabajo con GPU de consumo**: usar Q4_K_M (16,8 GB) o Q3_K_M (13,5 GB) con llama.cpp u Ollama para tener un modelo de 27B en una máquina con 24 GB de VRAM, aceptando la pérdida de calidad inherente a la cuantización.
- **Chat web interno con API compatible con OpenAI**: `llama-server -hf webmp3/Sakura-Sage-A1.5-27B-GGUF:Q2_K -c 8192 --port 8080` levanta una interfaz web y un endpoint `/v1` que se puede conectar a clientes existentes sin adaptar código.
- **Prototipado de aplicaciones en inglés y chino**: el modelo cubre ambos idiomas, útil para pruebas de concepto de asistentes bilingües antes de pasar a un modelo validado en producción.
- **Evaluación de cuantizaciones**: el repositorio publica hashes SHA-256 por fichero y el reparto exacto de tipos de tensor, lo que permite reproducir experimentos de comparación de calidad entre Q2_K y Q8_0 en un pipeline propio.
- **Integración en LM Studio**: el modelo aparece en la pestaña Discover y se puede descargar y cargar directamente, siempre que la versión incluya un llama.cpp que soporte la arquitectura `qwen35`.
- **Pruebas exploratorias de entrada multimodal**: con el proyector mmproj se pueden lanzar experimentos de descripción de imágenes con `llama-mtmd-cli`, asumiendo que el autor no ha validado ese flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclama ninguna puntuación de benchmark de código, perplejidad o calidad salvo que aparezca un valor medido, y no aparece ninguno.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto y KV cache): aproximadamente 12-13 GB para Q2_K, 15-16 GB para Q3_K_M, 18-19 GB para Q4_K_M, 21-22 GB para Q5_K_M, 24-25 GB para Q6_K y 31-32 GB para Q8_0.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para Q6_K y Q8_0 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M y Q5_K_M con contexto moderado; RTX 4080/4070 Ti Super (16 GB) para Q3_K_M.
- Cabe en GPU de consumo: Q2_K y Q3_K_M en tarjetas de 16 GB; Q4_K_M en 24 GB; Q8_0 requiere 32 GB o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`, `llama-server`), Ollama (`ollama run hf.co/webmp3/Sakura-Sage-A1.5-27B-GGUF:Q2_K`) y LM Studio. No se mencionan vLLM ni TGI, que no consumen GGUF de forma nativa.
- Latencia y throughput: no disponibles. El autor solo confirma que cada fichero se cargó y generó texto una vez.
- Requisito de versión: hace falta un build de llama.cpp que soporte la arquitectura `qwen35`; el autor probó con `b13335-c873d177e` y no ha validado Ollama ni LM Studio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sakura-Sage-A1.5-27B-GGUF (esta ficha) | 27,8 B | no disponible | GGUF (Q2_K a Q8_0) | apache-2.0 | Recuantización comunitaria, sin benchmarks |
| InternScience/Sage-A1.5-27B | 27,8 B | no disponible | safetensors | apache-2.0 | Modelo original upstream |
| InternScience/Sage-A1.5-27B-F16-GGUF | 27,8 B | no disponible | GGUF F16 (54,7 GB) | apache-2.0 | Fuente directa de esta cuantización, incluye mmproj |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otras familias de 27B (Qwen, Gemma, Mistral) dentro de la información proporcionada.

## Limitaciones y advertencias

- No es una release oficial: el autor original del modelo no respalda esta cuantización.
- Ausencia total de benchmarks, perplejidad o evaluación de calidad; no hay evidencia de que Q2_K mantenga capacidades útiles frente a Q8_0.
- La recuantización se hizo desde un GGUF F16 sin calibración con matrices de importancia, lo que puede degradar más la calidad que una cuantización calibrada.
- La entrada de imágenes no ha sido probada por el autor en esta release.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Longitud de contexto no especificada; el ejemplo de servidor usa 8192 tokens, pero no se confirma el máximo del modelo.
- Licencia apache-2.0 declarada en el repositorio; los autores upstream conservan su licencia y atribución, por lo que conviene verificar la licencia del modelo base antes de uso comercial.
- Repositorio con 4 descargas y 0 likes: sin validación por parte de la comunidad.
- Requiere builds recientes de llama.cpp con soporte de la arquitectura `qwen35`; versiones antiguas fallarán al cargar.
- Si una cuantización se divide en partes numeradas, deben mantenerse juntas y cargar la primera.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Sage-A1.5-27B-GGUF
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5-27B
- Model card del modelo base en el commit de referencia: https://huggingface.co/InternScience/Sage-A1.5-27B/blob/fddfa363aa7ea0a03b0d16763d41b718a6597e06/README.md
- GGUF F16 de origen: https://huggingface.co/InternScience/Sage-A1.5-27B-F16-GGUF
- Endpoint OpenAI local del servidor llama.cpp: http://127.0.0.1:8080/v1
