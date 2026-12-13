# noMushroom/samrpo-table6_adaptive-samrpo_g0.5_s45

## Resumen

samrpo-table6_adaptive-samrpo_g0.5_s45 es un checkpoint de investigación publicado por el usuario noMushroom en Hugging Face, resultado de un experimento de aprendizaje por refuerzo sobre el modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. No se trata de un modelo de nueva creación, sino de un ajuste fino con RL (SA-MRPO, una variante de optimización de política con múltiples recompensas) cuyo objetivo es controlar la longitud de las respuestas de razonamiento sin sacrificar la corrección. El checkpoint corresponde a la configuración de la tabla 6 y la figura 2 (izquierda) del artículo asociado al código de SA-MRPO.

La arquitectura subyacente es la del modelo base: un transformer decoder-only de la familia Qwen2 con 7.615.616.512 parámetros totales, derivado del destilado de DeepSeek-R1 sobre Qwen2.5-Math-7B. El ajuste se realizó durante una época (149 pasos) sobre el conjunto DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un límite de 4096 tokens por respuesta. La innovación principal es la recompensa adaptativa de longitud: una recompensa cuadrática sobre la longitud con cotas (L_min, L_max) = (1024, 2048) tokens, combinada con la recompensa de corrección.

Su relevancia es acotada pero clara: es un artefacto reproducible para investigadores que estudien el equilibrio entre precisión y verbosidad en modelos de razonamiento, no un modelo listo para producción. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los pesos se distribuyen en float32 (30,5 GB de repositorio), lo que encarece su despliegue. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado con RL (SA-MRPO) sobre DeepSeek-R1-Distill-Qwen-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el limite de respuesta usado en entrenamiento y evaluacion es de 4096 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos publicados estan en float32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-7B, un transformer decoder-only de la familia Qwen2 con 7.615 millones de parámetros, destilado por DeepSeek a partir de su modelo de razonamiento R1. Sobre esa base, el autor aplicó SA-MRPO (una variante de optimización de política con múltiples recompensas) con un coeficiente γ = 0.5 y semilla 45. El entrenamiento consistió en una época de 149 pasos sobre DeepScaleR-Preview, con 4 respuestas muestreadas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un límite de 4096 tokens por respuesta.

La innovación técnica del experimento es la configuración de razonamiento adaptativo: la función de recompensa combina la corrección de la respuesta con una recompensa cuadrática sobre la longitud, acotada entre 1024 y 2048 tokens. Esto empuja al modelo a producir cadenas de razonamiento dentro de esa banda, penalizando tanto respuestas demasiado cortas como demasiado largas. No se documentan en la información disponible detalles sobre el dataset de RLHF/DPO más allá de DeepScaleR-Preview, ni sobre técnicas de decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso, heredado del destilado de DeepSeek-R1.
- Resolución de problemas de competición (AIME, AMC, MATH, Minerva) con cadenas de razonamiento acotadas por el entrenamiento.
- Modo de razonamiento con etiquetas think, propio del modelo base DeepSeek-R1-Distill.
- Generación de código y matemáticas a nivel de modelo de 7B, sin garantías específicas documentadas en esta ficha.
- Conversación multi-turno según el pipeline text-generation declarado.
- Compatibilidad con text-generation-inference y endpoints compatibles (según tags del repositorio).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente; el modelo base tiene razonamiento extenso, pero el ajuste RL se centró en matemáticas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre control de longitud en RL: el checkpoint sirve para reproducir la tabla 6 y la figura 2 del artículo de SA-MRPO, comparando curvas de precisión frente a longitud de respuesta con la configuración adaptativa (1024-2048 tokens).
- Evaluación de recompensas multi-objetivo: útil para estudiar cómo interactúa una recompensa de corrección con una recompensa cuadrática de longitud en un modelo de 7B, con semilla fija (45) para comparaciones controladas.
- Benchmarking de razonamiento matemático: se puede ejecutar sobre AIME24, AMC23, MATH500 y Minerva con el script `samrpo.evaluate` para obtener métricas de precisión y longitud media de respuesta.
- Estudio de destilados de DeepSeek-R1: permite analizar cómo se degrada o se mantiene el rendimiento del modelo base tras un ajuste RL corto (149 pasos) sobre DeepScaleR-Preview.
- Reproducibilidad de experimentos: al publicarse los pesos en float32 y la configuración `table6_adaptive.yaml`, se puede reentrenar o comparar con otras semillas y valores de γ.
- Docencia e investigación académica: como ejemplo práctico de pipeline RL con múltiples recompensas sobre un modelo abierto de 7B, con licencia MIT que facilita su uso en cursos y laboratorios.

## Benchmarks y rendimiento

Resultados de evaluación externa publicados en la model card (decodificación greedy, límite de 4096 tokens):

| Benchmark | Problemas | Precisión (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 16,67 | 1060 |
| AMC23 | 83 | 55,42 | 734 |
| MATH500 | 500 | 74,20 | 520 |
| Minerva | 272 | 24,26 | 467 |
| Media | — | 42,64 | 695 |

No se han publicado en la información disponible resultados comparativos frente a otros checkpoints de SA-MRPO ni frente al modelo base en las mismas condiciones, por lo que no se puede establecer una comparación numérica directa.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 30,5 GB, por lo que se necesita al menos una GPU de 40 GB (A100 40GB, A6000 48GB) para cargarlos sin cuantizar. Con cuantización a 8 bits se reduciría a unos 8 GB y a 4 bits a unos 4-5 GB, aunque no se documentan cuantizaciones publicadas.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o A6000 para float32; RTX 4090 (24 GB) solo con cuantización.
- Cabe en GPU de consumo: sí, únicamente con cuantización (por ejemplo, RTX 4090, RTX 3090 o RTX 4080 con 4-8 bits), no en float32.
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference (tag endpoints_compatible) y, previsiblemente, vLLM o llama.cpp tras convertir los pesos; no se documentan recetas oficiales para estas dos últimas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión MATH500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g0.5_s45 | 7,6B | no disponible | 74,20 % | MIT | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,6B | no disponible | no disponible en la información | MIT | Hugging Face (ampliamente usado) |
| Qwen2.5-Math-7B | 7,6B | no disponible | no disponible en la información | Apache 2.0 (según el modelo original) | Hugging Face |

La comparación numérica con el modelo base y con Qwen2.5-Math-7B no está disponible en la información proporcionada, por lo que no se puede afirmar si el ajuste SA-MRPO mejora o degrada la precisión respecto a ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un destilado de DeepSeek-R1, puede heredar sesgos del corpus de entrenamiento original.
- Riesgo de alucinación: presente como en cualquier modelo generativo; el ajuste RL sobre matemáticas no elimina las alucinaciones fuera de ese dominio.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada y los idiomas soportados no se especifican; el entrenamiento se centró en problemas matemáticos en inglés.
- Restricciones de licencia: MIT, permite uso comercial, pero el autor no ofrece garantías y el modelo base tiene su propia licencia que conviene revisar.
- Caveat para producción: es un checkpoint de investigación con 0 descargas, sin cuantizaciones publicadas, en float32 y sin documentación sobre tool calling ni agentes; no se recomienda como modelo de producción sin una evaluación propia.
- El entrenamiento fue corto (149 pasos, una época) y sobre un único conjunto (DeepScaleR-Preview), lo que limita la generalización fuera de matemáticas.
- La configuración adaptativa de longitud puede producir respuestas truncadas o forzadas a la banda 1024-2048 tokens en problemas que requieran razonamientos más largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g0.5_s45
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuración de entrenamiento: `samrpo/configs/table6_adaptive.yaml` (incluida en el release de código del autor, no enlazada en la información disponible)
- Script de evaluación: `python -m samrpo.evaluate --model noMushroom/samrpo-table6_adaptive-samrpo_g0.5_s45` (release de código del autor, no enlazado en la información disponible)
- Artículo, blog o repositorio de SA-MRPO: no disponibles en la información proporcionada.
