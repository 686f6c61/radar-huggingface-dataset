# Zucker22/robbert-flemish-parlement

## Resumen

robbert-flemish-parlement es un modelo de clasificación de tokens (reconocimiento de entidades nombradas, NER) afinado a partir de DTAI-KULeuven/robbert-2023-dutch-base, un transformer de tipo RoBERTa entrenado en neerlandés. Lo desarrollan Botond Süle, Jef Creylman y Vincent Schoofs para detectar entidades de tipo persona (PER), localización (LOC), organización (ORG) y fecha (DATE) en transcripciones automáticas (ASR) de reuniones del Parlamento flamenco.

El interés del modelo radica en su dominio de especialización: no trabaja sobre texto escrito cuidado, sino sobre habla transcrita con errores de reconocimiento, coloquialismos y ruido propio del lenguaje oral flamenco. Con 123,8 millones de parámetros y una licencia MIT, es un modelo ligero que puede ejecutarse en CPU o en GPU de consumo.

En la evaluación por validación cruzada publicada por los autores alcanza un F1 global de 0,750, por delante de XLM-R base afinado con CoNLL-2002 NL (0,725), XLM-R con NER-HRL (0,719), robBERT-v2 NER (0,715), spaCy nl_core_news_lg (0,621) y GLiNER multi v2.1 en modo zero-shot (0,405). La ventaja es modesta y el conjunto de entrenamiento es muy pequeño, por lo que debe interpretarse como un punto de partida más que como un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (RobBERT, transformer encoder) para clasificación de tokens |
| Parametros totales | 123.858.441 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base RobBERT emplea 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | neerlandés y flamenco (nl) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de RobBERT-2023, un encoder de la familia RoBERTa preentrenado en neerlandés por KU Leuven (DTAI). Sobre esa base se añade una cabeza de clasificación de tokens para etiquetado BIO de entidades PER, LOC, ORG y DATE. No hay decodificación generativa ni mecanismos de atención lineal: es un modelo discriminativo puro de etiquetado secuencial.

El entrenamiento se realizó sobre una única sesión de tarde del Parlamento flamenco del 10 de noviembre de 2026, transcrita literalmente por ASR: 317 líneas anotadas, aproximadamente 10.700 tokens y 209 entidades (59 PER, 63 LOC, 85 ORG y solo 2 DATE). Los hiperparámetros se seleccionaron mediante búsqueda en cuadrícula sobre un fold de validación separado (fold 0: 80 líneas, 46 entidades), con learning rate en {1e-4, 5e-4, 1e-3, 5e-3} y épocas en {30, 40, 50}. La configuración elegida fue learning rate 1e-4 y 40 épocas (F1 de validación 0,761); las tasas de 5e-4 o superiores divergieron. Se usó batch size 16, weight decay 0,01, warmup lineal sobre el 10 % inicial de los pasos y precisión fp16. No se documenta RLHF, DPO ni aumento de datos.

## Capacidades

- Reconocimiento de entidades nombradas en neerlandés y flamenco oral transcrito, con cuatro etiquetas: PER, LOC, ORG y DATE.
- Etiquetado a nivel de token con agregación de subtokens (estrategia `max` en el pipeline de transformers).
- Robusto ante errores típicos de ASR y lenguaje coloquial, al haberse entrenado sobre transcripciones literales con ruido.
- Integración directa con la librería transformers mediante `AutoModelForTokenClassification` y `pipeline("token-classification")`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al neerlandés; no se ha probado en otras lenguas.

## Casos de uso

- Anonimización de transcripciones parlamentarias: detectar PER y LOC para enmascarar nombres antes de publicar actas o difundir audios, reduciendo el riesgo de exposición de datos personales.
- Extracción de entidades para índices de búsqueda: enriquecer un archivo documental de sesiones con metadatos de personas, organizaciones y lugares que permitan búsquedas facetadas.
- Seguimiento de intervenciones: identificar qué diputados (PER) y qué grupos parlamentarios (ORG) aparecen en cada fragmento para construir estadísticas de participación.
- Análisis de discurso político: medir menciones a instituciones (ORG) y territorios (LOC) a lo largo de una legislatura y correlacionarlas con temas de debate.
- Enriquecimiento de subtítulos o transcripciones en directo: etiquetar entidades sobre la salida de un sistema ASR para resaltar nombres propios en interfaces de accesibilidad.
- Preprocesado para pipelines de resumen o QA sobre actas: usar las entidades detectadas como señales para resolver correferencias o para construir preguntas dirigidas a un modelo generativo posterior.
- Investigación lingüística sobre flamenco oral: analizar la distribución de entidades en habla espontánea y comparar con registros escritos.

## Benchmarks y rendimiento

Resultados de validación cruzada publicados en la model card (F1 global con intervalo de confianza al 95 % y F1 por tipo de entidad):

| Rank | Modelo | F1 | IC 95 % | F1 PER | F1 LOC | F1 ORG |
|---|---|---|---|---|---|---|
| 1 | Este modelo | 0,750 | 0,671 – 0,822 | 0,848 | 0,765 | 0,681 |
| 2 | XLM-R base, CoNLL-2002 NL | 0,725 | 0,658 – 0,793 | 0,795 | 0,833 | 0,536 |
| 3 | XLM-R base, NER-HRL (10 idiomas) | 0,719 | 0,657 – 0,782 | 0,805 | 0,820 | 0,516 |
| 4 | robBERT-v2 NER, pdelobelle | 0,715 | 0,645 – 0,780 | 0,805 | 0,833 | 0,495 |
| 5 | spaCy nl_core_news_lg | 0,621 | 0,540 – 0,698 | 0,676 | 0,810 | 0,375 |
| 6 | GLiNER multi v2.1 (zero-shot) | 0,405 | 0,341 – 0,466 | 0,178 | 0,775 | 0,435 |

No se publican resultados para DATE (solo 2 instancias en el conjunto de datos) ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos; en fp16, unos 0,25 GB. Con overhead de activaciones, menos de 2 GB en la mayoría de configuraciones.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU con latencias aceptables para lotes pequeños.
- GPU recomendadas para producción de alto volumen: A10, L4, A100 o H100, aunque el modelo es lo bastante pequeño como para que una T4 sea suficiente.
- Despliegue: transformers con `pipeline`, vLLM no aplica (modelo discriminativo), TGI no soportado de forma nativa para token classification, ONNX Runtime o TorchScript para optimización, y servidores ligeros tipo FastAPI o BentoML.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 (este dominio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robbert-flemish-parlement | 123,8 M | no disponible | 0,750 | MIT | Hugging Face |
| XLM-R base (CoNLL-2002 NL) | ~278 M | 512 tokens | 0,725 | MIT | Hugging Face |
| robBERT-v2 NER (pdelobelle) | ~117 M | 512 tokens | 0,715 | MIT | Hugging Face |
| spaCy nl_core_news_lg | no disponible | no disponible | 0,621 | MIT | spaCy |
| GLiNER multi v2.1 (zero-shot) | no disponible | no disponible | 0,405 | no disponible | Hugging Face |

La comparación se limita al dominio de validación cruzada del propio autor; los intervalos de confianza se solapan ampliamente entre los tres primeros puestos, por lo que la ventaja no es estadísticamente concluyente.

## Limitaciones y advertencias

- El conjunto de entrenamiento es muy reducido: 317 líneas, unos 10.700 tokens y 209 entidades de una sola sesión parlamentaria. La generalización a otras sesiones, oradores o cámaras no está demostrada.
- La etiqueta DATE apenas tiene 2 ejemplos, por lo que el modelo no aprende a reconocer fechas en contexto de habla flamenca; los autores recomiendan no usarla.
- El modelo se entrenó sobre transcripciones ASR con errores; puede fallar ante texto escrito formal o ante otras variedades del neerlandés.
- No se ha evaluado en otras lenguas; la model card advierte explícitamente que no hay garantía de funcionamiento fuera del neerlandés y el flamenco.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la detección de entidades, especialmente en ORG (F1 0,681, el más bajo de los tres tipos evaluados).
- La licencia MIT permite uso comercial, pero la procedencia de los datos de entrenamiento (transcripciones parlamentarias) debería revisarse para cumplimiento normativo en despliegues reales.
- El sesgo hacia el dominio parlamentario flamenco puede infrarepresentar entidades de otros ámbitos (empresas, organismos internacionales, nombres no neerlandeses).
- No se documentan sesgos demográficos ni evaluaciones de equidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zucker22/robbert-flemish-parlement
- Dataset de entrenamiento: https://huggingface.co/datasets/Zucker22/vergaderingen-vlaams-parlement-2026
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Zucker22/robbert-flemish-parlement-demo
- Modelo base: https://huggingface.co/DTAI-KULeuven/robbert-2023-dutch-base
