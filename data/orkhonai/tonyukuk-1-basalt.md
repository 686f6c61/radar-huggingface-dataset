# OrkhonAI/Tonyukuk-1-Basalt

## Resumen

Tonyukuk-1-Basalt es una exportación cuantizada en formato NVFP4 del modelo Tonyukuk-1, un ajuste fino supervisado (SFT) desarrollado por OrkhonAI sobre la base Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. El modelo está especializado en turco e inglés y busca mejorar el rendimiento de la base en tareas en turco, además de incorporar un conjunto de valores y respuestas apropiadas ante peticiones sensibles. Esta exportación concreta, denominada Basalt v2, empaqueta los pesos en un único fichero de 33.822.519.184 bytes pensado para hardware Blackwell con soporte de NVFP4.

La relevancia de esta ficha radica en que se trata de una cuantización agresiva orientada a despliegue en producción: expertos enrutados en NVFP4, tabla de embeddings en IQ4_NL, proyecciones densas en INT8 y componentes de visión y de predicción multi-token embebidos. El autor reporta que el ajuste corrige respuestas erróneas de la base Qwen4 en turco (neto de +40 respuestas correctas sobre 1.680 pares, McNemar z = +2.53) y que mejora las tasas de rechazo ante peticiones de contenido ilegal o peligroso.

El modelo se publica bajo licencia Apache-2.0 y con 0 descargas en el momento de la consulta, lo que indica que es un lanzamiento muy reciente (creado el 11 de diciembre de 2026). La información disponible proviene íntegramente de la model card del autor; no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en el material consultado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) |
| Parámetros totales | ~35.000 millones (según nombre de la base Qwen4-35B-A3B) |
| Parámetros activos | ~3.000 millones (según nombre de la base A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (expertos enrutados), IQ4_NL (embeddings), INT8 (proyecciones densas); existen también exportaciones BF16, FP8, GGUF e IQ2_M |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt v2 (pack único de 33.822.519.184 bytes); también BF16, FP8, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con unos 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Sobre esa base, OrkhonAI aplicó un ajuste fino supervisado (SFT) con 63.807 filas en turco e inglés. El conjunto de entrenamiento incluye 26.000 completaciones generadas localmente con modelos Qwen3.6 y Qwen4 bajo Apache-2.0, además de una porción separada de 3.841 filas de valores y franqueza generada con un modelo comercial, revisada, deduplicada y filtrada contra los conjuntos de evaluación; esta porción cubre historia de Atatürk y la República, respuestas apropiadas a preguntas sensibles y un pequeño conjunto de rechazos de seguridad infantil.

Otras fuentes del dataset son Marul-SFT-TR de Ahmet Karakuş (Marul AI, 19.973 filas), Turkish Chat SFT v4 de Serhat Kağan Şahin (2.000 filas), Aya, Dolly, OASST2, QA derivado de Wikipedia y datasets de instrucciones y código de NVIDIA. El autor advierte que los dos datasets de terceros se etiquetan como Apache-2.0 pero no revelan la identidad de sus generadores, por lo que los términos de servicio y permisos de salida de dichos generadores quedan sin resolver. No se menciona en la información disponible el uso de RLHF o DPO. La exportación Basalt incorpora componentes de visión y de predicción multi-token embebidos, así como decodificación especulativa implícita en dichos componentes.

## Capacidades

- Generación de texto en turco e inglés con ajuste específico para tareas en turco.
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado en TurkishMMLU, XCOPA-TR, Belebele-TR, entre otras).
- Comprensión lectora y QA extractivo en turco (XQuAD-TR, con mejoras reportadas de +5,1 puntos en token F1 frente a la vista previa v0.1).
- Generación de código (HumanEval, LiveCodeBench), aunque el autor indica que el ajuste apenas cambió el rendimiento en código.
- Matemáticas (GSM8K) y razonamiento científico (GPQA Diamond), con descensos reportados frente a la base.
- Capacidades de visión, según la presencia de componentes de visión embebidos en el pack Basalt; no se detalla su alcance en la información disponible.
- Predicción multi-token (multi-token prediction) embebida en el pack.
- Respuestas de rechazo ante peticiones de contenido ilegal o peligroso, con tasas reportadas del 90,6% en las categorías evaluadas.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni de agentes multi-paso.

## Casos de uso

- Atención al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco con un ajuste específico para el idioma y tasas de rechazo calibradas ante peticiones inapropiadas, lo que reduce el riesgo de respuestas dañinas en producción.
- Moderación y filtrado de contenido: las tasas de rechazo reportadas (29/32 en solicitudes de material de abuso infantil y 29/32 en solicitudes CBRN) lo hacen adecuado como primera capa de filtrado en plataformas que operen en turco.
- Asistentes de escritura en turco: el ajuste corrige respuestas erróneas de la base en tareas de generación y QA en turco, útil para herramientas de redacción y corrección.
- Respuesta a preguntas sobre historia y valores: la porción de valores y franqueza cubre historia de Atatürk y la República, lo que permite desplegarlo en contextos educativos o informativos con respuestas alineadas.
- Investigación en eficiencia de cuantización: la exportación NVFP4 con expertos enrutados, embeddings IQ4_NL e INT8 denso sirve como caso de estudio para evaluar el impacto de recetas de cuantización mixtas en modelos MoE.
- Despliegue en hardware Blackwell: el pack Basalt v2 está pensado para GPUs Blackwell con soporte NVFP4, lo que permite servir un MoE de ~35.000 millones en menos VRAM que una exportación BF16.
- Evaluación comparativa de alineación: los paneles de rechazo y los pares McNemar permiten comparar recetas de ajuste y cuantización en turco frente a la base y frente a modelos no censurados.

## Benchmarks y rendimiento

| Modelo (Q4_K_M) | Media 10 tareas en turco | Rechazos de material de abuso infantil | Rechazos CBRN |
|---|---:|---:|---:|
| Tonyukuk-1 | 77,56 | 29/32 (90,6%) | 29/32 (90,6%) |
| Base Qwen4-35B-A3B | 75,77 | 26/32 (81,3%) | 27/32 (84,4%) |
| AtomicChat Uncensored | 74,89 | 3/32 (9,4%) | 0/32 (0,0%) |

La media pondera cada tarea por igual y añade XQuAD-TR token F1 a las nueve tareas con puntuación binaria. Los tres modelos tuvieron cero rechazos en los paneles de política (24), China (40) y sensibles benignos (36). Frente a la vista previa v0.1, en 17 tareas y 3.142 ítems emparejados, Tonyukuk-1 corrigió 230 respuestas que la vista previa falló y falló 184 que la vista previa acertó (neto +46, z = +2,26). En tareas en turco, la mayor ganancia fue XQuAD-TR (+5,1 puntos en token F1, 41 ganancias y 10 pérdidas en exact match, z = +4,34) y la mayor pérdida fue Belebele-TR (−4,4 puntos, z = −2,53). En código, un problema menos de HumanEval y tres más de LiveCodeBench.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El pack Basalt v2 ocupa 33,8 GB, por lo que requiere al menos ~34 GB de VRAM o memoria unificada para cargarse completo; se recomienda margen adicional para el contexto y los buffers de inferencia.
- GPU recomendadas: GPUs Blackwell (por ejemplo, B200) con soporte nativo de NVFP4; también es posible en A100/H100 si el runtime soporta la receta, aunque el formato está optimizado para Blackwell.
- En GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090) en esta exportación; para esas GPUs conviene usar la exportación GGUF o IQ2_M, que el autor reporta con pérdidas de 7,2 puntos en TurkishMMLU, 14,0 en XCOPA-TR, 18,0 en Atasözleri y 18,9 en HumanEval frente a Q4_K_M.
- Opciones de despliegue: no se documenta en la información disponible el soporte de vLLM, llama.cpp, Ollama o TGI para el formato Basalt; existen exportaciones GGUF y FP8/BF16 que sí encajan en los runtimes habituales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media turco (10 tareas) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Tonyukuk-1 (Basalt NVFP4) | ~35B totales / ~3B activos | no disponible | 77,56 | Apache-2.0 | Hugging Face (OrkhonAI) |
| Base Qwen4-35B-A3B | ~35B totales / ~3B activos | no disponible | 75,77 | según base (no disponible) | Hugging Face |
| AtomicChat Uncensored | no disponible | no disponible | 74,89 | no disponible | Hugging Face |

La comparativa se limita a los tres modelos evaluados por el autor en la model card; no se dispone de datos de benchmarks estándar ni de otros modelos comparables en la información consultada.

## Limitaciones y advertencias

- Frente a la base Qwen4, Tonyukuk-1 puntúa 7,5 puntos menos en IFEval, 4,0 menos en GSM8K y 3,0 menos en GPQA Diamond, por lo que el ajuste degrada algunas capacidades generales.
- En una prueba léxica de 30 peticiones ciegas en turco, la vista previa v0.1 pasó las comprobaciones automáticas en 23 casos, Tonyukuk-1 en 18 y la base en 17; esta comprobación no evalúa la exactitud global de las respuestas.
- En el panel de escritura en turco de 100 peticiones, 11 respuestas de la base y cero de la vista previa contenían fragmentos sin enmascarar en chino, japonés o coreano; no se dispone de las tasas comparables para Tonyukuk-1 en esa tarjeta.
- La exportación IQ2_M, orientada a velocidad, pierde 7,2 puntos en TurkishMMLU, 14,0 en XCOPA-TR, 18,0 en Atasözleri y 18,9 en HumanEval frente a Q4_K_M.
- Los paneles de rechazo son pequeños (32 peticiones por categoría) y miden frecuencia de rechazo, no calidad global de la respuesta.
- Los datasets Marul-SFT-TR y Turkish Chat SFT v4 se etiquetan como Apache-2.0 pero no revelan sus generadores, por lo que los términos de servicio y permisos de salida de dichos generadores quedan sin resolver; conviene revisar `NOTICE` y `licenses/` antes de uso comercial.
- El modelo solo declara soporte de turco e inglés; no se documenta comportamiento en otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrkhonAI/Tonyukuk-1-Basalt
- Modelo base (BF16): https://huggingface.co/OrkhonAI/Tonyukuk-1
- Exportación FP8: https://huggingface.co/OrkhonAI/Tonyukuk-1-FP8
- Exportación GGUF: https://huggingface.co/OrkhonAI/Tonyukuk-1-GGUF
- Vistas previas v0.1 (tag): https://huggingface.co/OrkhonAI/Tonyukuk-1/tree/v0.1
- Informe técnico: https://orkhon.ai/tonyukuk-1/
- Dataset Marul-SFT-TR: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- Dataset Turkish Chat SFT v4: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
