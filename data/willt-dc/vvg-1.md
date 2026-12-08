# willt-dc/VvG-1

## Resumen

VvG-1 es un clasificador de emociones multi-etiqueta para texto en ingles, desarrollado por Willinton Triana Cardona. Se construye mediante fine-tuning de `microsoft/deberta-v3-large` sobre el dataset GoEmotions, y devuelve para cada texto 28 probabilidades independientes: 27 emociones de GoEmotions mas la clase neutral. El modelo resuelve el problema de la clasificacion emocional granular, donde un mismo pasaje puede expresar varias emociones simultaneas (por ejemplo, tristeza y carino a la vez).

La propuesta tecnica mas destacable es que las salidas estan calibradas mediante temperature scaling (T = 1.0191) integrado en la cabeza de clasificacion, de modo que la sigmoide directa ya produce probabilidades calibradas. Ademas, el autor publica umbrales de decision por etiqueta en `config.json`, lo que evita el uso de un umbral plano de 0,5. El modelo tiene 435 millones de parametros, licencia Apache 2.0 y solo soporta ingles.

Es relevante para tareas de analisis de sentimiento fino, moderacion asistida y enriquecimiento de datos textuales, aunque su dominio de entrenamiento (comentarios de Reddit) limita su traslado directo a prosa formal o verso. El repositorio se publico en diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-large) con cabeza de clasificacion sigmoide de 28 vias |
| Parametros totales | 435.090.460 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | microsoft/deberta-v3-large (licencia MIT) |
| Tamano del repositorio | 1,7 GB |
| Tarea (pipeline) | text-classification |
| Etiquetas | 28 (27 emociones + neutral) |
| Calibracion | Temperature scaling, T = 1.0191 |

## Arquitectura y entrenamiento

VvG-1 es un encoder DeBERTa-v3-large (435 millones de parametros) al que se le anade una cabeza de clasificacion con 28 salidas independientes y activacion sigmoide, en lugar de una softmax. Esto permite que varias emociones esten presentes simultaneamente en el mismo texto. La innovacion principal es la calibracion: el autor aplica temperature scaling con T = 1.0191 dentro de la cabeza, de forma que la salida sigmoide ya es una probabilidad calibrada sin post-procesado externo. El error de calibracion esperado (ECE) en validacion pasa de 0,003 a 0,0025 tras la calibracion.

El entrenamiento usa GoEmotions (Demszky et al., 2020): 58.000 comentarios de Reddit en ingles, cada uno anotado por 3 a 5 evaluadores. Los objetivos son etiquetas suaves: para cada etiqueta, la fraccion de evaluadores que la seleccionaron, de modo que el modelo aprende el acuerdo entre anotadores en lugar de un voto mayoritario. Se emplea el split oficial de train/validation/test, y la calibracion se ajusta solo sobre validacion. El autor indica que se eliminaron respuestas sin etiqueta y comentarios de train duplicados en validacion/test. No se detalla el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO (no aplica a un clasificador).

## Capacidades

- Clasificacion multi-etiqueta de emociones en ingles con 28 etiquetas (admiration, amusement, anger, annoyance, approval, caring, confusion, curiosity, desire, disappointment, disapproval, disgust, embarrassment, excitement, fear, gratitude, grief, joy, love, nervousness, optimism, pride, realization, relief, remorse, sadness, surprise, neutral).
- Salidas probabilisticas independientes y calibradas (no suman 1), interpretables como la probabilidad de que un lector perciba cada emocion.
- Umbrales de decision por etiqueta publicados en `config.json` (`decision_thresholds`) para determinar que emociones estan presentes.
- Integracion con la pipeline `text-classification` de Transformers, con `top_k=None` y `function_to_apply="sigmoid"`.
- Compatible con text-embeddings-inference y endpoints segun los tags del repositorio.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Analisis de sentimiento fino en redes sociales: clasificar comentarios de foros y redes en 28 emociones permite segmentar la respuesta de la comunidad con mas matiz que positivo/negativo, usando las probabilidades calibradas para priorizar revision.
- Moderacion asistida: detectar combinaciones de emociones como anger, disgust o disapproval para encolar mensajes a revision humana, usando los umbrales por etiqueta en lugar de un corte fijo.
- Enriquecimiento de datasets de texto: anadir columnas de emociones percibidas a corpus de comentarios para entrenar otros modelos o para analisis exploratorio, aprovechando que las etiquetas son suaves y calibradas.
- Investigacion en percepcion emocional: estudiar el acuerdo entre el modelo y anotadores humanos en subconjuntos de GoEmotions, dado que el modelo aprende directamente la fraccion de acuerdo entre evaluadores.
- Monitorizacion de experiencia de cliente: clasificar resenas y tickets en ingles para detectar emociones como frustration, gratitude o disappointment y enrutar segun la emocion dominante.
- Analisis de comunidades online: medir la distribucion emocional de hilos de Reddit o foros a lo largo del tiempo, aprovechando que el modelo esta entrenado en ese dominio.
- Filtrado previo en pipelines de NLP: usar las probabilidades como features de entrada para clasificadores posteriores o para sistemas de recomendacion basados en tono emocional.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| Macro F1 | GoEmotions test (28 etiquetas) | 0,5120 |
| Micro F1 | GoEmotions test (28 etiquetas) | 0,5696 |
| ECE (vs. acuerdo entre evaluadores) | GoEmotions test | 0,0024 |
| Accuracy (6 clases mapeadas) | dair-ai/emotion test | 0,5680 |
| Neutral predicho como etiqueta top | dair-ai/emotion test | 0,0450 |
| Macro F1 (sentimiento mapeado) | poem_sentiment | 0,4374 |

El autor senala que el baseline BERT original de GoEmotions reporta un macro F1 de aproximadamente 0,46, por lo que VvG-1 lo supera en ese benchmark. Los resultados de DAIR y poem_sentiment usan las agrupaciones oficiales Ekman y de sentimiento de GoEmotions para mapear las 28 etiquetas a las clases de esos datasets.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,7 GB de pesos mas overhead de activaciones; en fp16 unos 0,9 GB.
- Cabe en GPU de consumo: RTX 3060 (12 GB), RTX 4060, RTX 4090 y cualquier GPU con 4 GB o mas en fp16.
- GPU recomendadas para throughput alto: A100, H100 o L4 para servir por lotes con text-embeddings-inference o TGI.
- Opciones de despliegue: pipeline de Transformers, text-embeddings-inference, endpoints compatibles; llama.cpp u Ollama no aplican directamente al no haber pesos GGUF publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VvG-1 | 435 M | no disponible | Multi-etiqueta 28 emociones, calibrado | apache-2.0 | Hugging Face |
| Baseline BERT de GoEmotions (Demszky et al., 2020) | no disponible | no disponible | Multi-etiqueta 28 emociones | no disponible | Referencia en paper |
| microsoft/deberta-v3-large | 435 M | no disponible | Modelo base encoder | MIT | Hugging Face |

El autor solo aporta la comparacion con el baseline BERT de GoEmotions (macro F1 en torno a 0,46 frente a 0,5120 de VvG-1). No se dispone de datos de otros clasificadores de emociones comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio limitado: entrenado sobre comentarios de Reddit; la prosa formal y el verso se leen como mas neutrales de lo que los anotadores humanos perciben (poem_sentiment macro F1 de 0,4374).
- Mide emocion percibida por el lector, no el estado interno del autor; no debe usarse para decisiones sobre individuos (cribado de salud mental, contratacion, moderacion sin revision humana).
- Sesgos: GoEmotions refleja la demografia y normas de sus fuentes de Reddit y de sus anotadores; la percepcion emocional varia entre culturas y dialectos.
- Solo ingles; no soporta otros idiomas.
- Riesgo de falso neutral: el modelo predice neutral como etiqueta top en el 4,5 % de los casos de dair-ai/emotion, lo que puede enmascarar emociones sutiles.
- Las etiquetas de GoEmotions son subjetivas y los evaluadores discrepan con frecuencia, por lo que el techo de F1 es bajo.
- Licencia Apache 2.0 para el modelo, pero el modelo base es MIT (Microsoft) y los datos de entrenamiento GoEmotions son CC BY 4.0; conviene revisar el archivo NOTICE para el cumplimiento de atribucion.
- No hay resultados de benchmarks verificados de forma independiente; los valores son declarados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willt-dc/VvG-1
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- Dataset GoEmotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Paper GoEmotions (Demszky et al., 2020): no disponible enlace directo en la informacion proporcionada
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
