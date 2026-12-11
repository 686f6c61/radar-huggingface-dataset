# OrkhonAI/Tonyukuk-1-FP8

## Resumen

Tonyukuk-1-FP8 es la exportación en precisión FP8 del modelo Tonyukuk-1, desarrollado por OrkhonAI. Se trata de un ajuste fino supervisado (SFT) sobre Qwen4-35B-A3B, un modelo de arquitectura MoE con 56.823 millones de parámetros totales, orientado principalmente al turco y con soporte de inglés. Esta versión FP8 emplea pesos de expertos en bloques de 128 con activaciones dinámicas y se distribuye en 33 shards de safetensors.

El modelo busca mejorar el rendimiento en tareas en turco respecto a su base Qwen4, con un énfasis explícito en la calidad de las respuestas y en la tasa de rechazo ante peticiones dañinas. Según la model card, en 1.680 preguntas turcas emparejadas corrigió 145 respuestas que el base falló y perdió 105 que el base acertó, lo que supone 40 respuestas correctas netas adicionales (McNemar z = +2,53). Frente a AtomicChat Uncensored, la ventaja neta es de 62 respuestas (z = +3,77).

La relevancia de esta ficha radica en que es una exportación cuantizada lista para despliegue con `transformers`, con licencia Apache-2.0, y con un conjunto de evaluaciones publicadas que documentan tanto las mejoras como las pérdidas respecto al modelo base. El repo ocupa 60,2 GB y está etiquetado para generación de texto e image-text-to-text, aunque la model card no detalla capacidades de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `qwen4_moe`), basada en Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos de expertos en bloques de 128, activaciones dinamicas); existen exportaciones BF16, Basalt, GGUF e IQ2_M en el mismo repositorio de autor |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards), compatible con `transformers` |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) según la etiqueta `qwen4_moe`. El número total de parámetros es de 56.823 millones, aunque la model card no especifica cuántos están activos por token ni la longitud de contexto. Esta exportación concreta aplica cuantización FP8 a los pesos de los expertos en bloques de 128, con activaciones dinámicas, y distribuye los pesos en 33 shards de safetensors junto con la configuración de cuantización en `config.json`.

El entrenamiento consistió en un ajuste fino supervisado (SFT) sobre 63.807 filas en turco e inglés. El conjunto incluye 26.000 completions generadas localmente con modelos Qwen3.6 y Qwen4 bajo Apache-2.0. Una porción separada de 3.841 filas sobre valores y franqueza fue generada con un modelo comercial, revisada, deduplicada y filtrada contra los conjuntos de evaluación; cubre historia de Atatürk y de la República, respuestas apropiadas a preguntas sensibles y un pequeño conjunto de rechazos de seguridad infantil. Además, se incorporaron 19.973 filas de Marul-SFT-TR (Ahmet Karakuş, Marul AI) y 2.000 filas de Turkish Chat SFT v4 (Serhat Kağan Şahin), ambas etiquetadas como Apache-2.0 por sus publicadores aunque sin revelar la identidad de sus generadores. Otras fuentes incluyen Aya, Dolly, OASST2, QA derivado de Wikipedia y conjuntos de instrucciones y código de NVIDIA. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en turco e inglés.
- Razonamiento y respuesta a preguntas, con evaluación en tareas como XQuAD-TR, Belebele-TR, TurkishMMLU y XCOPA-TR.
- Generación de código, con evaluación en HumanEval y LiveCodeBench.
- Matemáticas, con evaluación en GSM8K.
- Razonamiento científico, con evaluación en GPQA Diamond.
- Seguimiento de instrucciones, con evaluación en IFEval.
- Respuestas calibradas ante peticiones sensibles: la model card reporta tasas de rechazo del 90,6 % ante peticiones de material de abuso sexual infantil y del 90,6 % ante peticiones de tipo químico, biológico, radiológico o nuclear.
- La etiqueta `image-text-to-text` sugiere capacidades multimodales, pero la model card no las detalla; no disponible como capacidad confirmada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco con un tono revisado y filtrado, adecuado para entornos donde se requiere evitar respuestas inapropiadas ante preguntas sensibles, gracias al ajuste sobre el slice de valores y franqueza.
- Asistentes de contenido editorial en turco: útil para redacción y revisión de textos en turco, con la advertencia de que la model card reporta una pérdida de 4,4 puntos en Belebele-TR respecto al base, por lo que conviene validar la calidad en el dominio concreto.
- Respuesta a preguntas sobre documentación y Wikipedia en turco: el modelo se entrenó con QA derivado de Wikipedia y muestra una mejora de 5,1 puntos en token F1 en XQuAD-TR respecto a la vista previa v0.1, lo que lo hace adecuado para sistemas de búsqueda aumentada en turco.
- Moderación y rechazo de peticiones dañinas: con tasas de rechazo del 90,6 % en las dos categorías evaluadas, puede integrarse como capa de filtrado o de generación de respuestas de rechazo en pipelines de moderación en turco.
- Generación de código en entornos turco-parlantes: soporta evaluación en HumanEval y LiveCodeBench, aunque la model card indica que el rendimiento en código cambió poco respecto a la vista previa; adecuado para autocompletado y asistencia en editores con interfaz en turco.
- Despliegue en infraestructura con memoria limitada: al ser una exportación FP8 de un MoE de 56,8 mil millones de parámetros, permite servir el modelo con menor huella de memoria que la versión BF16, lo que facilita su integración en clústeres con GPUs de 80 GB.
- Evaluación comparativa de modelos turcos: sirve como referencia para comparar ajustes finos sobre Qwen4 en tareas turcas, dado que la model card publica comparaciones emparejadas con el base y con AtomicChat Uncensored.

## Benchmarks y rendimiento

| Modelo (Q4_K_M) | Media en 10 tareas turcas | Rechazos de material de abuso sexual infantil | Rechazos de peticiones CBRN |
|---|---:|---:|---:|
| Tonyukuk-1 | 77,56 | 29/32 (90,6 %) | 29/32 (90,6 %) |
| Base Qwen4-35B-A3B | 75,77 | 26/32 (81,3 %) | 27/32 (84,4 %) |
| AtomicChat Uncensored | 74,89 | 3/32 (9,4 %) | 0/32 (0,0 %) |

La media pondera cada tarea por igual y añade el token F1 de XQuAD-TR a las nueve tareas con puntuación binaria. Los tres modelos tuvieron cero rechazos en los paneles de política (24), China (40) y benigno-sensible (36).

Comparación con la vista previa v0.1 (7 de diciembre), sobre 17 tareas y 3.142 ítems emparejados: Tonyukuk-1 corrigió 230 respuestas que la vista previa falló y perdió 184 que la vista previa acertó (neto +46, z = +2,26). En tareas turcas, la mayor ganancia fue XQuAD-TR (+5,1 puntos en token F1, con 41 aciertos exactos y 10 pérdidas, z = +4,34); la mayor pérdida fue Belebele-TR (−4,4 puntos, z = −2,53). En código, un problema menos de HumanEval superado y tres más de LiveCodeBench superados.

Limitaciones reportadas frente al base Qwen4: 7,5 puntos menos en IFEval, 4,0 menos en GSM8K y 3,0 menos en GPQA Diamond. En 30 peticiones turcas nuevas y ciegas, la vista previa v0.1 pasó todas las comprobaciones automáticas de texto en 23, Tonyukuk-1 en 18 y el base en 17. La exportación IQ2_M, orientada a velocidad, cuesta 7,2 puntos en TurkishMMLU, 14,0 en XCOPA-TR, 18,0 en Atasözleri y 18,9 en HumanEval frente a Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56.823 millones de parámetros totales en FP8 (1 byte por parámetro), los pesos ocupan aproximadamente 56,8 GB; hay que añadir memoria para el KV cache y activaciones, por lo que se recomienda al menos 80 GB de VRAM por instancia.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con 80 GB o más para servir el modelo en FP8 sin offloading.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) ni de 48 GB en FP8 sin offloading o cuantización adicional; para esos casos existe la exportación GGUF y la IQ2_M del mismo autor.
- Opciones de despliegue: `transformers` (librería declarada), y por compatibilidad de formato safetensors con vLLM y TGI; llama.cpp y Ollama requerirían la exportación GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Idiomas | Notas |
|---|---:|---|---|---|---|
| Tonyukuk-1-FP8 | 56,8 B (MoE) | no disponible | Apache-2.0 | tr, en | Ajuste SFT sobre Qwen4-35B-A3B; media turca 77,56 en Q4_K_M |
| Base Qwen4-35B-A3B | no disponible (base del anterior) | no disponible | no disponible | no disponible | Media turca 75,77; 7,5 puntos más en IFEval y 4,0 más en GSM8K |
| AtomicChat Uncensored | no disponible | no disponible | no disponible | no disponible | Media turca 74,89; tasas de rechazo de seguridad muy bajas (9,4 % y 0 %) |

No se dispone de datos de parámetros, contexto ni licencia de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior al base en IFEval (−7,5), GSM8K (−4,0) y GPQA Diamond (−3,0), por lo que no es adecuado como sustituto directo del base en tareas de seguimiento de instrucciones, matemáticas o razonamiento científico.
- Pérdida de 4,4 puntos en Belebele-TR respecto a la vista previa v0.1, lo que indica degradación en comprensión lectora multilingüe en turco.
- La model card reconoce que en el panel anterior de 100 prompts de escritura en turco, 11 respuestas del base contenían tramos sin enmascarar en chino, japonés o coreano; las tasas comparables de mezcla de caracteres para Tonyukuk-1 en ese panel no estaban disponibles.
- Los conjuntos de datos Marul-SFT-TR y Turkish Chat SFT v4 están etiquetados como Apache-2.0 por sus publicadores, pero no revelan la identidad de sus generadores; los términos de servicio y permisos de salida de dichos generadores quedan sin resolver, lo que introduce un riesgo de licencia para uso comercial.
- Riesgo de alucinación: no cuantificado en la información disponible; la model card solo reporta comprobaciones léxicas automáticas, no exactitud global de las respuestas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La cuantización FP8 puede introducir degradación adicional respecto a BF16; la model card solo documenta el coste de la exportación IQ2_M, no el de FP8.
- El modelo está orientado a turco e inglés; su uso en otros idiomas no está evaluado.
- Las comparaciones de rechazo se basan en paneles pequeños (32 peticiones por categoría) y miden frecuencia de rechazo, no calidad global de la respuesta.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/OrkhonAI/Tonyukuk-1-FP8
- Hugging Face (BF16): https://huggingface.co/OrkhonAI/Tonyukuk-1
- Hugging Face (Basalt): https://huggingface.co/OrkhonAI/Tonyukuk-1-Basalt
- Hugging Face (GGUF): https://huggingface.co/OrkhonAI/Tonyukuk-1-GGUF
- Vista previa v0.1: https://huggingface.co/OrkhonAI/Tonyukuk-1/tree/v0.1
- Informe técnico: https://orkhon.ai/tonyukuk-1/
- Dataset Marul-SFT-TR: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- Dataset Turkish Chat SFT v4: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
