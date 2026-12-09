# sadasdffs/Qwen4-35B-A3B-OBLITERATED-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-GGUF es una conversión al formato GGUF del checkpoint Qwen4-35B-A3B-OBLITERATED, una variante modificada del modelo Qwen4-35B-A3B de Alibaba. La conversión la publica el usuario sadasdffs a partir del derivado de OBLITERATUS, que aplica una modificación (denominada BT6 en la model card) orientada a reducir el comportamiento de rechazo del modelo original. El artefacto se distribuye cuantizado en Q4_K_M y está pensado para ejecutarse con llama.cpp.

El modelo es de tipo Mixture of Experts (MoE): el nombre indica 35B de parámetros totales y 3B activos por token, aunque los safetensors del repositorio declaran 55.518.065.792 parámetros reales, una discrepancia que la model card no aclara. La conversión es exclusivamente de texto: no incluye visión ni MTP (multi-token prediction), y se marca explícitamente como *research preview* no cualificada para producción.

La relevancia de esta ficha es acotada: el repositorio tiene cero descargas y cero likes, la verificación se limita a comprobaciones estructurales, checksums, tokenizer y una prueba de inferencia en CPU con 4.096 tokens de contexto. No hay evaluación de calidad ni de seguridad tras la cuantización, ni pruebas en GPU, ni benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer; 40 bloques, 882 tensores en el GGUF |
| Parametros totales | 55.518.065.792 según safetensors; la nomenclatura del modelo indica 35B |
| Parametros activos | 3B por token (según nomenclatura A3B; no verificado en la información disponible) |
| Longitud de contexto | No disponible como spec oficial; la única configuración probada es de 4.096 tokens |
| Tipos de cuantizacion | Q4_K_M mixta: IQ4_NL en embeddings por capa, 304 tensores Q8_0, 120 Q4_K, 133 BF16, 324 F32; sin imatrix |
| Idiomas soportados | No disponible |
| Licencia | other (remite a la licencia upstream de Qwen4) |
| Formato de pesos | GGUF (3 shards, 32.897.838.880 bytes en total) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura Mixture of Experts, con 40 bloques y 882 tensores en la representación GGUF. El checkpoint fuente es un BF16 en safetensors de tres shards y 111.929.471.344 bytes, derivado de Qwen/Qwen4-35B-A3B en la revisión 849378c8db0d4537b7c6731738147378729d8920. La modificación BT6 aplicada por OBLITERATUS no se detalla técnicamente en la model card: solo se indica que reduce el comportamiento de rechazo, sin especificar metodología (fine-tuning, abliteration por edición de pesos, DPO u otra).

La conversión se realizó con llama.cpp (PR #33626, commit c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06) usando `--outtype bf16 --no-mtp`, y la cuantización se aplicó después sobre el maestro BF16. No se empleó imatrix, lo que implica que la receta Q4_K_M es genérica y no está calibrada con datos. La model card no aporta datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de tokenizer compatible con Qwen4.
- Razonamiento y respuesta a instrucciones, heredados del modelo base Qwen4-35B-A3B.
- Ejecución en CPU mediante llama.cpp, validada en una prueba de humo con 4.096 tokens de contexto.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere despliegue vía infraestructura de inferencia estándar.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Visión: no incluida en esta conversión.
- MTP (multi-token prediction): no incluido; el fuente modificado no tiene tensores MTP.
- Tool calling y function calling: no documentado en la información disponible.
- Modo thinking: no documentado en la información disponible.

## Casos de uso

- Investigación sobre modificación de comportamiento: el modelo permite estudiar cómo la edición BT6 afecta al comportamiento de rechazo en un MoE de gran tamaño, comparándolo con el Qwen4 original en tareas de evaluación de seguridad.
- Evaluación de cuantización sin imatrix: sirve para medir la degradación de calidad de una receta Q4_K_M genérica frente al BF16 fuente en tareas de razonamiento y generación, dado que la model card no incluye esa evaluación.
- Inferencia en CPU: la configuración probada (`-ngl 0`, 32 hilos, 4.096 tokens) permite ejecutar el modelo en servidores sin GPU, útil para entornos de validación o prototipado de bajo presupuesto.
- Pruebas de pipelines llama.cpp: el artefacto valida la carga de tokenizer, plantilla de chat y shards múltiples, por lo que sirve como caso de prueba para integraciones de llama.cpp con soporte Qwen4.
- Reproducción de procedencia: los ficheros SHA256SUMS y GGUF-MANIFEST.json permiten auditar la cadena de conversión desde el BF16 fuente hasta el GGUF cuantizado.
- Experimentación con guardrails: dado el comportamiento de rechazo reducido, es un banco de pruebas para diseñar system prompts de operador, pasarelas de política y registro de auditoría a nivel de aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las cifras del modelo fuente son reportadas por dicho fuente y no constituyen afirmaciones sobre este GGUF. La cualificación cubre solo estructura, checksums, tokenizer y una generación de humo en CPU; la retención de calidad y seguridad tras la cuantización no se ha evaluado.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M ocupa 32,9 GB, por lo que la inferencia completa en GPU requiere al menos unos 34-36 GB de VRAM considerando overhead de contexto y caché KV.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU con RTX 4090 (24 GB cada una) usando offload parcial.
- Consumer GPU: no cabe completo en una RTX 4090 de 24 GB en Q4_K_M; requeriría offload de capas a CPU o una cuantización menor (no publicada en este repo).
- Despliegue: llama.cpp (versión validada o PR #33626), con soporte CUDA compilado para GPU; la configuración probada es CPU con `-ngl 0`.
- Latencia y throughput: no disponibles; solo se confirma que la generación de humo en CPU con 32 hilos y 4.096 tokens funciona, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-GGUF (este) | 35B nominales / 55,5B safetensors, 3B activos | No disponible (probado 4.096) | other | GGUF Q4_K_M, 3 shards |
| Qwen/Qwen4-35B-A3B (base) | 35B, 3B activos | No disponible en esta información | Licencia Qwen4 | Pesos originales en Hugging Face |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (fuente) | 35B, 3B activos | No disponible en esta información | other | BF16 safetensors, 111,9 GB |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado como *research preview*: no está cualificado para producción ni para uso crítico.
- Comportamiento de rechazo reducido por la modificación BT6: requiere system prompts de operador explícitos, pasarelas de política y registro de auditoría; los guardrails de aplicación son responsabilidad del operador.
- Sin evaluación de calidad ni de seguridad tras la cuantización: no hay garantía de equivalencia con el checkpoint fuente.
- Inferencia en GPU no probada; solo se validó CPU con 4.096 tokens de contexto.
- Visión y MTP no incluidos.
- Discrepancia entre el nombre (35B) y los parámetros reales en safetensors (55,5B), no aclarada en la model card.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero heredados del modelo base y potencialmente alterados por la modificación.
- Licencia "other" que remite a la licencia upstream de Qwen4: es necesario revisar los términos de uso aceptable antes de uso comercial o redistribución.
- Repositorio sin descargas ni validación comunitaria; procedencia verificable por checksums pero sin revisión independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sadasdffs/Qwen4-35B-A3B-OBLITERATED-GGUF
- Modelo fuente: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Conversor llama.cpp (PR #33626): https://github.com/ggml-org/llama.cpp/pull/33626
