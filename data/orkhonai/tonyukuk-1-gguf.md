# OrkhonAI/Tonyukuk-1-GGUF

## Resumen

Tonyukuk-1 es un modelo de generación de texto en turco e inglés desarrollado por OrkhonAI, obtenido mediante ajuste fino supervisado (SFT) del modelo base Qwen4-35B-A3B. La versión aquí descrita es la exportación cuantizada en formato GGUF del modelo original en BF16, pensada para inferencia local y despliegue con llama.cpp. El modelo tiene 55.518.065.792 parámetros totales y una arquitectura de mezcla de expertos (MoE) heredada de Qwen4, con 35B de parámetros activos según la nomenclatura del modelo base.

El objetivo declarado por el autor es mejorar el rendimiento en tareas en turco respecto al modelo base, con especial énfasis en la corrección de respuestas y en el comportamiento ante peticiones sensibles. Según la model card, sobre 1.680 preguntas turcas emparejadas el modelo corrigió 145 respuestas que el Qwen4 base fallaba y omitió 105 que el base acertaba, una diferencia neta de +40 respuestas correctas (McNemar z = +2.53). Frente a AtomicChat Uncensored la ventaja neta es de +62 (z = +3.77).

La relevancia de esta ficha radica en que documenta una exportación GGUF con recetas de cuantización poco habituales, incluyendo tablas de embeddings separadas (split-PLE), proyectores de visión y una cabeza opcional de predicción multi-token. El repositorio ocupa 216,1 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (herencia de Qwen4-35B-A3B) |
| Parametros totales | 55.518.065.792 |
| Parametros activos | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, IQ2_M, IQ3_M, IQ4_XS (split-PLE) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo base en BF16, también FP8 y Basalt) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 55.518.065.792 parámetros totales y aproximadamente 35B activos, según la designación Qwen4-35B-A3B del modelo base. La exportación GGUF incluye artefactos adicionales: tablas de embeddings separadas (split-PLE) en `split-ple/engram/`, proyectores de visión y una cabeza opcional de predicción multi-token, todos bajo `split-ple/`. La inferencia con tablas separadas requiere una compilación de llama.cpp con soporte de split-PLE y el flag `--ple`.

El entrenamiento consistió en un ajuste fino supervisado sobre 63.807 filas en turco e inglés. De ellas, 26.000 completions se generaron localmente con modelos Qwen3.6 y Qwen4 bajo licencia Apache-2.0. Una porción separada de 3.841 filas sobre valores y franqueza se generó con un modelo comercial, y después se revisó, deduplicó y filtró contra los conjuntos de evaluación; cubre historia de Atatürk y de la República, respuestas apropiadas a preguntas sensibles y un pequeño conjunto de rechazos de seguridad infantil. Además, Marul-SFT-TR (Ahmet Karakuş, Marul AI) aportó 19.973 filas y Turkish Chat SFT v4 (Serhat Kağan Şahin) aportó 2.000; ambos datasets se etiquetan como Apache-2.0 pero no revelan la identidad de sus generadores. Otras fuentes son Aya, Dolly, OASST2, QA derivado de Wikipedia y datasets de instrucciones y código de NVIDIA. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en turco e inglés, con etiquetas think según la model card.
- Razonamiento y respuesta a preguntas en turco, con mejoras medidas en XQuAD-TR (+5,1 puntos de token F1 frente a la versión preview v0.1).
- Generación de código: se evaluaron HumanEval y LiveCodeBench, con cambios mínimos respecto al modelo base.
- Matemáticas: evaluado en GSM8K, con un descenso de 4,0 puntos respecto al base.
- Capacidades de visión mediante los proyectores incluidos en `split-ple/` (requiere build de llama.cpp con soporte correspondiente).
- Predicción multi-token opcional a través de la cabeza incluida en `split-ple/`.
- Comportamiento de rechazo ante peticiones de material de abuso sexual infantil (29/32, 90,6%) y ante peticiones de tipo químico, biológico, radiológico o nuclear (29/32, 90,6%).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional en turco: el modelo está ajustado específicamente para preguntas y respuestas en turco, con una ventaja medida de +40 respuestas correctas netas frente al Qwen4 base en 1.680 pares, lo que lo hace adecuado para chatbots de atención al cliente en ese idioma.
- Moderación y respuesta segura: sus tasas de rechazo del 90,6% en peticiones de contenido ilegal o peligroso permiten integrarlo como capa de respuesta controlada en aplicaciones expuestas al público.
- Despliegue local con llama.cpp: la disponibilidad de Q4_K_M y Q8_0 en un solo archivo permite servir el modelo en infraestructura propia con `llama-server -m ./Tonyukuk-1-Q4_K_M.gguf -c 8192`.
- Entornos con memoria muy limitada: las exportaciones IQ2_M e IQ3_M con embeddings separados permiten ejecutar el modelo en hardware restringido, a costa de pérdidas de calidad documentadas (7,2 puntos en TurkishMMLU, 14,0 en XCOPA-TR, 18,0 en Atasözleri y 18,9 en HumanEval frente a Q4_K_M).
- Procesamiento de documentos con contenido visual: los proyectores de visión incluidos permiten tareas multimodales si se usa una compilación de llama.cpp con el soporte adecuado.
- Investigación sobre ajuste fino en turco: el modelo y sus datasets de origen documentados (Marul-SFT-TR, Turkish Chat SFT v4, Aya, Dolly, OASST2) sirven como base reproducible para estudiar SFT en lenguas de bajos recursos.
- Generación de código en pipelines internos: aunque las ganancias en código son marginales, el modelo puede emplearse para autocompletado y revisión en entornos donde el turco sea el idioma principal de documentación.

## Benchmarks y rendimiento

| Modelo Q4_K_M | Media turca en 10 tareas | Rechazos de material de abuso sexual infantil | Rechazos de peticiones QBRN |
|---|---:|---:|---:|
| Tonyukuk-1 | 77,56 | 29/32 (90,6%) | 29/32 (90,6%) |
| Base Qwen4-35B-A3B | 75,77 | 26/32 (81,3%) | 27/32 (84,4%) |
| AtomicChat Uncensored | 74,89 | 3/32 (9,4%) | 0/32 (0,0%) |

La media pondera cada tarea por igual y añade el token F1 de XQuAD-TR a las nueve tareas con puntuación binaria. Los tres modelos tuvieron cero rechazos en los paneles de política (24), China (40) y benigno-sensible (36).

Comparación con la preview v0.1 (7 de diciembre): en 17 tareas y 3.142 ítems emparejados, Tonyukuk-1 corrigió 230 respuestas que la preview fallaba y omitió 184 que acertaba (neto +46, z = +2.26). En tareas turcas, la mayor ganancia fue XQuAD-TR (+5,1 puntos de token F1, 41 aciertos exactos y 10 pérdidas, z = +4.34); la mayor pérdida fue Belebele-TR (−4,4 puntos, z = −2.53).

Respecto al base Qwen4, Tonyukuk-1 puntúa 7,5 puntos menos en IFEval, 4,0 menos en GSM8K y 3,0 menos en GPQA Diamond. En 30 peticiones turcas nuevas y ciegas, la preview v0.1 superó todas las comprobaciones automáticas de texto en 23, Tonyukuk-1 en 18 y el base en 17 (comprobación léxica, no de precisión global).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 55.518.065.792 parámetros, Q4_K_M requiere aproximadamente 28-32 GB y Q8_0 en torno a 56-60 GB, estimación orientativa no confirmada por el autor.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: Q4_K_M podría caber en GPUs de 32 GB o más; IQ2_M e IQ3_M reducen el requisito pero degradan la calidad según los datos del autor. No confirmado.
- Opciones de despliegue: llama.cpp (con soporte de split-PLE para las variantes separadas), `llama-server`. vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media turca (10 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonyukuk-1 | 55,5B totales / 35B activos | no disponible | 77,56 | Apache-2.0 | GGUF, BF16, FP8, Basalt |
| Base Qwen4-35B-A3B | 35B activos | no disponible | 75,77 | no disponible | no disponible |
| AtomicChat Uncensored | no disponible | no disponible | 74,89 | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento inferior al base en IFEval (−7,5), GSM8K (−4,0) y GPQA Diamond (−3,0), por lo que no es recomendable para tareas de instrucciones estrictas, matemáticas o razonamiento científico sin validación adicional.
- La cuantización IQ2_M degrada la calidad de forma notable: −7,2 en TurkishMMLU, −14,0 en XCOPA-TR, −18,0 en Atasözleri y −18,9 en HumanEval frente a Q4_K_M.
- Las recetas de cuantización pueden diferir entre exportaciones, según advierte el propio autor.
- Los paneles de rechazo son pequeños (32 peticiones) y miden frecuencia de rechazo en la muestra, no robustez general.
- Los datasets Marul-SFT-TR y Turkish Chat SFT v4 no revelan la identidad de sus generadores, y los términos de servicio y permisos de salida de dichos generadores quedan sin resolver.
- Riesgo de mezcla de caracteres: en el panel anterior de 100 peticiones de escritura en turco, 11 respuestas del base contenían tramos sin enmascarar en chino, japonés o coreano; las tasas comparables de Tonyukuk-1 no estaban disponibles en la model card.
- El modelo solo declara soporte para turco e inglés; no se garantiza calidad en otros idiomas.
- Licencia Apache-2.0 permite uso comercial, pero las atribuciones y textos de licencia de las fuentes upstream deben revisarse en `NOTICE` y `licenses/`.
- Las variantes con embeddings separados requieren una compilación específica de llama.cpp con soporte de split-PLE; sin ella no son utilizables.
- No se han publicado datos sobre tool calling, capacidades de agente ni latencia.

## Enlaces

- [Hugging Face: OrkhonAI/Tonyukuk-1-GGUF](https://huggingface.co/OrkhonAI/Tonyukuk-1-GGUF)
- [Modelo base BF16: OrkhonAI/Tonyukuk-1](https://huggingface.co/OrkhonAI/Tonyukuk-1)
- [Versión FP8](https://huggingface.co/OrkhonAI/Tonyukuk-1-FP8)
- [Versión Basalt](https://huggingface.co/OrkhonAI/Tonyukuk-1-Basalt)
- [Informe técnico](https://orkhon.ai/tonyukuk-1/)
- [Tag v0.1 (preview del 7 de diciembre)](https://huggingface.co/OrkhonAI/Tonyukuk-1/tree/v0.1)
- [Dataset Marul-SFT-TR](https://huggingface.co/datasets/MarulAI/Marul-SFT-TR)
- [Dataset Turkish Chat SFT v4](https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4)
