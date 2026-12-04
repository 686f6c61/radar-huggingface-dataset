# tadiecool29/MTL-Tadesse-AfroXLMR-Social-UnNormalized

## Resumen

MTL-Tadesse-AfroXLMR-Social-UnNormalized es un modelo de lenguaje basado en encoder, obtenido mediante fine-tuning supervisado del checkpoint Tadesse/AfroXLMR-Social, que a su vez deriva de la familia XLM-R. Lo publica el usuario tadiecool29 en Hugging Face bajo licencia MIT y está orientado a tareas de clasificación multilingüe en redes sociales, concretamente a la detección de postura (stance) y análisis de sentimiento. El sufijo "UnNormalized" indica que el preprocesamiento del texto de entrada no aplica normalización, un detalle relevante para la reproducibilidad del pipeline.

El modelo tiene 559.897.607 parámetros (aproximadamente 560 millones), lo que lo sitúa en la gama de encoders tipo BERT/XLM-R de tamano medio, adecuado para inferencia en CPU y GPU consumer. No es un modelo generativo: es un modelo de clasificación multi-tarea que produce etiquetas de stance y sentimiento a partir de texto. Su relevancia radica en el contexto africano multilingüe y en el uso de un backbone AfroXLMR-Social, especializado en texto de redes sociales de lenguas africanas.

La model card es escueta y generada automáticamente por el Trainer de Hugging Face; no documenta el dataset de entrenamiento ni los idiomas cubiertos. Los resultados declarados en evaluación (F1 global de 0,7509) son modestos y el modelo no cuenta con descargas ni likes en el momento de la consulta, por lo que debe considerarse un experimento de investigación más que un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia XLM-R / AfroXLMR-Social) |
| Parametros totales | 559.897.607 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone XLM-R, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; cuantización no documentada) |
| Idiomas soportados | no disponible (el backbone AfroXLMR-Social está orientado a lenguas africanas, pero la model card no lo especifica) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de clasificación sobre el checkpoint Tadesse/AfroXLMR-Social, que pertenece a la familia de encoders multilingües XLM-R. La cabeza de clasificación es multi-tarea: produce simultáneamente predicciones de stance y de sentimiento, de ahí el prefijo MTL (multi-task learning). No se trata de un modelo generativo ni de un modelo de mezcla de expertos; es un encoder denso de unos 560 millones de parámetros.

El entrenamiento se realizó con el Trainer de Hugging Face durante 10 épocas, con learning rate 1e-5, batch size 16, optimizador AdamW fused, scheduler coseno con 300 pasos de warmup, semilla 42 y precisión mixta nativa (AMP). El dataset de entrenamiento no está documentado en la model card ("unknown dataset"). El autor reporta resultados por época: el mejor F1 global se alcanza en la época 3 (0,7695), y a partir de ahí el modelo sobreajusta, con la validation loss subiendo de 1,2686 en la época 3 a 2,0837 en la época 6. El checkpoint final corresponde a la época 6, no a la mejor época, lo que es un caveat importante.

## Capacidades

- Clasificación de postura (stance detection) en texto: el modelo asigna una etiqueta de postura a un texto de entrada.
- Análisis de sentimiento: clasificación de polaridad en el mismo forward pass que la tarea de stance.
- Aprendizaje multi-tarea: ambas cabezas se entrenan conjuntamente, lo que puede aprovechar señal compartida entre tareas.
- Procesamiento de texto de redes sociales: el backbone AfroXLMR-Social está orientado a texto informal y ruidoso de plataformas sociales.
- Multilingüismo potencial: heredado del backbone XLM-R/AfroXLMR, aunque no confirmado explícitamente para este checkpoint.
- No soporta generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Análisis de opinión en redes sociales: clasificar automáticamente la postura y el sentimiento de publicaciones en plataformas sociales, aprovechando el backbone especializado en texto informal.
- Monitorización de discurso público en lenguas africanas: el backbone AfroXLMR-Social está pensado para este dominio, por lo que el modelo puede usarse para detectar posturas en conversaciones multilingües africanas, siempre que se valide el rendimiento real por idioma.
- Investigación en procesamiento de lenguas de bajos recursos: como checkpoint de referencia para experimentos de clasificación multi-tarea en entornos académicos.
- Moderación de contenido asistida: señal auxiliar de sentimiento y postura para priorizar revisiones humanas en foros y comentarios.
- Análisis de encuestas abiertas: clasificar respuestas de texto libre en dos ejes (postura y sentimiento) para tabulación semiautomática.
- Prototipado rápido en CPU: con 560 millones de parámetros, el modelo puede ejecutarse en CPU para pruebas de concepto y pipelines de bajo volumen.
- Baseline para fine-tuning posterior: punto de partida para ajustar a un dominio concreto con un dataset etiquetado propio.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (model-index sin entradas; datos tomados de la model card):

| Metrica | Valor (epoca 6, checkpoint final) | Mejor valor reportado (epoca 3) |
|---|---|---|
| Loss | 2,0837 | 1,2686 |
| Stance F1 | 0,7655 | 0,7773 |
| Sentiment F1 | 0,7364 | 0,7616 |
| F1 global | 0,7509 | 0,7695 |
| Stance accuracy | 0,7544 | 0,7706 |
| Sentiment accuracy | 0,7444 | 0,7656 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,1-1,3 GB para los pesos; en fp32, unos 2,2-2,5 GB.
- Cabe en cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) y también en CPU para volúmenes moderados.
- GPU recomendadas para mayor throughput: RTX 4090, A100, H100; el modelo es pequeño y el cuello de botella será el preprocesado de texto, no la GPU.
- Opciones de despliegue: transformers con pipeline de clasificación, Text Generation Inference no aplica (no es generativo); se puede servir con FastAPI + transformers, o exportar a ONNX para inferencia optimizada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MTL-Tadesse-AfroXLMR-Social-UnNormalized | 559,9 M | no disponible | Clasificación stance + sentimiento | MIT | Hugging Face |
| XLM-RoBERTa base | ~278 M | 512 | Encoder multilingüe genérico | MIT | Hugging Face |
| AfroXLMR-Social (backbone) | ~560 M | 512 (típico) | Encoder para texto social africano | no disponible | Hugging Face |
| mBERT | ~178 M | 512 | Encoder multilingüe genérico | Apache 2.0 | Hugging Face |

La comparación de rendimiento con estas alternativas no está disponible: el autor no publica comparaciones y los benchmarks de la model card son solo internos.

## Limitaciones y advertencias

- El checkpoint publicado corresponde a la época 6, no a la mejor época (época 3), por lo que el rendimiento reportado en la evaluación final es inferior al mejor observado durante el entrenamiento.
- El dataset de entrenamiento no está documentado; se desconoce su composición, tamano y balance de clases, lo que impide evaluar sesgos.
- Riesgo de sobreajuste evidenciado por la curva de validation loss creciente a partir de la época 3.
- No se especifican los idiomas cubiertos ni el rendimiento por idioma; el multilingüismo es una suposición basada en el backbone, no un dato confirmado.
- Modelo de clasificación, no generativo: no puede usarse para generación de texto, razonamiento, código ni agentes.
- Sin descargas ni likes en el momento de la consulta; sin validación externa de la comunidad.
- Licencia MIT permite uso comercial, pero la ausencia de documentación sobre el dataset de entrenamiento puede plantear dudas sobre la procedencia de los datos y su cumplimiento normativo.
- La model card está generada automáticamente y contiene secciones sin completar ("More information needed").
- No se han publicado resultados de benchmarks externos ni comparativas con modelos similares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tadiecool29/MTL-Tadesse-AfroXLMR-Social-UnNormalized
- Modelo base: https://huggingface.co/Tadesse/AfroXLMR-Social
