# NoahsArk98/Qwen4-35B-A3B-OBLITERATED-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-GGUF es una conversión al formato GGUF del checkpoint Qwen4-35B-A3B-OBLITERATED, un derivado del modelo base Qwen4-35B-A3B de Alibaba Qwen que ha sido modificado (perfil "BT6") para reducir su comportamiento de rechazo. El autor de la conversión es NoahsArk98, mientras que el derivado fuente procede de la organización OBLITERATUS. El modelo se distribuye exclusivamente como artefacto cuantizado Q4_K_M pensado para su ejecución con llama.cpp.

El modelo base es un transformer de tipo Mixture of Experts con 35B parámetros totales y aproximadamente 3B parámetros activos por token (de ahí el sufijo A3B), aunque el repositorio safetensors reporta 55.518.065.792 parámetros reales en el checkpoint fuente. La conversión elimina las capacidades de visión y MTP (multi-token prediction) presentes en el modelo original y se limita a generación de texto.

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantización GGUF de un modelo Qwen4 con soporte reciente en llama.cpp; por otro, advierte de que se trata de un "research preview" no cualificado para producción, con comportamiento de rechazo reducido y sin evaluación de retención de calidad ni de seguridad tras la cuantización. El autor lo publica como conversión preservada, no como modelo listo para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Qwen4-35B-A3B; 40 bloques, 882 tensores en el GGUF |
| Parametros totales | 35B nominales (sufijo A3B); 55.518.065.792 en el checkpoint safetensors fuente |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No especificada en la información disponible; la configuración de prueba usó 4.096 tokens |
| Tipos de cuantizacion | Solo Q4_K_M (receta mixta: embedding IQ4_NL, 304 tensores Q8_0, 120 Q4_K, 133 BF16, 324 F32; sin imatrix) |
| Idiomas soportados | No disponible |
| Licencia | "other"; enlaza a la licencia de Qwen/Qwen4-35B-A3B |
| Formato de pesos | GGUF dividido en 3 shards (32.897.838.880 bytes en total) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) del modelo Qwen4-35B-A3B, con 40 bloques y 882 tensores en la representación GGUF. El derivado OBLITERATUS aplica una modificación denominada BT6 sobre el checkpoint original Qwen/Qwen4-35B-A3B (revisión 849378c8db0d4537b7c6731738147378729d8920), cuyo efecto declarado es la reducción del comportamiento de rechazo. No se detallan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO.

La conversión a GGUF se realizó con llama.cpp (PR #33626, commit c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06), usando `--outtype bf16 --no-mtp` y cuantizando posteriormente desde el maestro BF16. El perfil es solo texto: se excluyeron visión y MTP (el checkpoint fuente modificado no contiene tensores MTP). Se verificaron los SHA-256 de origen y salida y se incluyen `SHA256SUMS` y `GGUF-MANIFEST.json`. No se aplicó imatrix en la cuantización.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de tokenizador compatible con la revisión base de Qwen4.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B (no re-evaluados tras la cuantización).
- Comportamiento de rechazo reducido por la modificación BT6 del checkpoint fuente.
- Ejecución en CPU mediante llama.cpp (configuración probada con `-ngl 0`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Sin capacidades de visión (no incluidas en la conversión).
- Sin MTP / decodificación multi-token (no incluida).
- Soporte de tool calling y agentes: no confirmado en la información disponible para este artefacto.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre modificación de comportamiento de rechazo: el artefacto permite estudiar en local cómo la edición BT6 del checkpoint fuente afecta a las respuestas del modelo en un entorno GGUF reproducible, con hashes verificables.
- Evaluación de cuantización Q4_K_M sobre un MoE de 35B: útil para medir la degradación de calidad de una receta mixta (Q8_0, Q4_K, BF16, F32) frente al BF16 fuente en tareas controladas.
- Despliegue en CPU para pruebas de integración: la configuración validada con `-ngl 0`, `-t 32` y `-c 4096` permite montar un endpoint de chat ligero en máquinas sin GPU para validar pipelines de tokenización y plantillas.
- Reproducibilidad de conversiones GGUF: los manifiestos, checksums y comandos documentados sirven como referencia para auditar el proceso de conversión con llama.cpp PR #33626.
- Experimentación con prompts de sistema explícitos: dado el comportamiento de rechazo reducido, encaja en entornos de laboratorio donde el operador controla el system prompt y aplica pasarelas de política y registro de auditoría.
- Comparación de derivados comunitarios de Qwen4: permite contrastar el derivado OBLITERATUS con el modelo stock en tareas de texto, siempre que se asuma que no hay cualificación de calidad ni de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las cifras del checkpoint fuente son reportadas por dicho origen y no constituyen afirmaciones sobre esta conversión GGUF, y que la retención de calidad y seguridad tras la cuantización no ha sido evaluada.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto Q4_K_M ocupa 32,9 GB en disco; en GPU requiere al menos ese tamaño más overhead de contexto y caché KV, por lo que no cabe en GPUs de consumo de 24 GB sin offloading parcial.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU; el autor no probó inferencia en GPU ("GPU inference: Not tested"), por lo que cualquier valor es estimado.
- GPU de consumo: no cabe en RTX 4090 (24 GB) de forma completa; requeriría offloading a CPU/RAM o partición de capas (`-ngl` parcial) con penalización de latencia.
- CPU: configuración validada con llama.cpp, `-ngl 0`, `-t 32`, `-c 4096`, `--no-warmup`, `--simple-io`.
- Opciones de despliegue: llama.cpp (PR #33626 o release posterior validada con soporte Qwen4); no se documentan vLLM, TGI, Ollama ni otros backends para este artefacto.
- Latencia y throughput: no disponibles; no se publicaron mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-GGUF (este) | 35B (3B activos) | No disponible | GGUF Q4_K_M | other (Qwen4) | Research preview, sin cualificar |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (fuente) | 35B (3B activos) | No disponible | BF16 safetensors | other (Qwen4) | Checkpoint fuente del derivado |
| Qwen/Qwen4-35B-A3B (base original) | 35B (3B activos) | No disponible | safetensors | Qwen4 | Modelo stock de referencia |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada; la comparativa se limita a formato, licencia y estado de cualificación.

## Limitaciones y advertencias

- Research preview no cualificado para producción: calidad, seguridad, GPU y contexto largo no han sido evaluados.
- Visión y MTP no incluidas; el checkpoint fuente modificado carece de tensores MTP.
- Comportamiento de rechazo reducido: requiere system prompts explícitos, pasarelas de política y registro de auditoría; las salvaguardas a nivel de aplicación son responsabilidad del operador.
- Sin evaluación de retención de calidad ni de seguridad tras la cuantización Q4_K_M.
- Paridad token a token con el tokenizador nativo (encoder/Jinja) no evaluada.
- Contexto largo no probado más allá de la configuración de humo de 4.096 tokens.
- Inferencia en GPU no probada por el autor.
- Licencia "other" que remite a la licencia de Qwen4: revisar términos de uso aceptable antes de uso comercial o redistribución.
- Riesgo de alucinación y sesgos: no documentados específicamente para este artefacto; heredados del modelo base sin evaluación.
- Idiomas soportados no declarados.
- Descargas y likes nulos en el momento de la ficha: ecosistema de validación mínimo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NoahsArk98/Qwen4-35B-A3B-OBLITERATED-GGUF
- Modelo fuente (derivado): https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Conversor llama.cpp (PR #33626): https://github.com/ggml-org/llama.cpp/pull/33626
