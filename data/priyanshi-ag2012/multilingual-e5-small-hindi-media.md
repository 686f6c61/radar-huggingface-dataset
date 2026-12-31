# priyanshi-ag2012/multilingual-e5-small-hindi-media

## Resumen

`multilingual-e5-small-hindi-media` es un modelo de recuperación de pasajes (retrieval / sentence-similarity) derivado de `intfloat/multilingual-e5-small` mediante fine-tuning con aprendizaje contrastivo. Lo desarrolla la usuaria priyanshi-ag2012 y está orientado a un dominio muy concreto: informes y artículos sobre el sector indio del cine, la televisión y el streaming, con preguntas en inglés, hindi o hinglish.

El modelo resuelve el paso de búsqueda semántica del agente Media Trends Agent: dada una pregunta, devuelve el pasaje del informe que la responde, usando prefijos `query:` y `passage:` y vectores normalizados de 384 dimensiones comparados por producto escalar. Se distribuye en formato ONNX (183 MB) con la tabla de vocabulario cuantizada a 8 bits y las 12 capas en precisión completa, lo que permite ejecución en CPU con `onnxruntime`.

Es relevante porque ilustra cómo un encoder pequeño multilingüe puede especializarse en un vertical editorial concreto con apenas 5.622 pares pregunta-respuesta, mejorando la tasa de acierto de recuperación del 74% al 80% en preguntas nuevas y del 80% al 91% en el conjunto de retención respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (embedding multilingüe, 12 capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado configurado en el tokenizador) |
| Tipos de cuantizacion | Vocabulario a 8 bits; capas en precisión completa; formato ONNX |
| Idiomas soportados | Hindi (hi), inglés (en); preguntas en hinglish |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, 183 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia E5-small, con 12 capas y vectores de salida de 384 dimensiones. Hereda el tokenizador y la tabla de vocabulario de `intfloat/multilingual-e5-small` sin modificarlos; solo se entrenaron las 12 capas del modelo.

El entrenamiento se realizó con aprendizaje contrastivo sobre 5.622 pares de pregunta y pasaje que responde, repartidos aproximadamente por igual entre inglés, hinglish e hindi. Los pasajes proceden de informes públicos y artículos sobre el sector indio de medios y entretenimiento publicados entre 2022 y 2026; las preguntas se generaron con NVIDIA Nemotron a partir de los pasajes y posteriormente se filtraron. Para cada pregunta, en el objetivo contrastivo se exige que el pasaje correcto puntúe por encima de los demás pasajes del batch y también por encima de un pasaje "impostor" parecido que el modelo original había asignado cerca en el ranking. Se aplicaron 2 rondas con batches de 48 y tasa de aprendizaje 3e-5.

Se excluyeron del entrenamiento tanto las páginas asociadas a 100 preguntas de test nuevas como 734 preguntas con sus pasajes reservadas para evaluación.

## Capacidades

- Generación de embeddings de texto (feature-extraction) de 384 dimensiones para similitud semántica.
- Recuperación de pasajes (retrieval) mediante producto escalar entre embeddings normalizados.
- Búsqueda semántica con preguntas en inglés, hindi y hinglish sobre corpus mayoritariamente en inglés.
- Formato de prompt prefijado: `query: ` para preguntas y `passage: ` para pasajes.
- Ejecución ligera en CPU mediante ONNX Runtime.
- Búsqueda híbrida cuando se combina con búsqueda léxica (el agente que la usa mezcla word search y meaning search), aunque el modelo por sí solo solo cubre la parte semántica.
- No incluye generación de texto, tool calling ni razonamiento multi-paso; es estrictamente un modelo de embeddings para el paso de búsqueda.

## Casos de uso

- Búsqueda semántica en un agente de análisis de medios: el modelo recupera el pasaje de un informe que responde a una pregunta sobre audiencia, taquilla o inversión en broadcast; encaja porque su entrenamiento se centró exactamente en esa tarea y vertical.
- Atención en portales de información del sector: permite indexar artículos sobre cine y streaming y responder preguntas ideales en inglés o transliteradas a hindi.
- Búsqueda híbrida en un RAG: combinado con un índice léxico (BM25) para obtener los mejores candidatos antes de una etapa de resumen con un modelo generativo.
- Soporte multilingüe en consultas de usuario: la misma consulta puede llegar en hindi o en hinglish y el modelo sigue recuperando pasajes en inglés del corpus.
- Exploración de corpus documentales: clusterización y deduplicación de pasajes de informes de la industria usando la similitud coseno de los 384 embeddings.
- Enrutado de preguntas a fuentes: seleccionar el informe relevante antes de pasar la pregunta a un módulo de respuesta, gracias a la alta tasa de acierto de recuperación en conjunto de retención (91%).
- Despliegue en CPU para prototipos: el formato ONNX de 183 MB se ejecuta sin GPU en un procesador estándar, útil para cuadernos y entornos sin aceleración.

## Benchmarks y rendimiento

Porcentaje de preguntas en que el pasaje correcto está entre los pasajes que el sistema de búsqueda completo (búsqueda léxica más búsqueda semántica) entrega al paso de redacción:

| Conjunto de preguntas | Modelo original | Este modelo |
|---|---|---|
| 100 preguntas nuevas, escritas antes del entrenamiento | 74% | 80% |
| 734 preguntas retenidas, del mismo tipo que las de entrenamiento | 80% | 91% |
| 99 preguntas más antiguas, usadas para ajustar la búsqueda del agente | 93% | 89% |

No se publican benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB, etc.) ni comparativas numéricas frente a otros encoders en la información disponible.

## Requisitos de hardware

- Tamaño del archivo: 183 MB en ONNX (vocabulario a 8 bits, capas en precisión completa).
- Ejecución en CPU: el autor indica que funciona en un procesador normal con `onnxruntime`, sin GPU.
- VRAM estimada en GPU: no disponible; por tamaño de modelo (encoder small con 12 capas) cabría en cualquier GPU consumer, pero no se ha verificado ni publicado.
- GPUs recomendadas: no disponible.
- Opciones de despliegue: ONNX Runtime (incluido en el ejemplo de la model card); el modelo es compatible con librerías basadas en transformers, pero la model card solo documenta la ruta ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `multilingual-e5-small-hindi-media` (este) | no disponible (derivado de e5-small) | 512 tokens | 80% / 91% / 89% en búsqueda de pasajes (conjuntos descritos arriba) | MIT | Hugging Face, ONNX |
| `intfloat/multilingual-e5-small` (modelo base) | no disponible | 512 tokens | 74% / 80% / 93% en los mismos conjuntos | MIT | Hugging Face |
| Otros encoders multilingües pequeños (p. ej. family E5 o BGE) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar directamente con el modelo base.

## Limitaciones y advertencias

- Entrenado solo con informes sobre medios indios: fuera de ese dominio, el modelo base puede ser mejor opción.
- Solo recupera pasajes; no genera respuestas ni verifica si el pasaje es correcto o está desactualizado.
- Ventana de contexto limitada a 512 tokens: pasajes y preguntas más largos se truncan.
- Datos de entrenamiento delimitados (2022–2026): puede tener sesgos del corpus y baja cobertura en temas más recientes o antiguos.
- Riesgo de falsos positivos en la recuperación: un pasaje semánticamente cercano puede no responder la pregunta, y el modelo no tiene una señal de confianza explícita.
- Licencia MIT: permite uso comercial con la obligación de conservar el aviso de copyright y la licencia; no hay restricciones específicas adicionales indicadas.
- El ejemplo de uso requiere descargar el tokenizador desde el modelo base; hay que mantener consistencia entre tokenizador y ONNX.
- No se publican métricas estándar (MTEB, retrieval benchmarks) ni resultados de latencia; no se recomienda usarlo en producción crítica sin una evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/priyanshi-ag2012/multilingual-e5-small-hindi-media
- Proyecto Media Trends Agent: https://github.com/priyanshi-2005/Media-trends-agent
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
