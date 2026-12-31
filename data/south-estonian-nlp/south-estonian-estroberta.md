# south-estonian-nlp/south-estonian-estroberta

## Resumen

South Estonian EstRoBERTa (v2) es un modelo de lenguaje encoder-only basado en la arquitectura RoBERTa, desarrollado por el grupo south-estonian-nlp y derivado del modelo base tartuNLP/EstRoBERTa. Su proposito es cubrir tareas de procesamiento del lenguaje natural para las variedades del estonio meridional: Võro, Seto y Mulgi, idiomas de bajos recursos que no disponen de herramientas NLP robustas en los ecosistemas habituales.

El modelo combina una unica pasada de codificacion con cabeceras multi-tarea (etiquetado POS universal, rasgos morfologicos, lematizacion condicionada al idioma, analisis de dependencias y reconocimiento de entidades nombradas) y nueve adaptadores LoRA de rango 16 intercambiables que cubren tareas especificas como desambiguacion de sentido, correccion ortografica, analisis de sentimiento, extraccion temporal, enlazado de entidades, question answering, clasificacion de topicos, evaluacion de calidad textual y segmentacion de compuestos.

Es relevante porque demuestra que un modelo de 272 MB con licencia Apache-2.0 puede ofrecer un conjunto amplio de herramientas linguisticas para lenguas minoritarias sin interferencia entre tareas, gracias al diseno de adaptadores LoRA separados sobre una base compartida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only tipo RoBERTa (base: tartuNLP/EstRoBERTa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | vro (Võro), et (estonio); cubre tambien Seto y Mulgi como variedades del estonio meridional |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 272 MB) |

## Arquitectura y entrenamiento

El modelo parte de tartuNLP/EstRoBERTa, un encoder Transformer tipo RoBERTa preentrenado para estonio. Sobre esa base se anaden cabeceras multi-tarea que se ejecutan en una unica pasada hacia adelante y nueve adaptadores LoRA de rango 16 que se pueden intercambiar sin interferencia entre tareas. El entrenamiento se realizo exclusivamente sobre las particiones `open` (Apache-2.0 o no-NC) del corpus `silver-patched-v2`, con particiones de documentos canonicas libres de fuga de datos, verificacion morfologica con GiellaLT v3.8.1 y datos humanos de POS y rasgos del Murdekorpus.

Las innovaciones tecnicas destacables incluyen: el diseno de adaptadores LoRA independientes para evitar el olvido catastrofico entre tareas, la verificacion morfologica automatica con GiellaLT para generar etiquetas plateadas de calidad, y la inclusion de un separador de compuestos neuronal basado en CNN de caracteres para palabras fuera de vocabulario (OOV), util en lenguas aglutinantes como el estonio meridional.

## Capacidades

- Etiquetado POS universal (UPOS), rasgos morfologicos y lematizacion condicionada al idioma en una sola pasada.
- Analisis de dependencias sintacticas (UAS/LAS).
- Reconocimiento de entidades nombradas (PER, LOC, ORG, MISC).
- Desambiguacion de sentido de palabra (WSD) mediante ranking de glosas de LE-WordNet estonio.
- Deteccion contextual de errores ortograficos y ranking de candidatos de GiellaLT.
- Analisis de sentimiento: polaridad (4 clases), intensidad (0..1) y emociones multi-etiqueta Plutchik-8.
- Extraccion de expresiones temporales en formato BIO (DATE, TIME, DURATION, SET).
- Enlazado de entidades a Wikidata (desambiguacion de QIDs candidatos).
- Question answering extractivo con deteccion de preguntas sin respuesta, y NLI con debiasing.
- Clasificacion de topicos en 12 clases y extraccion de frases clave (BIO).
- Evaluacion de calidad textual (puntuacion 1..5, `keep_for_training`, `needs_normalization`).
- Segmentacion de compuestos neuronales para palabras OOV.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo encoder-only, no generativo).

## Casos de uso

- Anotacion linguistica de corpus para lenguas minoritarias: el modelo etiqueta POS, rasgos morfologicos, lemas y dependencias en una sola pasada, lo que permite procesar grandes volumenes de texto en Võro, Seto y Mulgi con precision superior al 96% en UPOS sobre datos humanos.
- Correccion ortografica asistida: el adaptador `spelling` detecta errores contextuales y propone candidatos de GiellaLT, util en editores de texto o pipelines de normalizacion de corpus.
- Analisis de sentimiento en redes sociales o encuestas: el adaptador `sentiment` combina polaridad de 4 clases (90,33% de precision), intensidad continua y emociones Plutchik-8, adecuado para monitorizacion de opinion en comunidades de habla võro.
- Extraccion de informacion temporal de documentos historicos o noticias: el adaptador `temporal` identifica fechas, duraciones y conjuntos temporales (F1 de span 79,40%), aplicable a archivado y busqueda cronologica.
- Question answering sobre documentos locales: el adaptador `qa_nli` responde preguntas extractivas con deteccion de preguntas sin respuesta (95,20% de precision en esa deteccion), util en asistentes de consulta sobre normativa o documentacion en estonio meridional.
- Enlazado de entidades a Wikidata: el adaptador `entity_link` alcanza un 98,10% de Top-1 en QIDs, adecuado para enriquecer bases de conocimiento con menciones en lenguas minoritarias.
- Filtrado de calidad para entrenamiento: el adaptador `quality` clasifica textos con `keep_for_training` (91,42%) y detecta necesidad de normalizacion, util para curar datasets antes de entrenar otros modelos.
- Segmentacion de compuestos en busqueda y recuperacion: el adaptador `compound_split` (F1 97,01%) permite indexar y buscar palabras compuestas OOV en motores de busqueda para lenguas aglutinantes.

## Benchmarks y rendimiento

Resultados en particiones de test held-out de `silver-patched-v2`:

| Metrica | Võro | Seto | Mulgi | Tartu (humano) |
|---|---:|---:|---:|---:|
| Human Murdekorpus UPOS | 96,96% | 96,15% | 96,56% | 97,55% |
| Human Murdekorpus Case | 94,23% | 95,38% | 94,11% | 93,51% |
| Silver v2 UPOS | 93,43% | 92,30% | 92,72% | — |
| Rasgos morfologicos | 88,15% | 85,88% | 86,96% | — |
| Lemma (exacto / laxo) | 92,66% / 94,58% | 90,57% / 91,86% | 91,61% / 92,18% | — |
| Dependency UAS / LAS | 83,04% / 75,79% | 80,14% / 72,11% | 84,81% / 77,38% | — |
| NER span F1 | 84,43% | 86,99% | 85,06% | — |

Adaptadores LoRA:

| Adaptador | Metricas de test |
|---|---|
| `sense` (WSD) | 80,20% global (80,43% texto corrido, 64,29% ejemplos de diccionario) |
| `spelling` | Võro P 82,0% / R 70,3% / fix 48,6%; Seto fix 49,5%; Mulgi P 71,4% / R 76,9% / fix 42,3% |
| `sentiment` | Polaridad 90,33%, intensidad MAE 0,0815, emociones F1 66,56% |
| `temporal` | Span F1 79,40% (P 78,28% / R 80,56%) |
| `entity_link` | Top-1 Wikidata QID 98,10% |
| `qa_nli` | QA token F1 71,29%, precision en no respondibles 95,20%, NLI debiased 77,00% |
| `topic_kw` | Topico 12 clases 66,08%, keyphrase span F1 29,54% |
| `quality` | `keep_for_training` 91,42%, MAE calidad 0,531, `needs_normalization` 69,00% |
| `compound_split` | F1 97,01% (P 98,22% / R 95,84%, corte exacto 83,57%) |

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 272 MB en safetensors; la inferencia en fp32 requiere aproximadamente 1-2 GB de VRAM, y en fp16 alrededor de 0,5-1 GB. No se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: el modelo se usa mediante la libreria `south_estonian_nltk` (clase `NeuralTagger.from_hub()`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un encoder-only, las herramientas de generacion no aplican directamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| South Estonian EstRoBERTa (v2) | no disponible (272 MB pesos) | no disponible | Multi-tarea NLP para Võro, Seto, Mulgi | Apache-2.0 | Hugging Face |
| tartuNLP/EstRoBERTa (base) | no disponible | no disponible | Representaciones para estonio estandar | no disponible | Hugging Face |
| Modelos multilingues tipo XLM-R | ~278M (base) | 512 tokens | Generico multilingue, sin cobertura especifica de Võro/Seto/Mulgi | MIT (segun version) | Hugging Face |

La ventaja diferencial del modelo es la cobertura especifica de variedades del estonio meridional con cabeceras y adaptadores entrenados para tareas concretas, algo que los modelos multilingues genericos no ofrecen con la misma precision. No se dispone de comparativas directas publicadas con otros modelos para estas variedades.

## Limitaciones y advertencias

- Modelo encoder-only: no genera texto libre ni soporta razonamiento generativo ni agentes multi-paso.
- Entrenado sobre datos plateados (`silver-patched-v2`) ademas de datos humanos limitados (Murdekorpus); el rendimiento en dominios fuera de la distribucion de entrenamiento puede degradarse.
- El adaptador `topic_kw` muestra un rendimiento modesto (66,08% en topicos, 29,54% F1 en frases clave), por lo que no es fiable para extraccion de palabras clave en produccion sin revision.
- El adaptador `spelling` tiene tasas de correccion (fix) inferiores al 50% en las tres variedades, lo que limita su uso como corrector automatico sin supervision humana.
- La desambiguacion de sentido en ejemplos de diccionario cae al 64,29%, frente al 80,43% en texto corrido.
- No se especifica la longitud de contexto soportada; conviene asumir la del modelo base EstRoBERTa (no disponible en la informacion proporcionada).
- Licencia Apache-2.0 permite uso comercial, pero el modelo se entreno solo con particiones `open`; verificar que los datos de entrada del usuario cumplen con las condiciones de uso previstas.
- Riesgo de sesgos: no se documentan analisis de sesgo; al tratarse de un modelo para lenguas minoritarias con corpus limitados, la cobertura dialectal puede ser desigual entre Võro, Seto y Mulgi.
- Riesgo de alucinacion: al ser un modelo extractivo y de clasificacion, el riesgo se manifiesta como etiquetas incorrectas o respuestas QA erroneas, no como texto inventado.

## Enlaces

- Hugging Face: https://huggingface.co/south-estonian-nlp/south-estonian-estroberta
- Modelo base: https://huggingface.co/tartuNLP/EstRoBERTa
- Libreria de uso: paquete `south_estonian_nltk` (referenciado en la model card; no se proporciona URL directa)
- GiellaLT (herramientas morfologicas): no se proporciona URL en la informacion disponible
- LE-WordNet estonio: no se proporciona URL en la informacion disponible
- Murdekorpus: no se proporciona URL en la informacion disponible
