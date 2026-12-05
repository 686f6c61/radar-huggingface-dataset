# SwahiliBench/SwahiliQwen3.5-9B

## Resumen

SwahiliQwen3.5-9B es una adaptación del modelo Qwen3.5-9B orientada al swahili, desarrollada por la organización SwahiliBench. El modelo se presenta como un fine-tuning para adaptación lingüística al swahili y se publica junto con una evaluación comparativa frente al modelo base en siete tareas específicas del idioma. La relevancia actual radica en que el swahili es una de las lenguas africanas con mayor número de hablantes y, sin embargo, sigue estando infrarrepresentada en los grandes modelos de propósito general.

El repositorio, sin embargo, es en este momento únicamente una página de descripción y resultados de evaluación: los pesos del modelo no están incluidos y se anuncia su publicación por separado en una fecha posterior. Por tanto, no es posible ejecutar el modelo a partir de este repositorio, y la información sobre arquitectura, datos de entrenamiento, método de ajuste y licencia no está especificada en esta release.

La información disponible permite evaluar la mejora reportada frente al modelo base en seis de las siete tareas, pero no permite reproducir el modelo ni conocer sus detalles técnicos de construcción. Cualquier uso en producción queda condicionado a la futura liberación de pesos y a la publicación de una licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen3.5-9B, sin detalles en la model card) |
| Parametros totales | 9B (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sw (swahili), en (inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (los pesos no están publicados en este repositorio) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Se indica únicamente que se trata de una adaptación de Qwen3.5-9B mediante fine-tuning para adaptación lingüística al swahili, sin especificar si se empleó ajuste supervisado, RLHF, DPO u otra técnica. Tampoco se detallan el volumen de tokens de entrenamiento, la composición del dataset, el hardware utilizado ni la duración del entrenamiento; todos estos datos se declaran explícitamente como no especificados en esta release.

No se documenta ninguna innovación técnica destacable (decodificación especulativa, atención lineal, arquitecturas híbridas, etc.). La única información técnica sustantiva es la comparación de resultados frente al modelo base en siete tareas de evaluación del swahili, que sugiere un proceso de ajuste orientado a mejorar comprensión lectora, razonamiento matemático, inferencia, análisis de sentimiento, traducción EN→SW y reconocimiento de entidades.

## Capacidades

- Generación de texto en swahili e inglés, según los idiomas declarados en la model card.
- Comprensión lectora en swahili (evaluada con Belebele-SW).
- Razonamiento matemático en swahili (evaluado con AfriGSM-SW).
- Inferencia en lenguaje natural en swahili (evaluada con AfriXNLI-SW).
- Análisis de sentimiento en swahili (evaluado con AfriSenti-SW).
- Traducción automática bidireccional inglés-swahili (evaluada con FLORES en ambos sentidos).
- Reconocimiento de entidades nombradas en swahili (evaluado con MasakhaNER-SW).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Traducción automática EN→SW en flujos editoriales o de localización: el modelo reporta una mejora de COMET de 0.7585 a 0.8365 frente al base en FLORES EN-SW, lo que lo hace adecuado para pretraducir contenidos hacia swahili antes de revisión humana. No obstante, la dirección inversa SW→EN empeora (0.8354 a 0.8030), por lo que no conviene usarlo como traductor único en ambos sentidos.
- Atención al cliente en swahili: el modelo puede gestionar conversaciones en swahili con mayor precisión que el base en comprensión lectora (91,48% frente a 87,94% en Belebele-SW), lo que resulta útil para sistemas de soporte en mercados de África Oriental.
- Análisis de sentimiento de reseñas y redes sociales en swahili: con un Macro-F1 de 48,01% en AfriSenti-SW, es más adecuado para triaje y priorización que para decisiones automáticas de alto impacto, dado el margen de error.
- Extracción de entidades en documentos en swahili: el Entity-F1 de 66,88% en MasakhaNER-SW permite su uso en pipelines de indexación o anonimización con revisión posterior.
- Razonamiento matemático asistido en entornos educativos en swahili: la mejora en AfriGSM-SW (83,33% a 87,15%) lo hace viable para tutores automáticos de matemáticas en swahili, siempre que se valide la corrección de las respuestas.
- Inferencia de lenguaje natural para clasificación de textos en swahili: con un 68,50% en AfriXNLI-SW, puede emplearse en tareas de entailment y clasificación semántica con umbrales de confianza ajustados.
- Evaluación comparativa de adaptaciones lingüísticas: el repositorio sirve como referencia metodológica para medir el impacto del fine-tuning en swahili frente a un modelo base, útil para investigadores que diseñen sus propias adaptaciones.

## Benchmarks y rendimiento

| Dataset | Métrica | Qwen3.5-9B | SwahiliQwen3.5-9B |
|---|---|---:|---:|
| Belebele-SW | Accuracy | 87,94% | 91,48% |
| AfriGSM-SW | Accuracy | 83,33% | 87,15% |
| AfriXNLI-SW | Accuracy | 65,42% | 68,50% |
| AfriSenti-SW | Macro-F1 | 46,09% | 48,01% |
| FLORES EN-SW | COMET | 0,7585 | 0,8365 |
| FLORES SW-EN | COMET | 0,8354 | 0,8030 |
| MasakhaNER-SW | Entity-F1 | 61,83% | 66,88% |

El modelo mejora al base en seis de las siete tareas, con la excepción de FLORES SW-EN, donde el modelo base obtiene un COMET superior. Los autores señalan explícitamente que se trata de diferencias dependientes de la tarea y no de una mejora uniforme.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al no haberse publicado los pesos ni la arquitectura, no es posible estimar requisitos de memoria con rigor. Como referencia orientativa para un modelo de 9B en precisión de 16 bits, se requerirían aproximadamente 18 GB de VRAM solo para pesos, más memoria para el contexto y el estado de la KV cache; en cuantización de 8 bits, alrededor de 9-10 GB, y en 4 bits, alrededor de 5-6 GB. Estas cifras son estimaciones genéricas y no están confirmadas por el autor.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; dependería de la cuantización y del contexto, que no se especifican.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en swahili | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| SwahiliQwen3.5-9B | 9B (según nombre) | no disponible | Mejora en 6 de 7 tareas frente al base | no disponible | No publicados en este repositorio |
| Qwen3.5-9B (base) | 9B | no disponible | Resultados inferiores en 6 de 7 tareas | no disponible | No confirmada en la información proporcionada |
| Otras adaptaciones al swahili | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Los pesos del modelo no están publicados en este repositorio; se anuncia una liberación separada sin fecha concreta. No es posible ejecutar ni evaluar el modelo de forma independiente.
- No se especifica la licencia, lo que impide conocer si el uso comercial está permitido.
- No se detallan los datos de entrenamiento, el método de ajuste, el hardware ni la duración del entrenamiento, lo que limita la reproducibilidad y la evaluación de riesgos.
- El modelo empeora frente al base en traducción SW→EN (COMET 0,8030 frente a 0,8354), por lo que no debe asumirse una mejora uniforme en tareas multilingües.
- El Macro-F1 en análisis de sentimiento (48,01%) es bajo en términos absolutos, lo que indica un riesgo considerable de error en clasificación fina de sentimiento.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a los modelos generativos de esta escala.
- Sesgos conocidos: no documentados en la model card.
- Limitaciones de contexto e idioma: el contexto no se especifica y los idiomas declarados son únicamente sw y en.
- La evaluación se limita a siete tareas y no cubre seguridad, robustez ante ataques de prompt ni comportamiento en dominios especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SwahiliBench/SwahiliQwen3.5-9B
- Organización SwahiliBench: https://huggingface.co/SwahiliBench
- Resultados de evaluación (CSV referenciado en la model card): https://huggingface.co/SwahiliBench/SwahiliQwen3.5-9B/blob/main/evaluation_results.csv
- Paper o DOI: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
