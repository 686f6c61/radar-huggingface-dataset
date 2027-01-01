# pepebe/KraftsCoder-26B-A4B-v0.3-oQ4e-mtp

## Resumen

KraftsCoder-26B-A4B-v0.3-oQ4e-mtp es un modelo derivado de google/gemma-4-26B-A4B-it, ajustado para tareas de programacion y ejecucion agentica y cuantizado a 4 bits (oQ4e) para Apple Silicon mediante la libreria mlx-vlm y el runtime oMLX. Lo publica el usuario pepebe en Hugging Face dentro de su linea KraftsCoder v0.3, concretamente como ganador de la variante v0.3.6-soup de un barrido sistematico de 10 builds.

El modelo parte de una arquitectura MoE de Gemma 4 con 26B parametros en el identificador y 4B activos (A4B), y anade un cabezal MTP (multi-token prediction) de Jundot para decodificacion especulativa. Segun la model card, este cabezal alcanza tasas de aceptacion del 84,7-86,8%, muy por encima del 40,2-48,3% de una alternativa DFlash2 evaluada por el autor.

Su relevancia practica radica en que, segun las mediciones locales del autor sobre Apple Silicon con oMLX, el modelo completo con MTP reduce el tiempo de pared del benchmark agentico AE-01..05 de 403,0 s (base) a 131,1 s (3,07x de aceleracion), con una tasa de exito de 5/5 frente a 4/5 del modelo base, manteniendo el rendimiento en la suite determinista alemana DT-32 (25/32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma4ForConditionalGeneration) con cabezal MTP para decodificacion especulativa |
| Parametros totales | 26B (segun identificador; recuento no verificado por el autor) |
| Parametros activos | 4B (segun identificador; recuento no verificado) |
| Longitud de contexto | no disponible (la model card menciona pruebas con 32k y prompts de 64.842 tokens, sin declarar max context) |
| Tipos de cuantizacion | oQ4e: 4-bit affine con group_size=64 y caps sensibles a 5-8 bits |
| Idiomas soportados | Ingles y aleman (tags de la model card: en, de; campo "Idiomas" de HF: no disponibles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria mlx-vlm; cabezal MTP en model-mtp.safetensors, 801 MiB / 839,4 MB, 48 tensores) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de google/gemma-4-26B-A4B-it en version BF16 y la ajusta en dos ramas que despues se fusionan mediante model soup en FP32: una rama con LoRA denso (r=32, escala efectiva 0,35) entrenada con SFT sobre 1.762 ejemplos y ORPO sobre 581 pares de preferencia usando las etiquetas nativas de pensamiento de Gemma 4 (formato de canal thought de chat_template.jinja, distinto de las etiquetas think habituales); y una rama Expert-LoRA con 361,6M parametros entrenables (r=8 sobre 90 modulos LoRASwitchLinear de expertos MoE y r=32 en atencion/MLP densos). La mezcla final pondera 0,65 de la primera rama y 0,35 de la segunda.

La cuantizacion se realiza con oMLX a oQ4e (4-bit affine, group_size=64, preservando embeddings y capas sensibles a 5-8 bits). Se incluye un cabezal MTP de Jundot para decodificacion especulativa que, segun el autor, supera claramente a un drafter DFlash2 propio; por eso la release activa MTP y desactiva DFlash2. Un detalle practico documentado es el uso de una cota de pensamiento (thinking_budget_tokens=4096), que el autor cifra en una reduccion aproximada del 54% del tiempo de ejecucion en DT-32 sin perdida de tasa de exito.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo pensamiento (etiquetas think nativas de Gemma 4 y presupuesto configurable).
- Generacion y edicion de codigo: los benchmarks muestran tareas de refactorizacion, JSON-Schema y escapado, formato SEARCH/REPLACE y parseo de logs con deteccion de ReDoS.
- Ejecucion agentica de varios pasos: la suite AE-01..05 mide tareas de extremo a extremo con 5/5 de exito en v0.3.6-soup.
- Decodificacion especulativa mediante cabezal MTP integrado (aceptacion declarada del 84,7-86,8%).
- Multilingue limitado: ingles y aleman, con una suite determinista especifica en aleman (DT-32).
- Soporte de estructura de pensamiento controlada con thinking_budget_enabled para evitar bucles de pensamiento.
- Soporte de tool calling / function calling: no disponible explicitamente en la documentacion, aunque las tareas agenticas sugieren uso de herramientas.
- Capacidades de vision: el uso de mlx-vlm y la arquitectura Gemma4ForConditionalGeneration apuntan a soporte multimodal, pero la model card no lo documenta; considerese no disponible.

## Casos de uso

- Asistente de refactorizacion sobre repositorios: el modelo ha superado tareas de refactorizacion en DT-02 (2/3 a 3/3) y maneja SEARCH/REPLACE en 29,7 s frente a 59,7 s del base, lo que lo hace util en bucles de edicion de codigo con formato estructurado.
- Generacion y validacion de JSON estricto: DT-10 paso de fallo (0/1) a exito (1/1) en 26,2 s, adecuado para extraccion de datos y respuestas estructuradas.
- Agentes autonomos locales en Mac: con el cabezal MTP y oMLX en Apple Silicon, la suite AE-01..05 se completa en 131,1 s (3,07x sobre el base), lo que permite ejecutar agentes de codificacion sin GPU externa.
- Revision de logs y seguridad basica: DT-07 (parser de logs y ReDoS) pasa en 41,1 s frente a 88,7 s del base, util para analisis de registros en pipelines de CI.
- Atencion al cliente o soporte tecnico en ingles y aleman: con contexto de hasta decenas de miles de tokens (prueba con prompt de 64.842 tokens a 69,1 tok/s), puede mantener conversaciones multi-turno con documentos largos.
- Despliegue en estaciones de trabajo con Series M: la cuantizacion oQ4e y el runtime oMLX permiten inferencia local con TTFT entre 110,9 ms y 260,0 ms en prompts de 1.481 a 34.602 tokens.
- Procesamiento de documentacion tecnica en aleman: la suite DT-32 (25/32) muestra un dominio razonable de tareas deterministicas en ese idioma.

## Benchmarks y rendimiento

| Benchmark | Modelo | Modo | Resultado | Tiempo |
|---|---|---|---|---|
| AE-01..05 (agentico) | google/gemma-4-26B-A4B-it (oQ4e+MTP) | thinking | 4/5 | 403,0 s |
| AE-01..05 (agentico) | KraftsCoder v0.3.2-s0175-oQ4e | thinking | 5/5 | 172,9 s |
| AE-01..05 (agentico) | KraftsCoder v0.3-oQ4e-mtp (v0.3.6-soup) | thinking | 5/5 | 131,1 s |
| DT-32 (determinista, aleman) | Gemma 4 base (oQ4e+MTP) | thinking sin cota | 25/32 | 13m43s |
| DT-32 | KraftsCoder v0.3.2-s0175 | thinking (tb=4096) | 25/32 | 10m29s |
| DT-32 | KraftsCoder v0.3-oQ4e-mtp | thinking (tb=4096) | 25/32 | 10m13s |
| DT-32 | KraftsCoder v0.3-oQ4e-mtp | sin thinking | 25/32 | 3m39s |

Desglose temporal de AE por tarea en v0.3.6-soup: AE-01 22,1 s, AE-02 22,9 s, AE-03 31,8 s, AE-04 12,5 s, AE-05 41,8 s (todas PASS). Fallos restantes en DT-32 con thinking (tb=4096): DT-01 (2/3), DT-03 (0/1), DT-14 (2/5), DT-17 (0/1), DT-23 (3/4), DT-25 (4/5), DT-29 (2/3).

Rendimiento de decodificacion con MTP (medido sobre v0.3.2 con el mismo cabezal Jundot):

| Tokens de prompt | TTFT | Velocidad de generacion | E2E |
|---:|---:|---:|---:|
| 1.481 | 110,9 ms | 125,9 tok/s | 4,18 s |
| 8.682 | 133,1 ms | 111,1 tok/s | 4,74 s |
| 34.602 | 260,0 ms | 92,3 tok/s | 5,81 s |
| 64.842 | 22.583,9 ms | 69,1 tok/s | 30,00 s |

Tasa de aceptacion MTP: 84,7-86,8%; DFlash2 en estudio separado: 40,2-48,3% (95,7 / 88,1 / 59,4 / 51,3 tok/s). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Disenado para Apple Silicon con el runtime oMLX y la libreria mlx-vlm; no se documenta soporte para GPUs NVIDIA ni CUDA.
- Tamano del repositorio: 17,1 GB (pesos safetensors oQ4e mas cabezal MTP de 801 MiB). El requisito exacto de memoria unificada no esta declarado; el autor no verifica el recuento de parametros y advierte de no inferir VRAM de el.
- GPU recomendadas: no disponible; el ecosistema objetivo son chips Apple Silicon con memoria unificada, aunque no se especifican modelos concretos (M1/M2/M3/M4).
- Cabe en GPU de consumo: no disponible en cuanto a NVIDIA; para Apple Silicon si cabe en equipos con suficiente memoria unificada, pero el umbral concreto no se publica.
- Opciones de despliegue: oMLX como runtime principal, con mlx-vlm como libreria. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la cuantizacion oQ4e es propietaria de oMLX y no es un formato GGUF estandar.
- Ajustes recomendados en oMLX: mtp_enabled=true, dflash_enabled=false, thinking_budget_enabled=true, thinking_budget_tokens=4096, temperatura 1.0, top_p 0.95, top_k 64.
- Latencia y throughput: TTFT de 110,9 a 260,0 ms en prompts de hasta 34.602 tokens, y de 22,6 s a 64.842 tokens; generacion de 69,1 a 125,9 tok/s en un solo flujo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agentico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KraftsCoder-26B-A4B-v0.3-oQ4e-mtp | 26B MoE (4B activos) | no disponible | 5/5 AE, 131,1 s; 25/32 DT-32 | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de redactar) |
| google/gemma-4-26B-A4B-it (oQ4e+MTP) | 26B MoE (4B activos) | no disponible | 4/5 AE, 403,0 s; 25/32 DT-32 | Apache-2.0 | Peso base oficial |
| KraftsCoder v0.3.2-s0175-oQ4e | 26B MoE (4B activos) | no disponible | 5/5 AE, 172,9 s; 25/32 DT-32 | Apache-2.0 | Hugging Face |
| DFlash2 drafter (estudio del autor) | no disponible | no disponible | aceptacion 40,2-48,3% | no disponible | no disponible |

La comparativa se limita al ecosistema del mismo autor y al modelo base; no se dispone de datos frente a otros modelos de codigo de tamano equivalente.

## Limitaciones y advertencias

- Solo soporta Apple Silicon via mlx-vlm y oMLX; no apto para despliegues estandar en NVIDIA sin reintentar la conversion.
- Idiomas limitados a ingles y aleman; no se garantiza calidad en castellano ni en otros idiomas.
- El recuento de parametros (26B/4B) procede del nombre y no ha sido verificado por el autor; no deben hacerse estimaciones de VRAM a partir de el.
- La cuantizacion 4-bit oQ4e introduce perdida de precision respecto a BF16, mitigada solo en capas sensibles.
- Existe riesgo de alucinacion propio de un modelo de uso general; la model card recomienda activar la cota de pensamiento (thinking_budget_tokens=4096) para evitar bucles de razonamiento, lo que indica problemas observados de pensamiento desbocado si no se acota.
- Fallos documentados en DT-32: DT-01, DT-03, DT-14, DT-17, DT-23, DT-25 y DT-29 no se completan en modo thinking (tb=4096).
- La suite de precision completa oMLX 8/8 con contexto de 32k no estaba completada para v0.3 y no se reporta.
- No se documenta formalmente soporte de tool calling ni de capacidades multimodales, pese a la arquitectura condicional de generacion.
- Licencia Apache-2.0 heredada; comprobar los terminos del modelo base google/gemma-4-26B-A4B-it por si hubiera condiciones adicionales.
- El modelo se publico el 31 de diciembre de 2026 y no tenia descargas ni likes registrados; no hay evidencia externa de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pepebe/KraftsCoder-26B-A4B-v0.3-oQ4e-mtp
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Model card completa en el repositorio (secciones de composicion, benchmarks, ajustes de oMLX y creditos).
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
