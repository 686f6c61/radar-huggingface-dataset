# priyam-saha17/readeasy

## Resumen

ReadEasy es un adaptador LoRA de simplificación de texto en inglés entrenado sobre el modelo base Qwen/Qwen3.5-4B. Su tarea es reescribir pasajes periodísticos a un nivel de lectura controlado (Elementary o Intermediate) conservando de forma literal todos los hechos, nombres propios, cifras y fechas del original. Está desarrollado por el usuario priyam-saha17 mediante la plataforma Adaption AutoScientist, en el marco de la Adaptive Intelligence Challenge (Adaption x HackCulture, diciembre de 2026).

El modelo resuelve un problema concreto de procesamiento de lenguaje natural educativo: la adaptación de textos complejos para lectores de inglés como segunda lengua o para personas que leen por debajo de su nivel de confort. A diferencia de un resumidor o un traductor, ReadEasy no elimina información ni cambia el idioma; únicamente reduce la complejidad léxica y sintáctica. El adaptador se distribuye con licencia Apache-2.0 y está pensado para inferencia text2text-generation en inglés.

La relevancia técnica del proyecto reside en su metodología de evaluación: el split de entrenamiento y test se realiza por artículo y no por par de frases, evitando la fuga de pasajes casi idénticos entre conjuntos, un error habitual en este tipo de corpus. El autor declara explícitamente que no reclama estado del arte, sino mejora sobre el modelo base sin ajustar en un split libre de fugas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen/Qwen3.5-4B) |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (adaptador); datos de entrenamiento CC BY-SA 4.0 |
| Formato de pesos | No disponible (adaptador LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

ReadEasy es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parámetros. El adaptador se entrena mediante SFT (supervised fine-tuning) con búsqueda de receta (recipe search) gestionada por Adaption AutoScientist. El pipeline de datos incluye ingesta y mapeo con Adaptive Data (5.117 filas de chat con columna `messages` multi-turno), evaluación de calidad (grado B, 8/10, dominio writing-editing-communication), deduplicación, definición de un Blueprint con la restricción de preservar todo hecho, nombre, número y fecha sin añadir nada nuevo, y análisis de reducción de longitud por nivel objetivo con la herramienta Visualize.

Los datos de entrenamiento provienen del dataset priyam-saha17/readeasy-onestopenglish: 5.117 pares de entrenamiento extraídos de 156 artículos, derivados del corpus OneStopEnglish (Vajjala & Lucic, 2018, CC BY-SA 4.0), reescritos a tres niveles de lectura por profesionales de la enseñanza del inglés. El split se realiza por artículo y no por par: cada artículo existe en los tres niveles, de modo que un split aleatorio filtraría pasajes casi idénticos al conjunto de test e inflaría las métricas. El solapamiento de artículos entre train y test es cero. Se desactivaron deliberadamente las funciones Prompt Rephrase, Prompt Metadata Injection y House Special para no regenerar las completions, que son reescrituras de editores profesionales y constituyen el estándar de referencia. Adaptive Data se usó como capa de ingesta, evaluación, deduplicación y Blueprint, no como motor de transformación de datos.

## Capacidades

- Reescritura de texto en inglés a un nivel de lectura objetivo (Elementary o Intermediate).
- Preservación literal de hechos, nombres propios, cifras y fechas del texto fuente.
- Reducción de complejidad léxica y sintáctica (frases más cortas, vocabulario más sencillo).
- Generación text2text en inglés, orientada a pasajes completos (unidad de trabajo: párrafos, no frases sueltas).
- No realiza resumen, traducción ni verificación de hechos; su función es exclusivamente la reescritura controlada por nivel.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Adaptación de materiales didácticos de inglés: el modelo reescribe artículos periodísticos o textos auténticos a nivel Elementary o Intermediate para su uso en el aula, manteniendo intactos los datos factuales que el profesor necesita evaluar.
- Plataformas de lectura graduada: integración en un pipeline editorial que genera automáticamente versiones simplificadas de un mismo artículo para distintos niveles, aprovechando que el corpus de entrenamiento cubre tres niveles por artículo.
- Apoyo a lectores de inglés como segunda lengua: simplificación bajo demanda de noticias o documentos largos para usuarios que leen por debajo de su nivel de confort, sin pérdida de información.
- Accesibilidad cognitiva: generación de versiones de lectura fácil de comunicados o notas de prensa para personas con dificultades de comprensión lectora, con la garantía de que cifras y nombres no se alteran.
- Preparación de exámenes de comprensión lectora: creación de versiones adaptadas de textos fuente para calibrar la dificultad de ejercicios, manteniendo la integridad de los hechos evaluables.
- Investigación en simplificación de texto: uso como baseline ajustado sobre Qwen3.5-4B en experimentos de text simplification con métricas SARI, FKGL y preservación de hechos, sobre un split libre de fugas por artículo.
- Edición periodística interna: reescritura rápida de borradores densos a un registro más llano para boletines o resúmenes para suscriptores, conservando nombres y cifras.

## Benchmarks y rendimiento

Los resultados del adaptador y del modelo base figuran como TBD (pendientes) en la model card. Solo están publicados el suelo (copiar la entrada) y el techo (el objetivo humano evaluado contra sí mismo).

| Sistema | SARI | Cambio FKGL | Hechos conservados |
|---|---|---|---|
| Copiar la entrada (suelo) | 15,95 | 0,00 | 100% |
| Qwen3.5-4B base | TBD | TBD | TBD |
| ReadEasy | TBD | TBD | TBD |
| Objetivo humano (techo) | 90,44 | -2,05 | - |

La evaluación se realiza sobre 954 pares reservados de 33 artículos no vistos. SARI es la métrica principal; el cambio en Flesch-Kincaid Grade Level mide si el texto realmente se volvió más fácil; la comprobación de preservación de hechos verifica que todo número y nombre en mayúsculas del original sobrevive en la reescritura. El techo puntúa el texto humano contra sí mismo y es una cota superior, no un objetivo alcanzable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, un modelo base de 4B en precisión FP16 requiere aproximadamente 8 GB de VRAM solo para pesos, más memoria para el contexto y el adaptador LoRA.
- GPU recomendadas: no disponible. Por tamaño del modelo base, cabría en GPUs consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) en FP16, y en GPUs de datacenter (A100, H100) para despliegues con mayor concurrencia.
- Cabe en GPU consumer: previsiblemente sí en tarjetas con 12 GB o más en cuantización de 8 bits o inferior, aunque el autor no publica requisitos verificados.
- Opciones de despliegue: no disponibles en la información proporcionada. Al ser un adaptador LoRA sobre Qwen3.5-4B, sería desplegable con los mismos motores que el modelo base (vLLM, TGI, llama.cpp, Ollama), pero no hay confirmación del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El autor indica explícitamente que no reclama estado del arte y que, para la tarea de generación sobre este corpus, no existe un leaderboard canónico. La única comparación documentada es contra el modelo base Qwen3.5-4B sin ajustar (resultados TBD) y contra los límites de suelo (copiar la entrada) y techo (objetivo humano).

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ReadEasy (LoRA sobre Qwen3.5-4B) | Adaptador sobre 4B | No disponible | Apache-2.0 | Hugging Face |
| Qwen3.5-4B base | 4B | No disponible | Apache-2.0 | Hugging Face |
| Objetivo humano (referencia del corpus) | No aplica | No aplica | CC BY-SA 4.0 (datos) | Dataset público |

## Limitaciones y advertencias

- La fuente de entrenamiento es periodismo británico de un único editor; otros géneros (técnico, legal, académico, literario) no están evaluados.
- La unidad de trabajo son párrafos, no frases individuales; el comportamiento en frases sueltas no está documentado.
- El corpus de origen es pequeño (189 artículos en total; 156 en entrenamiento), por lo que la cobertura de vocabulario es limitada.
- El autor no reclama estado del arte: en clasificación de legibilidad el corpus está saturado (99% de precisión reportada en la literatura), y para generación no hay leaderboard canónico. La única afirmación es la mejora sobre el modelo base sin ajustar en un split libre de fugas.
- Riesgo de alucinación: no evaluado en la información disponible; la instrucción de no añadir nada nuevo está en el Blueprint de entrenamiento, pero no hay métrica publicada de fidelidad factual más allá de la preservación de números y nombres en mayúsculas.
- Sesgos conocidos: no documentados.
- Restricción de licencia: el adaptador es Apache-2.0, pero los datos de entrenamiento son CC BY-SA 4.0 (share-alike), lo que puede afectar a la redistribución de derivados del dataset.
- Los resultados de benchmarks del adaptador y del modelo base están pendientes (TBD), por lo que no hay evidencia cuantitativa publicada del rendimiento real.
- El modelo solo soporta inglés; no hay capacidades multilingües documentadas.
- No se documenta soporte de tool calling, agentes ni contexto largo verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/priyam-saha17/readeasy
- Dataset de entrenamiento: https://huggingface.co/datasets/priyam-saha17/readeasy-onestopenglish
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Corpus OneStopEnglish (Vajjala & Lucic, 2018): no se proporciona URL en la información disponible.
