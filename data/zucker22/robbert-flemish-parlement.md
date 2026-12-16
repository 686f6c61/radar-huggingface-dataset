# Zucker22/robbert-flemish-parlement

## Resumen

`Zucker22/robbert-flemish-parlement` es un modelo de reconocimiento de entidades nombradas (NER) obtenido por ajuste fino de `DTAI-KULeuven/robbert-2023-dutch-base` sobre transcripciones literales de ASR de una sesión del Parlamento flamenco. Lo desarrollan Botond Süle, Jef Creylman y Vincent Schoofs, y resuelve la extracción de entidades en neerlandés hablado de Flandes, un dominio con ruido de reconocimiento automático de voz y con registro oral (spreektaal) que los modelos NER genéricos en neerlandés estándar no cubren bien.

El modelo es un RobBERT (arquitectura RoBERTa) de 123.858.441 parámetros con clasificación por token sobre cuatro etiquetas: PER (persona), LOC (locación), ORG (organización) y DATE (fecha). Se publica con licencia MIT, en safetensors, y está disponible vía `transformers` con el pipeline `token-classification`. Su relevancia es acotada pero clara: es un caso de ajuste fino muy pequeño (~10.700 tokens anotados, 209 entidades) que consigue F1 global de 0,750 en validación cruzada, por delante de XLM-R base y robBERT-v2 NER, aunque con intervalos de confianza solapados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RobBERT (RoBERTa, transformer encoder) para clasificación por token |
| Parametros totales | 123.858.441 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (herencia de RobBERT-2023) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | neerlandes / flamenco (nl) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER) |
| Etiquetas | PER, LOC, ORG, DATE |
| Modelo base | DTAI-KULeuven/robbert-2023-dutch-base |
| Tamano del repo | 0,5 GB |
| Libreria | transformers |
| Descargas / likes | 67 / 0 |

## Arquitectura y entrenamiento

El modelo parte de `DTAI-KULeuven/robbert-2023-dutch-base`, un encoder RoBERTa preentrenado en neerlandés, y se ajusta para clasificación por token con cuatro tipos de entidad. No hay innovaciones arquitectónicas propias: es un ajuste fino estándar de NER sobre un encoder preentrenado.

Los datos de entrenamiento proceden de una única sesión de tarde del Parlamento flamenco (10 de noviembre de 2026), transcrita literalmente por ASR, con 317 líneas anotadas, aproximadamente 10.700 tokens y 209 entidades (59 PER, 63 LOC, 85 ORG, 2 DATE). Las entidades se anotan en línea con el formato `[texto]ETIQUETA`. Los hiperparámetros se seleccionaron sobre un fold de validación independiente (fold 0: 80 líneas, 46 entidades) con una rejilla de learning rate en {1e-4, 5e-4, 1e-3, 5e-3} y épocas en {30, 40, 50}; la configuración elegida fue learning rate 1e-4 y 40 épocas (F1 de validación 0,761), ya que los learning rates iguales o superiores a 5e-4 divergían. Se usó batch size 16, weight decay 0,01, warmup lineal sobre el 10 % inicial de los pasos y precisión fp16. No se menciona RLHF, DPO ni datos adicionales fuera de ese corpus.

## Capacidades

- Reconocimiento de entidades nombradas en neerlandés y flamenco hablado: PER, LOC, ORG y DATE.
- Funciona sobre transcripciones ASR con errores de reconocimiento de voz, que es el dominio para el que fue entrenado.
- Integración directa con el pipeline `token-classification` de `transformers`, con `aggregation_strategy="max"` para agrupar subtokens.
- No es un modelo generativo: no produce texto, no razona de forma multi-paso, no hace tool calling ni function calling.
- No tiene modo de pensamiento (thinking), visión, audio ni capacidades multimodales.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe: no disponible; el autor indica explícitamente que no se ha probado en otros idiomas.

## Casos de uso

- Extracción de nombres de diputados y cargos en actas del Parlamento flamenco: el modelo marca entidades PER sobre transcripciones ASR de sesiones, lo que permite construir índices de intervenciones por orador sin anotación manual.
- Indexación de organizaciones citadas en debates: con la etiqueta ORG se pueden enlazar partidos, administraciones y entidades públicas mencionadas en el hemiciclo para búsqueda y análisis de discurso.
- Análisis de menciones geográficas en discurso político: la etiqueta LOC permite agregar menciones a municipios, provincias y regiones en corpus parlamentarios.
- Enriquecimiento de archivos de subtítulos o transcripciones de plenos: el modelo se aplica directamente sobre el texto ASR para añadir capas de metadatos antes de publicar el archivo.
- Monitorización de medios y redes sobre política flamenca: al tolerar errores de ASR y registro oral, sirve para procesar transcripciones automáticas de declaraciones y entrevistas.
- Pipeline de búsqueda semántica sobre corpus parlamentarios: las entidades extraídas alimentan filtros estructurados (por persona, organización o lugar) en un sistema de recuperación documental.
- Prototipado de NER para neerlandés hablado en investigación lingüística: con 0,5 GB de repo y licencia MIT, es adecuado para experimentos académicos de bajo coste computacional.

## Benchmarks y rendimiento

Resultados de validación cruzada publicados en la model card:

| Rank | Modelo | F1 | Intervalo 95 % | F1 PER | F1 LOC | F1 ORG |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | Este modelo | 0,750 | 0,671 – 0,822 | 0,848 | 0,765 | 0,681 |
| 2 | XLM-R base, CoNLL-2002 NL | 0,725 | 0,658 – 0,793 | 0,795 | 0,833 | 0,536 |
| 3 | XLM-R base, NER-HRL (10 idiomas) | 0,719 | 0,657 – 0,782 | 0,805 | 0,820 | 0,516 |
| 4 | robBERT-v2 NER, pdelobelle | 0,715 | 0,645 – 0,780 | 0,805 | 0,833 | 0,495 |
| 5 | spaCy nl_core_news_lg | 0,621 | 0,540 – 0,698 | 0,676 | 0,810 | 0,375 |
| 6 | GLiNER multi v2.1 (zero-shot) | 0,405 | 0,341 – 0,466 | 0,178 | 0,775 | 0,435 |

No hay resultados para DATE porque el conjunto solo contiene 2 instancias. La model card señala que la ventaja sobre los dos modelos XLM-R es estadísticamente limitada, dado el solapamiento de los intervalos de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 123,8 M de parámetros en fp16 el peso ocupa aproximadamente 0,25 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en tarjetas de gama baja como GTX 1650, RTX 3050 o superiores.
- Opciones de despliegue: `transformers` con `AutoModelForTokenClassification` y `pipeline`; también es compatible con endpoints de Hugging Face (tag `endpoints_compatible`). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (este dominio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robbert-flemish-parlement | 123,8 M | no disponible | 0,750 | MIT | Hugging Face |
| XLM-R base, CoNLL-2002 NL | no disponible | no disponible | 0,725 | no disponible | Hugging Face |
| robBERT-v2 NER (pdelobelle) | no disponible | no disponible | 0,715 | no disponible | Hugging Face |
| spaCy nl_core_news_lg | no disponible | no disponible | 0,621 | no disponible | spaCy |

La comparativa se limita a los modelos evaluados en la propia model card; no se dispone de datos adicionales de parámetros, contexto ni licencia para los alternativas.

## Limitaciones y advertencias

- El ajuste se hizo con solo 209 entidades anotadas; el autor recomienda más anotaciones para mejorar resultados.
- La etiqueta DATE tiene únicamente 2 instancias en el conjunto de entrenamiento, por lo que el modelo no aprende a reconocer fechas en contexto de habla flamenca; la model card desaconseja usarlo para anotar DATE.
- No se ha probado en otros idiomas distintos del neerlandés/flamenco; no hay garantía de funcionamiento fuera de ese ámbito.
- El dominio de entrenamiento es una única sesión parlamentaria con errores de ASR; el rendimiento fuera de ese registro y de ese tipo de transcripción no está validado.
- Riesgo de alucinación en el sentido de falsos positivos o entidades mal tipificadas: no se reportan métricas de precisión y recall separadas ni análisis de errores.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: MIT permite uso comercial con atribución; no se indican restricciones adicionales.
- Caveat para producción: los intervalos de confianza del F1 (0,671 – 0,822) son amplios y se solapan con los de XLM-R base, por lo que la superioridad frente a alternativas no es concluyente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zucker22/robbert-flemish-parlement
- Dataset de entrenamiento: https://huggingface.co/datasets/Zucker22/vergaderingen-vlaams-parlement-2026
- Demo (Space): https://huggingface.co/spaces/Zucker22/robbert-flemish-parlement-demo
- Modelo base: https://huggingface.co/DTAI-KULeuven/robbert-2023-dutch-base
