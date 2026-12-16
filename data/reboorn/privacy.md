# reboorn/privacy

## Resumen

reboorn/privacy es un modelo de deteccion de informacion sensible y ejecucion dinamica de politicas de privacidad, desarrollado por el usuario reboorn sobre el modelo base Qwen/Qwen3.5-4B. Se trata de un fine-tuning completo del backbone de lenguaje (con el codificador visual congelado) entrenado con la receta SchemaPO-v5.6 sobre el conjunto Clean V4.2, orientado a despliegue on-device en tareas de extraccion de informacion sensible y cumplimiento de politicas en conversaciones multi-turno.

El modelo se publica en precision nativa BFloat16 (un unico archivo `model.safetensors` de 10,35 GB) y declara compatibilidad con `transformers`, `vLLM` y `SGLang`. Su relevancia radica en que aborda un problema poco cubierto por los modelos generalistas: no solo detectar PII, sino mantener un registro de preferencias y aplicar politicas de privacidad de forma dinamica a lo largo de una sesion, con metricas especificas de fuga cero (zero-leak) y cumplimiento P0.

Con aproximadamente 5.175 millones de parametros totales segun los metadatos del Hub y licencia Apache 2.0, es un modelo pequeno lo bastante como para ejecutarse en GPU de consumo, lo que encaja con su propuesta de privacidad on-device.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con codificador visual congelado y backbone de lenguaje ajustado a parametros completos) |
| Parametros totales | 5.174.964.736 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (publicado en BFloat16 nativo; compatible con cuantizacion estandar de vLLM/SGLang no confirmada en la model card) |
| Idiomas soportados | no disponible (el benchmark REDACT-80 cubre EN y ZH_CN) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BFloat16, archivo unico de 10.350.019.328 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, una arquitectura `Qwen3_5ForConditionalGeneration` de tipo conditional generation con codificador visual congelado y backbone de lenguaje ajustado a parametros completos. El entrenamiento se realizo en dos fases: primero un SFT de 1,00 epoca sobre Clean V4.2 (54.784 filas de entrenamiento, 856 pasos) y despues un RL de 1,00 epoca con SchemaPO-v5.6 (96 pasos, semilla 20261209), ejecutado sobre 16 GPU NVIDIA A100-SXM4 de 40 GB. El pool de RL congelado consta de 3.072 elementos con 1,00 epoca.

La innovacion destacable es la propia receta SchemaPO-v5.6, orientada a deteccion de privacidad y ejecucion dinamica de politicas, junto con el conjunto Clean V4.2 disenado para evitar solapamiento (zero-overlap) entre fases de entrenamiento y evaluacion. No se detalla en la informacion disponible la composicion del dataset, el uso de RLHF/DPO ni tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Extraccion de informacion sensible (PII) y deteccion de privacidad en texto.
- Ejecucion dinamica de politicas de privacidad a lo largo de conversaciones multi-turno, manteniendo un registro de preferencias (ledger).
- Cumplimiento de politicas con metricas de zero-leak y cumplimiento P0.
- Procesamiento multimodal image-text-to-text (segun los tags del Hub y el pipeline declarado), con codificador visual congelado.
- Generacion de texto conversacional y modo base para tareas de QA sobre sesiones.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los benchmarks cubren EN y ZH_CN).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Redaccion y anonimizacion de documentos en local: el modelo detecta entidades sensibles y aplica reglas de redaccion antes de que el texto salga del dispositivo, aprovechando su tamano de 4B para ejecucion on-device.
- Cumplimiento de politicas de privacidad en asistentes conversacionales: mantiene un registro de preferencias y aplica politicas dinamicas en sesiones multi-turno, con metricas declaradas de cumplimiento P0 del 98,20 %.
- Filtrado de PII en pipelines de datos de entrenamiento: extrae y clasifica informacion sensible en lotes de texto antes de alimentar modelos o bases de datos, con F1 estricto macro-4 del 87,38 % en PII-Bench Task 1 con few-shot.
- Auditoria de conversaciones de atencion al cliente: analiza transcripciones para detectar fugas de datos personales y verificar que el agente respeto las politicas configuradas.
- Enmascarado de datos en formularios y tickets: aplica reglas de redaccion sobre texto libre en ingles y chino, usando REDACT-80 como referencia de rendimiento en tareas de redaccion parcial.
- Despliegue en servidores de inferencia con vLLM o SGLang: el modelo se sirve con `vllm serve reboorn/privacy --dtype bfloat16`, lo que facilita integrarlo en servicios de moderacion o preprocesado de datos.
- Evaluacion de agentes con memoria: el benchmark PersonaMem-v2 y AMP-Bench Direct-Session QA lo orientan a tareas de QA sobre sesiones y memoria de usuario, util en asistentes personalizados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| PrefLedger-CL v2.2 (1.000 episodios / 3.310 turnos) | 4-Tuple F1 / Pref F1 / Final Ledger / P0 Compliance / Mem0 Zero-Leak | 84,74 % / 83,99 % / 86,90 % / 98,20 % / 86,45 % |
| AMP-Bench 1.892 (coarse_plus_nel / Portable) | Unit F1 | 87,30 % / 89,89 % (fail=0) |
| AMP-Bench Direct-Session QA (2.400 preguntas) | All QA / Privacy QA / Raw Leakage | 70,75 % / 66,55 % / 13,87 % |
| PII-Bench Task 1 (1.621 filas) | 0-shot / FS4 Strict Macro-4 F1 | 85,91 % / 87,38 % |
| PersonaMem-v2 (1.223 mensajes) | Micro F1 | 69,93 % |
| Nemotron-2000 | Exact Typed F1 | 79,78 % |
| REDACT-80 (EN+ZH_CN) | Repaired Partial F1 | 53,16 % |

No se han publicado resultados de benchmarks comparativos con modelos similares en la informacion disponible; los datos anteriores son resultados propios del autor sobre conjuntos de evaluacion especificos de la receta SchemaPO.

## Requisitos de hardware

- VRAM estimada para inferencia en BFloat16: aproximadamente 10,35 GB solo de pesos, mas memoria de activaciones y KV cache; se recomienda al menos 16 GB de VRAM para contexto moderado.
- GPU recomendadas: NVIDIA A100-SXM4 40 GB (usada en entrenamiento), H100, A10G o L40S para servicio en produccion.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BFloat16; en RTX 3090 (24 GB) tambien es viable. En GPU de 16 GB seria necesario cuantizar, aunque no se documentan formatos de cuantizacion publicados.
- Opciones de despliegue: `transformers`, `vLLM` (`vllm serve reboorn/privacy --dtype bfloat16`) y `SGLang`, segun la model card. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reboorn/privacy | 5,17 B | no disponible | Privacidad y politicas (SchemaPO) sobre Qwen3.5-4B | Apache 2.0 | Hugging Face (121 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Modelo generalista multimodal | no disponible | Hugging Face |
| Modelos de deteccion de PII especializados | no disponible | no disponible | Extraccion de PII | variable | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria; los unicos datos ciertos son el modelo base Qwen/Qwen3.5-4B y los resultados propios del autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo se evalua en ingles y chino, por lo que su comportamiento en castellano no esta documentado.
- Riesgo de alucinacion: no se reportan metricas especificas de alucinacion; en tareas de extraccion de entidades sensibles conviene validar las salidas antes de actuar sobre ellas.
- Limitaciones de contexto e idioma: la longitud de contexto no se declara y los idiomas soportados no estan disponibles; los benchmarks solo cubren EN y ZH_CN.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-4B.
- Caveat de produccion: el rendimiento en tareas de redaccion parcial (REDACT-80, 53,16 % F1) es notablemente inferior al de otras tareas, por lo que no deberia usarse como unico mecanismo de anonimizacion en entornos regulados.
- El modelo se publica en un unico archivo de 10,35 GB en BFloat16 sin cuantizaciones oficiales, lo que condiciona el despliegue en hardware limitado.
- El numero de descargas es bajo (121) y no hay likes, lo que sugiere un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/reboorn/privacy
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
