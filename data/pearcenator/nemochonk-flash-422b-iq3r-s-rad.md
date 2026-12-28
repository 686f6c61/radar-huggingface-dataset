# Pearcenator/NemoChonk-Flash-422B-IQ3R-S-RAD

## Resumen

NemoChonk-Flash-422B-IQ3R-S-RAD es un contenedor de pesos cuantizados (formato Radiance, cuantización IQ3R) derivado del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicado por el usuario Pearcenator en Hugging Face. Se trata de una variante de 422.000 millones de parámetros totales con 24.000 millones activos (arquitectura MoE según el sufijo A24B), orientada a tareas de imagen-texto-a-texto (pipeline image-text-to-text) y empaquetada en un repositorio de 378,5 GB.

Su relevancia actual es fundamentalmente histórica: la model card lo marca explícitamente como "deprecated" y "redirect", e indica que el contenedor original sin podar de 176,27 GiB ha sido retirado para eliminar almacenamiento duplicado. El autor redirige a la versión activa, Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD, un contenedor podado sin pérdida de 165,60 GiB que sirve los mismos pesos en formato GPTQ IQ3R, con todos los ficheros auxiliares (vocabulario de draft, plantilla Jinja, LICENSE.md, SHA256SUMS.txt y configuraciones de servicio TP4/TP2 y streaming de 1M) alojados en ese repositorio.

Por tanto, esta ficha describe un artefacto que ya no debe desplegarse en producción: cualquier evaluación o integración nueva debería hacerse sobre la release podada. Aun así, se documentan sus especificaciones, porque las del contenedor retirado coinciden en casi todo con las de su sucesor salvo el tamaño en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE), tipo transformer; detalles exactos no disponibles |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | No disponible en la informacion proporcionada; el contenedor sucesor referencia configuracion de streaming de 1M |
| Tipos de cuantizacion | IQ3R (formato Radiance); el contenedor sucesor usa IQ3R GPTQ con poda sin perdida |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (identificador "other", fichero LICENSE.md) |
| Formato de pesos | Contenedor Radiance (.rad); el sucesor en GPTQ IQ3R |
| Tamano del repositorio | 378,5 GB; contenedor retirado de 176,27 GiB |
| Pipeline | image-text-to-text |
| Modelo base | mistralai/NemoChonk-Flash-422B-A24B-Preview |
| Libreria | radiance |
| Estado | Deprecated / redirect a Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de 422B parámetros totales con 24B activos por token, según el sufijo A24B del identificador y la nomenclatura "Flash-422B" del modelo base. No se dispone de información sobre el número de capas, el número de expertos, la dimensión oculta, el mecanismo de enrutamiento ni de innovaciones concretas de atención (linear, decodificación especulativa nativa, etc.) más allá de la referencia a una plantilla Jinja de chat (mistrallarge5.jinja) y a un vocabulario de modelo draft (nemochonk-draft-vocab.txt) en el contenedor sucesor, lo que sugiere soporte para decodificación especulativa mediante un draft model.

Tampoco se han publicado datos de entrenamiento en la información disponible: no consta el número de tokens, la composición del corpus, ni si hubo alineamiento mediante RLHF, DPO o similar. El contenedor aquí descrito es exclusivamente un artefacto de cuantización: la única "operación" documentada es la creación de un contenedor Radiance IQ3R sin poda, posteriormente sustituido por una versión podada sin pérdida de 165,60 GiB.

## Capacidades

- Generación y procesamiento de imagen-texto-a-texto (pipeline image-text-to-text), según el pipeline tag declarado.
- Capacidad multimodal de entrada (imágenes y texto) y salida textual, implícita en el pipeline image-text-to-text.
- Generación de texto y razonamiento inferida por su naturaleza de LLM MoE, aunque la information disponible no detalla capacidades específicas.
- Soporte de decodificación especulativa mediante draft model (inferido por la presencia de nemochonk-draft-vocab.txt en el contenedor sucesor).
- Soporte de streaming de contexto largo y despliegue tensor-parallel TP2/TP4 en el contenedor sucesor, según las configuraciones de servicio referenciadas.
- Tool calling, function calling, uso como agente, capacidades multilingües y modo de razonamiento explícito ("thinking mode"): no disponibles en la informacion proporcionada.

## Casos de uso

- Migración y auditoría de artefactos: usar este repositorio solo para verificar firmas SHA256 y confirmar qué contenedor se distribuyó antes del retiro; los despliegues reales deben apuntar al sucesor podado.
- Evaluación comparativa de cuantizaciones: comparar la precisión del IQ3R sin poda (176,27 GiB) frente a la versión podada sin pérdida (165,60 GiB), ya que el autor la califica como sin pérdida, para validar que la poda no degrada la calidad.
- Referencia de rendimiento en clúster: los datos publicados por el autor sobre el sucesor en 4x Radeon R9700 (162,0 tok/s ponderado en decodificación, 371,6 tok/s con concurrencia c=8 y 4.668,4 tok/s en prefill en frío de 64K) sirven como línea base para dimensionar hardware equivalente en un MoE de 422B/24B activos.
- Procesamiento multimodal de documentación técnica: en una hipotética explotación del modelo base, extracción de texto e interpretación de tablas y planos en flujos de ingeniería, aprovechando la entrada de imagen y la ventana de contexto extensa.
- Integración en pipelines de streaming de contexto largo con el caso de uso referenciado en el contenedor sucesor (configuración 1M-streaming), útil para ingestión de documentos largos con imágenes intercaladas.
- Servicio en servidores multi-GPU con paralelismo de tensores TP2/TP4 usando las configuraciones de servicio proporcionadas, cuando el objetivo es servir un MoE grande con memoria repartida entre varias tarjetas de 32 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks sobre calidad de modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta métricas de rendimiento de inferencia para el contenedor sucesor, no para este, en el siguiente escenario: 4x R9700, Radiance v2.13.0 + TP4-Lab, ABI 53, 210 W, tp-wire exact y BetterBench 26.12.2.2.

| Metrica (sucesor podado, 4x R9700) | Valor |
|---|---|
| Decodificacion ponderada | 162,0 tok/s |
| Decodificacion con concurrencia 8 | 371,6 tok/s |
| Prefill en frio de 64K | 4.668,4 tok/s |

## Requisitos de hardware

- VRAM para inferencia: el contenedor original ocupaba 176,27 GiB; el sucesor podado ocupa 165,60 GiB. Con cuantización IQ3R, el peso en memoria está en torno a esos valores, por lo que no cabe en una única GPU de 80 GB ni en 2x 80 GB.
- GPU recomendadas: 4x GPU de 32 GB (el autor valida 4x Radeon R9700 con paralelismo TP4) o, al menos, 3x H100 80 GB / A100 80 GB si se emplea paralelismo de estado de mayor tamaño; no hay datos específicos para estas últimas.
- GPU de consumo: descartado para RTX 4090 o similares; el contenedor necesita más de 160 GiB solo de pesos.
- Opciones de despliegue: runtime Radiance (librería "radiance"), con configuración suministrada para TP4, TP2 y streaming de 1M. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Rendimiento esperado: 162,0 tok/s ponderado y 371,6 tok/s con concurrencia 8 en 4x R9700 a 210 W (datos del sucesor equivalente); el throughput en clúster de 80 GB no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-IQ3R-S-RAD (este) | 422B MoE, 24B activos | No disponible | No disponible | Mistral 5 Ecosystem Open Weight License | Retirado / deprecated |
| Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD | 422B MoE, 24B activos | No disponible; config 1M streaming | 162,0 tok/s ponderado en 4x R9700 | Mistral 5 Ecosystem Open Weight License | Activo (sustituye a este) |
| Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD | 95B MoE, 7B activos | No disponible | 100% VRAM en 4x 32 GB | No disponible en la información | Activo |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B MoE, 24B activos | No disponible | No disponible | Mistral 5 Ecosystem Open Weight License | Base para cuantizaciones |

## Limitaciones y advertencias

- El repositorio está marcado como "deprecated" y "redirect": el contenedor original ha sido retirado por el autor y no debe usarse. Cualquier descarga nueva debe apuntar al repositorio podado.
- Sesgos: no disponibles en la información proporcionada; al ser un modelo multimodal, es probable (sin datos) el sesgo típico de modelos entrenados en corpus web.
- Riesgo de alucinación: no cuantificado; no hay evaluaciones publicadas.
- Idiomas: la información sobre idiomas soportados no está disponible, por lo que no se recomienda asumir cobertura multilingüe amplia, especialmente en castellano.
- Licencia: la Mistral 5 Ecosystem Open Weight License impone condiciones adicionales; el identificador "other" indica que no es una licencia estándar OSI. Antes de uso comercial hay que revisar LICENSE.md del repositorio, que no está en la información disponible.
- Cuantización IQ3R: la cuantización de baja precisión puede degradar tareas sensibles como matemáticas o tipos de código; el autor indica que la versión podada es sin pérdida frente a esta, pero no hay métricas de calidad publicadas.
- El tamaño del repositorio (378,5 GB) indica duplicación de ficheros derivada del contenedor retirado; no confundir con el tamaño real de despliegue (176,27 GiB en este, 165,60 GiB en el sucesor).
- No hay información sobre tool calling, agentes o function calling; no debe asumirse su disponibilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-IQ3R-S-RAD
- Repositorio sucesor activo: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-GPTQ-RAD
- Alternativa más pequeña sugerida: https://huggingface.co/Pearcenator/NemoChonk-Nano-95B-IQ8R-Head-TP4-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia (referenciada en la model card como LICENSE.md del repositorio): no disponible como URL directa en la información proporcionada
