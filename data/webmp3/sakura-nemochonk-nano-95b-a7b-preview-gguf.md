# webmp3/Sakura-NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

Sakura-NemoChonk-Nano-95B-A7B-Preview-GGUF es una redistribución comunitaria de cuantizaciones GGUF del modelo Mistral 5 Nano Preview (NemoChonk), un modelo de mezcla de expertos (MoE) de 95.192.439.439 parámetros totales y 6,7B de parámetros activos por token, desarrollado por Mistral AI. El repositorio, publicado por el usuario webmp3, empaqueta los pesos en tres archivos GGUF de 30,3 GB, 36,3 GB y 41,4 GB para su uso en Macs de 48 GB y 64 GB y en GPUs de 32 GB a 48 GB.

El modelo base es de tipo texto únicamente y está orientado a generación conversacional con niveles de esfuerzo de razonamiento configurables (`low`, `high` y `max`). Esta versión cuantizada emplea la técnica DMix e imatrix para comprimir los expertos a IQ2_XXS/IQ3_XXS, manteniendo las proyecciones de atención, el experto compartido y las proyecciones latentes en Q6_K, y el router, gating e indexer en Q8_0 o superior.

Su relevancia radica en que permite ejecutar un modelo MoE de ~95B en hardware de consumo y estaciones de trabajo de gama alta mediante llama.cpp (build b13445 o superior), a costa de una pérdida de fidelidad frente al modelo original. No es una publicación oficial de Mistral y los archivos no han sido probados en inferencia real por el redistribuidor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer |
| Parámetros totales | 95.192.439.439 |
| Parámetros activos | 6,7B por token |
| Longitud de contexto | 32.768 tokens (configuración recomendada en llama.cpp) |
| Tipos de cuantización | Q2_K (2,6 bits/peso medio), IQ3_XXS (3,05 bits/peso medio), Q3_K_S (3,5 bits/peso medio); expertos IQ2_XXS/IQ3_XXS, atención/shared expert/latentes Q6_K, router/gating/indexer Q8_0 o superior |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95,2B de parámetros totales y 6,7B activos por token, lo que permite un coste de inferencia comparable a un modelo denso de ~7B pese al tamaño total. La cuantización redistribuida conserva las proyecciones de atención, el experto compartido y las proyecciones latentes en Q6_K, y el router, gating e indexer en Q8_0 o superior; los expertos se recuantizan desde los pesos MXFP4 originales de Mistral a IQ2_XXS/IQ3_XXS, y el archivo de 41,4 GB mantiene las down-projections de expertos de diez capas en los códigos MXFP4 propios de Mistral. La tabla de embeddings (0,9 GB) permanece en RAM del sistema y se almacena en Q4_K en el archivo de 30,3 GB.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. El modelo soporta niveles de esfuerzo de razonamiento (`low`, `high` por defecto, `max`) configurables por petición mediante `"reasoning_effort"`. Los archivos no incluyen proyector de visión ni cabeza de predicción multi-token.

## Capacidades

- Generación de texto conversacional en modo chat (`-cnv` en llama.cpp).
- Razonamiento con esfuerzo configurable (`low`, `high`, `max`) por petición.
- Razonamiento matemático y resolución de problemas (evaluado en GSM8K por el autor fuente).
- Seguimiento de instrucciones (evaluado en IFEval por el autor fuente).
- Soporte de plantilla Jinja (`--jinja`) para formatos de chat.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Visión y audio: no soportados (modelo solo texto).

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto usando llama-server con `--jinja`, adecuado para equipos con 32-48 GB de VRAM o Macs de 48-64 GB.
- Razonamiento matemático asistido: el modelo base obtiene resultados sólidos en GSM8K según el autor fuente; la versión cuantizada no muestra diferencia medible en GSM8K (200 problemas) frente al original, por lo que es viable para resolución de problemas aritméticos en local.
- Seguimiento de instrucciones estructuradas: con puntuaciones IFEval de 0,870 (30,3 GB), 0,875 (36,3 GB) y 0,895 (41,4 GB) frente a 0,905 del original, es adecuado para tareas de instrucción con requisitos de formato estrictos en entornos con recursos limitados.
- Prototipado y evaluación de modelos MoE de gran tamaño: permite a investigadores probar un MoE de ~95B en hardware de consumo antes de decidir si escalar a infraestructura de servidor con el modelo sin cuantizar.
- Despliegue en Mac con memoria unificada: los archivos de 30,3 GB y 36,3 GB están pensados para Macs de 48 GB (ajustando `iogpu.wired_limit_mb` si es necesario) y el de 41,4 GB para Macs de 64 GB.
- Integración en aplicaciones de escritorio con llama.cpp: LM Studio, Ollama y KoboldCpp pueden cargar los archivos una vez que su llama.cpp incluya el soporte de NemoChonk (PR 35028, build b13445 o superior), aunque el redistribuidor no los ha probado.
- Generación de texto con control de creatividad: la configuración recomendada por Mistral (temperatura 1.0, top_p 1.0, min_p 0.005) permite ajustar el muestreo para distintos perfiles de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible para esta versión cuantizada. El redistribuidor incluye una imagen con los benchmarks publicados por Mistral del modelo original (medidos por Artificial Analysis a máximo esfuerzo de razonamiento), pero no reproduce esos números en texto y advierte de que describen el modelo sin cuantizar.

Datos parciales medidos por el autor fuente de los archivos (no reproducidos por el redistribuidor):

| Métrica | 30,3 GB (Q2_K) | 36,3 GB (IQ3_XXS) | 41,4 GB (Q3_K_S) | Original |
|---|---|---|---|---|
| IFEval (200 prompts, estricto, low effort, greedy) | 0,870 | 0,875 | 0,895 | 0,905 |
| GSM8K (200 problemas, low effort, greedy) | sin diferencia medible | sin diferencia medible | sin diferencia medible | referencia |
| Coincidencia del token top con el original | ~89% | ~88% | ~91% | 100% |

## Requisitos de hardware

- VRAM para pesos en GPU: 29,8 GB (Q2_K, archivo de 30,3 GB), 35,4 GB (IQ3_XXS, archivo de 36,3 GB) y 40,5 GB (Q3_K_S, archivo de 41,4 GB). La tabla de embeddings de 0,9 GB permanece en RAM del sistema.
- GPUs recomendadas: 32 GB para Q2_K; 40 GB o superior para IQ3_XXS; 48 GB para Q3_K_S. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Macs: 48 GB para Q2_K (presupuesto por defecto) y para IQ3_XXS con presupuesto de GPU de 36 GiB; 64 GB para Q3_K_S. El presupuesto de memoria GPU por defecto en Mac puede elevarse con `iogpu.wired_limit_mb`.
- Cabe en GPU de consumo de gama alta con 32 GB o más (por ejemplo, tarjetas de 32 GB y 48 GB); no cabe en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp (build b13445 o superior, PR 35028), llama-server, llama-cli; LM Studio, Ollama y KoboldCpp una vez que su llama.cpp incluya el soporte (no probados por el redistribuidor). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles. El redistribuidor indica que la prueba real de inferencia está "untested by us" en el momento del lanzamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sakura-NemoChonk-Nano-95B-A7B-Preview-GGUF (esta ficha) | 95,2B totales / 6,7B activos | 32.768 tokens (recomendado) | Mistral 5 Ecosystem Open-Weight License | GGUF en Hugging Face, 2.486 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95,2B totales / 6,7B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | Pesos originales en Hugging Face |
| Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-GGUF (fuente de los archivos) | 95,2B totales / 6,7B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | GGUF en Hugging Face, incluye un archivo adicional de 26,8 GB |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Ninguno de los archivos es el modelo original: la coincidencia del token top con el original es de ~89% (30,3 GB), ~88% (36,3 GB) y ~91% (41,4 GB) según el autor fuente.
- La recuantización a 2,6-3,5 bits por peso reduce la calidad frente al modelo sin cuantizar; el redistribuidor no ha medido cuánto.
- Sin proyector de visión ni cabeza de predicción multi-token: solo texto.
- Construido para el modelo Preview; la versión final de Mistral requerirá archivos nuevos.
- Prueba real de inferencia no realizada por el redistribuidor ("untested by us"); no se reclama ninguna puntuación de calidad propia.
- Licencia: Mistral 5 Ecosystem Open-Weight License (MIT modificada). Las empresas que ofrezcan el modelo como servicio o con más de 1.000 millones de dólares de ingresos anuales necesitan un acuerdo separado con Mistral.
- Requiere llama.cpp build b13445 o superior (PR 35028, fusionado el 17 de diciembre de 2026); las aplicaciones con llama.cpp antiguo reportarán arquitectura desconocida.
- Idiomas soportados no disponibles; sesgos conocidos no disponibles; riesgo de alucinación no cuantificado en la información proporcionada.
- Los archivos fueron copiados sin cambios desde Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-GGUF (revisión `3580f5ed7a17`); el redistribuidor no los fabricó ni midió.

## Enlaces

- Repositorio GGUF: https://huggingface.co/webmp3/Sakura-NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio fuente de los archivos: https://huggingface.co/Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-GGUF/tree/3580f5ed7a17d52466f4d71044dd1e1d1c6ccb18
- Licencia: LICENSE.md incluido en el repositorio
- llama.cpp (soporte NemoChonk, PR 35028, build b13445 o superior): no se proporciona URL directa en la información disponible
