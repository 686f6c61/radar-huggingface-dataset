# zodumair/sifta-fake-news-detector

## Resumen

SIFTA Fake-News Detector es un clasificador binario de textos periodísticos en inglés y urdu, desarrollado por zodumair en el marco de SIFTA (Secure Intelligent Fake-content Trust Analyzer), un proyecto de fin de carrera de la Sir Syed University of Engineering & Technology de Karachi. El modelo parte de `xlm-roberta-base` (278 millones de parámetros) y se ha ajustado para la tarea de clasificación de secuencias con dos etiquetas: 0 = REAL y 1 = FAKE.

Resuelve un problema concreto: estimar la probabilidad de que una noticia escrita en inglés o urdu sea falsa, cubriendo un hueco habitual en los detectores de desinformación, que rara vez contemplan el urdu con datos propios. La entrada en inglés se construye como título + texto del artículo truncado a 256 tokens; en urdu se usa directamente el texto del ítem. Su relevancia actual radica en que el autor publica métricas detalladas por idioma y por fuente, además de una comparación entre candidatos (XLM-R, mBERT, TF-IDF + regresión logística y un clasificador basado solo en longitud).

El autor advierte explícitamente de que el modelo proporciona una señal probabilística, no un veredicto, y que en SIFTA se combina con verificación de fuentes en vivo dentro de un motor de decisión determinista. Existe una versión posterior, `sifta-fake-news-detector-v2`, con mejor rendimiento en afirmaciones del mundo real (79,5 % frente a 62,5 % en el mismo conjunto de 200 casos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación de secuencias |
| Parametros totales | 278.045.186 (278,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) y urdu (ur) |
| Licencia | other |
| Formato de pesos | safetensors (repo de 1,1 GB, librería transformers) |
| Modelo base | FacebookAI/xlm-roberta-base |
| Pipeline | text-classification |
| Etiquetas | 0 = REAL, 1 = FAKE |
| Hardware de entrenamiento | Tesla T4, 47,6 minutos |
| Versión de software | transformers 5.9.0, torch 2.11.0+cu130, scikit-learn 1.6.1 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `xlm-roberta-base` para clasificación de secuencias con dos clases. Los hiperparámetros declarados son: `max_len` 256, 3 épocas, batch 32, learning rate 2e-5, `warmup_ratio` 0.06, `weight_decay` 0.01 y semilla 42. El autor seleccionó el checkpoint con mayor macro-F1 de validación entre tres candidatos, reservando el conjunto de test solo para la evaluación final.

Los datos de entrenamiento suman 139.365 ítems: 61.087 en inglés (ISOT y WELFake no-ISOT) y 78.278 en urdu (Ax-to-Grind y Hook & Bait). Se agruparon duplicados y casi duplicados mediante MinHash con umbral de Jaccard ≥ 0,8, de modo que ningún grupo cruza las particiones. El split es 70/15/15, estratificado por idioma × etiqueta × fuente. El conjunto de test retenido tiene 21.006 ítems. No se menciona RLHF ni DPO; es un ajuste supervisado clásico. Como innovación destacable, el autor publica una calibración por temperature scaling (T = 1,821) que reduce el error de calibración esperado de 0,0220 a 0,0116.

## Capacidades

- Clasificación binaria de noticias en inglés y urdu en las etiquetas REAL y FAKE, con puntuación de probabilidad por clase.
- Procesamiento de entradas de hasta 256 tokens; en inglés se espera el formato título + ". " + cuerpo del artículo.
- Manejo conjunto de dos idiomas con alfabetos distintos (latino y árabe-urdu) gracias al tokenizador multilingüe de XLM-R.
- Salida calibrada mediante temperature scaling, útil para umbralizar decisiones en pipelines.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión, audio ni modo de pensamiento: es exclusivamente un clasificador.
- No verifica hechos ni consulta fuentes; solo estima patrones estilísticos y lingüísticos aprendidos de los corpus de entrenamiento.

## Casos de uso

- Señal auxiliar en un pipeline de verificación de desinformación: el modelo actúa como uno de varios componentes (junto a comprobación de fuentes y evidencia) dentro de un motor de decisión determinista, tal como se concibe en SIFTA. Su salida es una probabilidad calibrada, adecuada para ponderar en lugar de decidir sola.
- Monitorización de medios en urdu: permite puntuar titulares y noticias en urdu, un idioma con menos herramientas disponibles, con 95,58 % de exactitud declarada en el split de test para ese idioma.
- Investigación académica sobre detección de misinformation bilingüe inglés-urdu: el modelo y su data card sirven como línea base reproducible con métricas por idioma y por fuente.
- Filtrado previo en sistemas de agregación de noticias: descartar o marcar candidatos con alta probabilidad de FAKE antes de la revisión humana, reduciendo el volumen que llega a los revisores.
- Análisis de corpus históricos: clasificar conjuntos de noticias estadounidenses de 2015-2018 o paquistaníes e indias de 2014-2023 para estudios de propagación de desinformación, siempre que se respete la advertencia sobre dominio temporal.
- Evaluación comparativa de modelos multilingües: sirve como referencia para comparar XLM-R frente a mBERT o enfoques clásicos (TF-IDF + regresión logística) en la misma tarea y conjunto de datos.
- Componente de alerta temprana con revisión humana obligatoria: en un panel interno, marcar ítems por encima de un umbral de probabilidad para que un editor los revise, nunca para moderación automática.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test retenido (21.006 ítems) del corpus SIFTA fake-news v2 (v1 con referencias a Reuters eliminadas). Los valores están marcados como no verificados en el model-index.

| Metrica | Valor |
|---|---|
| Accuracy | 97,26 % |
| Macro F1 | 97,24 % |
| F1 (FAKE) | 97,01 % |
| Precision / Recall (FAKE) | 97,79 % / 96,24 % |
| Precision / Recall (REAL) | 96,81 % / 98,13 % |
| ROC-AUC | 0,9960 |
| PR-AUC | 0,9958 |
| Expected calibration error | 0,0220 (0,0116 tras temperature scaling, T = 1,821) |
| Macro F1 de validación | 97,63 % |

Matriz de confusión (filas = real, columnas = predicho):

| | Pred REAL | Pred FAKE |
|---|---|---|
| REAL | 11.089 | 211 |
| FAKE | 365 | 9.341 |

Por idioma:

| Idioma | n | Accuracy | Macro F1 | Precision (FAKE) | Recall (FAKE) | ROC-AUC |
|---|---|---|---|---|---|---|
| Inglés | 9.251 | 99,39 % | 99,39 % | 99,83 % | 98,81 % | 0,9997 |
| Urdu | 11.755 | 95,58 % | 95,56 % | 96,27 % | 94,34 % | 0,9904 |

Por fuente:

| Fuente | n | Accuracy | Macro F1 |
|---|---|---|---|
| Ax-to-Grind Urdu | 1.378 | 87,95 % | 87,93 % |
| Hook and Bait Urdu | 10.377 | 96,59 % | 96,58 % |
| ISOT | 5.738 | 99,90 % | 99,89 % |
| WELFake (no-ISOT) | 3.513 | 98,58 % | 98,55 % |

Comparación de candidatos (mismos datos y split):

| Modelo | Macro F1 val | Accuracy test | Macro F1 test | ROC-AUC test | Latencia (ms, batch 1) |
|---|---|---|---|---|---|
| xlmr (seleccionado) | 0,9763 | 0,9726 | 0,9724 | 0,9960 | 15,7 |
| mbert | 0,9722 | 0,9698 | 0,9696 | 0,9953 | 14,7 |
| tfidf_lr | 0,9543 | 0,9527 | 0,9524 | 0,9900 | 2,7 |
| length_only | 0,5391 | 0,5744 | 0,5428 | 0,6016 | no disponible |

El clasificador basado solo en longitud alcanza 54,28 % de macro-F1, de modo que el margen del modelo sobre esa línea base es de +42,96 puntos. En 200 afirmaciones del mundo real, este modelo obtuvo 62,5 % de exactitud frente al 79,5 % de la versión v2.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB de pesos más activaciones; en fp16/bf16, en torno a 0,6 GB de pesos. No se han publicado mediciones oficiales de VRAM.
- GPU recomendadas: el modelo se entrenó en una Tesla T4; para inferencia es suficiente cualquier GPU con al menos 2-4 GB de VRAM libre. A100 y H100 son innecesarias salvo para procesamiento masivo por lotes.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3060, RTX 4090 y similares, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (etiqueta `text-embeddings-inference` y `endpoints_compatible` en el Hub), y en general cualquier servidor compatible con modelos de la familia transformers. No se declara soporte GGUF ni llama.cpp.
- Latencia: 15,7 ms por ítem con batch 1 en el hardware de evaluación del autor (Tesla T4). No se publica throughput agregado.
- Tamaño del repositorio: 1,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 test | ROC-AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sifta-fake-news-detector (xlmr) | 278,0 M | 256 tokens | 0,9724 | 0,9960 | other | Hugging Face |
| sifta-fake-news-detector-v2 | no disponible | no disponible | no disponible (79,5 % accuracy en 200 casos reales) | no disponible | no disponible | Hugging Face |
| mbert (candidato evaluado) | no disponible | no disponible | 0,9696 | 0,9953 | no disponible | no disponible |
| tfidf_lr (candidato evaluado) | no disponible | no disponible | 0,9524 | 0,9900 | no disponible | no disponible |

La comparación se limita a los candidatos evaluados por el propio autor en el mismo split; no se han publicado comparaciones con otros detectores de noticias falsas en inglés-urdu en la información disponible.

## Limitaciones y advertencias

- El modelo aprende estilo, no hechos: no verifica afirmaciones y puede puntuar como REAL una noticia falsa bien redactada.
- Sesgo temporal y de dominio: los datos en inglés son mayoritariamente política estadounidense de 2015-2018 y los de urdu, noticias paquistaníes e indias de 2014-2023. El rendimiento en eventos, temas y estilos nuevos será inferior al reportado.
- Firma de la fuente: al proceder las noticias falsas y reales de medios distintos, el modelo puede aprender en parte el estilo del medio. Se eliminaron las referencias a Reuters, pero pueden quedar otras firmas de medio.
- Sesgo de longitud: en inglés, las noticias reales y falsas difieren en longitud (la línea base length_only alcanza 54,28 % de macro-F1); en urdu los ítems son cortos, de longitud de titular, mientras que en inglés son artículos largos.
- Traducción automática: algunos ítems falsos en urdu son verificaciones de hechos en inglés traducidas automáticamente y no se pueden identificar individualmente.
- Sin garantía entre conjuntos de datos: las puntuaciones in-distribution sobreestiman la exactitud en el mundo real; en 200 afirmaciones reales la exactitud cae al 62,5 %.
- Licencia "other": los conjuntos de datos de entrenamiento se distribuyen para investigación y varios no declaran licencia; hay que revisar los términos de cada uno antes de cualquier uso comercial.
- Uso fuera de alcance: moderación automática, decisiones legales o disciplinarias y cualquier uso sin revisión humana.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y negativos en la clasificación; el error de calibración esperado es 0,0220 sin temperature scaling.
- La versión v2 disponible en el Hub supera a esta en casos reales; para nuevos despliegues conviene evaluar v2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zodumair/sifta-fake-news-detector
- Versión v2: https://huggingface.co/zodumair/sifta-fake-news-detector-v2
- Proyecto SIFTA: https://sifta.site
- Data card del corpus (referenciada en la model card): DATA_CARD.md dentro del repositorio del modelo
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
