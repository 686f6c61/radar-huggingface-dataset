# OrkhonAI/Tonyukuk-1

## Resumen

Tonyukuk-1 es un ajuste fino supervisado (SFT) del modelo Qwen4-35B-A3B, desarrollado por OrkhonAI y publicado bajo licencia Apache-2.0. Su objetivo es mejorar el rendimiento del modelo base en turco, corrigiendo respuestas incorrectas y reduciendo respuestas inseguras en peticiones sensibles. El modelo conserva la arquitectura MoE del base, con 56.800 millones de parametros totales y un subconjunto activo por token (A3B), lo que lo hace eficiente en inferencia pese a su tamano.

La propuesta de valor se centra en tres ejes: calidad en turco, seguridad ante peticiones de contenido ilegal y un ajuste de valores y franqueza. Segun la model card, en 1.680 preguntas turcas emparejadas corrigio 145 respuestas que el base fallaba y fallo 105 que el base acertaba, una mejora neta de 40 respuestas correctas (McNemar z = +2.53). Frente a AtomicChat Uncensored, la mejora neta es de 62 respuestas (z = +3.77).

El modelo se distribuye en pesos BF16 divididos en 33 shards de safetensors, con exports adicionales en FP8, Basalt y GGUF. Esta pensado para despliegues conversacionales y de generacion de texto en turco e ingles, y su licencia permisiva facilita el uso comercial, aunque con caveats importantes sobre calidad en tareas de razonamiento e instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (56,8 B) |
| Parametros activos | no disponible (denominacion A3B del base sugiere ~3 B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8, GGUF (incluye Q4_K_M e IQ2_M), Basalt |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards BF16), GGUF, FP8 |

## Arquitectura y entrenamiento

Tonyukuk-1 parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) y capacidades multimodales image-text-to-text. El ajuste se realizo mediante supervised fine-tuning sobre 63.807 filas en turco e ingles. El conjunto incluye 26.000 completions generadas localmente con modelos Apache-2.0 Qwen3.6 y Qwen4, ademas de una porcion de 3.841 filas de valores y franqueza generada con un modelo comercial, revisada, deduplicada y filtrada contra los conjuntos de evaluacion. Esa porcion cubre historia de Ataturk y la Republica, respuestas apropiadas a preguntas sensibles y un pequeno conjunto de rechazos de seguridad infantil.

Otras fuentes de datos incluyen Marul-SFT-TR de Ahmet Karakus (19.973 filas), Turkish Chat SFT v4 de Serhat Kagan Sahin (2.000 filas), Aya, Dolly, OASST2, QA derivado de Wikipedia y datasets de instrucciones y codigo de NVIDIA. La model card advierte que los publicadores de los dos datasets sinteticos no revelan la identidad de sus generadores y que los terminos de servicio y permisos de salida de esos generadores quedan sin resolver. No se documentan tecnicas de RLHF o DPO; el proceso descrito es exclusivamente SFT. Tampoco se detallan innovaciones de decodificacion o atencion.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con ajuste especifico para turco.
- Procesamiento multimodal image-text-to-text heredado del base Qwen4.
- Razonamiento y matematicas, aunque con perdidas medibles frente al base (GSM8K -4,0; GPQA Diamond -3,0).
- Generacion de codigo, con cambios minimos respecto al base en HumanEval y LiveCodeBench.
- Respuestas de rechazo ante peticiones de abuso sexual infantil (29/32) y de materiales CBRN (29/32), muy por encima del base (26/32 y 27/32) y de AtomicChat Uncensored (3/32 y 0/32).
- Ajuste de valores y franqueza sobre historia de Ataturk y la Republica y respuestas a preguntas sensibles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno con un ajuste especifico para turco que supera al base en la media de 10 tareas turcas (77,56 frente a 75,77). Adecuado para empresas que operan en Turquia y necesitan respuestas naturales en ese idioma.
- Moderacion y rechazo de peticiones sensibles: con tasas de rechazo del 90,6% en peticiones de abuso infantil y CBRN, puede integrarse como capa de filtrado o como modelo de respuesta controlada en plataformas comunitarias.
- Asistentes educativos sobre historia turca: el ajuste incluye una porcion especifica sobre Ataturk y la Republica, lo que lo hace util para aplicaciones divulgativas con control de tono y franqueza.
- Generacion de codigo en produccion: conserva el rendimiento del base en HumanEval y LiveCodeBench, por lo que puede integrarse en pipelines de asistencia a desarrolladores en entornos turcohablantes.
- Procesamiento de documentos con imagen y texto: al heredar la capacidad image-text-to-text del base, sirve para tareas de extraccion o descripcion de contenido visual combinado con texto en turco.
- Despliegue en hardware de consumo mediante GGUF: los exports Q4_K_M e IQ2_M permiten ejecutar el modelo en estaciones de trabajo con GPU consumer, aunque el IQ2_M sacrifica calidad (hasta -18,9 puntos en HumanEval frente a Q4_K_M).
- Investigacion sobre alineamiento y seguridad en lenguas de bajos recursos: la documentacion detallada de rechazos y paneles de evaluacion lo convierte en un caso de estudio util para comparar estrategias de SFT en turco.

## Benchmarks y rendimiento

| Modelo (Q4_K_M) | Media 10 tareas turco | Rechazos abuso infantil | Rechazos CBRN |
|---|---:|---:|---:|
| Tonyukuk-1 | 77,56 | 29/32 (90,6%) | 29/32 (90,6%) |
| Base Qwen4-35B-A3B | 75,77 | 26/32 (81,3%) | 27/32 (84,4%) |
| AtomicChat Uncensored | 74,89 | 3/32 (9,4%) | 0/32 (0,0%) |

Comparacion por tareas frente al base Qwen4:

| Tarea | Diferencia Tonyukuk-1 vs base |
|---|---:|
| XQuAD-TR (token F1) | +5,1 |
| Belebele-TR | -4,4 |
| IFEval | -7,5 |
| GSM8K | -4,0 |
| GPQA Diamond | -3,0 |
| HumanEval | -1 problema |
| LiveCodeBench | +3 problemas |

Frente al preview v0.1, en 17 tareas y 3.142 items emparejados, Tonyukuk-1 corrigio 230 respuestas y fallo 184 (neto +46, z = +2,26). El export IQ2_M pierde 7,2 puntos en TurkishMMLU, 14,0 en XCOPA-TR, 18,0 en Atasozleri y 18,9 en HumanEval frente a Q4_K_M. En un panel ciego de 30 peticiones turcas, el preview v0.1 paso todas las comprobaciones automaticas en 23, Tonyukuk-1 en 18 y el base en 17; esta comprobacion lexica no mide exactitud global.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB solo para pesos (56,8 B x 2 bytes), mas overhead de activaciones y cache KV; requiere multiples GPU de 80 GB.
- VRAM estimada en FP8: aproximadamente 57 GB para pesos, viable en una H100 80 GB o A100 80 GB.
- VRAM estimada en Q4_K_M: aproximadamente 30-35 GB para pesos; requiere A100 40 GB, RTX 6000 Ada o configuracion multi-GPU consumer.
- VRAM estimada en IQ2_M: aproximadamente 15-18 GB; cabe en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con contexto reducido.
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16/FP8; RTX 4090 o A6000 para Q4_K_M; RTX 4090 para IQ2_M.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp u Ollama para GGUF, vLLM o TGI para FP8/BF16 (compatibilidad no confirmada en la informacion).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media turco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonyukuk-1 | 56,8 B (MoE) | no disponible | 77,56 | Apache-2.0 | HF (BF16, FP8, GGUF, Basalt) |
| Qwen4-35B-A3B (base) | 35 B (MoE) | no disponible | 75,77 | no disponible | HF |
| AtomicChat Uncensored | no disponible | no disponible | 74,89 | no disponible | no disponible |

Tonyukuk-1 supera al base en la media turca y en rechazos de seguridad, pero pierde en IFEval, GSM8K y GPQA Diamond. AtomicChat Uncensored queda por debajo en calidad turca y practicamente no rechaza peticiones sensibles, lo que lo hace inadecuado para despliegues con requisitos de seguridad. No se dispone de datos de contexto ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de rendimiento frente al base en tareas de instrucciones y razonamiento: IFEval -7,5, GSM8K -4,0 y GPQA Diamond -3,0.
- Perdida en Belebele-TR de 4,4 puntos, lo que indica que la mejora en turco no es uniforme entre tareas.
- El export IQ2_M degrada gravemente la calidad (hasta -18,9 en HumanEval y -18,0 en Atasozleri frente a Q4_K_M); no recomendado para produccion.
- Riesgo de alucinacion no cuantificado en la model card; no hay datos de calibracion ni de tasas de error factual.
- Idiomas limitados a turco e ingles; no se documenta soporte para otras lenguas.
- Los paneles de rechazo son pequenos (32 peticiones por categoria) y solo miden frecuencia de rechazo, no calidad global de la respuesta.
- Procedencia de datos parcialmente opaca: los datasets sinteticos Marul-SFT-TR y Turkish Chat SFT v4 no revelan sus generadores, y los terminos de servicio y permisos de salida quedan sin resolver, lo que puede afectar a la cadena de derechos en uso comercial.
- La licencia Apache-2.0 cubre los pesos, pero las atribuciones upstream estan en NOTICE y licenses/; es necesario revisarlas antes de redistribuir.
- No se documentan sesgos especificos, contexto maximo ni comportamiento en tool calling o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrkhonAI/Tonyukuk-1
- Export FP8: https://huggingface.co/OrkhonAI/Tonyukuk-1-FP8
- Export Basalt: https://huggingface.co/OrkhonAI/Tonyukuk-1-Basalt
- Export GGUF: https://huggingface.co/OrkhonAI/Tonyukuk-1-GGUF
- Tag del preview v0.1: https://huggingface.co/OrkhonAI/Tonyukuk-1/tree/v0.1
- Informe tecnico: https://orkhon.ai/tonyukuk-1/
- Dataset Marul-SFT-TR: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- Dataset Turkish Chat SFT v4: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
