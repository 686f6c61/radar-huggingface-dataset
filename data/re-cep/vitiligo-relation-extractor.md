# re-cep/vitiligo-relation-extractor

## Resumen

El modelo `vitiligo-relation-extractor` es un extractor de relaciones biomedicas desarrollado por re-cep (proyecto Vitiligo Initiative), construido sobre el encoder BiomedBERT de Microsoft y afinado para clasificar las relaciones entre entidades biomedicas dentro de las ocho categorias de BioRED. Recibe un pasaje de texto en el que ya se han anotado previamente entidades quimicas, enfermedades, genes y variantes, y puntua la relacion de cada par de entidades en una unica pasada de codificacion.

Su principal valor esta en que lee texto cientifico que PubTator 3.0 no procesa habitualmente, como cuerpos completos de articulos y resumenes fuera de PubMed. Con 113,6 millones de parametros y una arquitectura de encoder con pooling de contexto localizado al estilo ATLOP, resulta lo suficientemente ligero para ejecutarse en GPU de consumo y procesar cientos de miles de pares candidatos en textos completos.

Es relevante por su rendimiento en el conjunto de prueba de BioRED: consigue 0,730 de F1 de par y 0,602 de F1 de par junto con tipo, superando al PubMedBERT del articulo original de BioRED (0,729 y 0,589) aunque codificando cada pasaje una sola vez en lugar de codificar cada par por separado, lo que abarata enormemente el procesamiento a escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiomedBERT (encoder tipo BERT) con pooling de contexto localizado ATLOP, pooling de mencion mas cercana entre spans, embeddings de distancia entre tokens y co-frase, y enmascaramiento por tipo de entidad |
| Parametros totales | 113,6 millones (según metadatos del Hub: 113.587.954) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (hereda la de BiomedBERT base; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext`, un encoder BERT entrenado sobre resumenes y texto completo de PubMed. Sobre ese encoder se anaden componentes de clasificacion de pares: pooling de contexto localizado ATLOP con atencion conjunta entre pares, pooling entre spans basado en la mencion mas cercana, embeddings de distancia de tokens y de co-frase, y enmascaramiento por tipo de entidad (Chemical, Disease, Gene, Variant). Cada pasaje se codifica una sola vez y todos los pares de entidades se puntuan a partir de esa unica pasada, lo que reduce el coste computacional frente a enfoques que codifican cada par por separado.

El entrenamiento se realizo en dos fases: primero una fase "silver" con las relaciones de PubTator 3.0 en 11.106 resumenes del corpus de Vitiligo Initiative, excluyendo cualquier resumen de BioRED y un conjunto fijo de retencion de uno de cada veinte; despues una fase "gold" sobre los 400 resumenes de entrenamiento de BioRED, partiendo del modelo silver. La epoca elegida (la 5 de 10) y el umbral de decision (`bias = 0.4`) se seleccionaron sobre el split de desarrollo de BioRED, donde se obtuvo un F1 de 0,603. No se documenta el uso de RLHF ni de tecnicas de alineacion similares.

## Capacidades

- Extraccion de relaciones biomedicas entre pares de entidades ya anotadas, clasificandolas en las ocho etiquetas de BioRED: Association, Positive_Correlation, Negative_Correlation, Bind, Cotreatment, Comparison, Drug_Interaction y Conversion, ademas de la opcion "ninguna".
- Trabajo con entidades de cuatro tipos: Chemical, Disease, Gene y Variant.
- Procesamiento de texto completo de articulos y de resumenes fuera de PubMed, ambitos en los que PubTator 3.0 no suele operar.
- Puntuacion de forma masiva de pares candidatos con una unica codificacion por pasaje (se citan 821.413 pares candidatos procesados en textos completos).
- Capacidad de comparar su salida con la de PubTator 3.0; la model card reporta una concordancia de 0,748 (F1 de par) y 0,645 (F1 de par con tipo) sobre 591 resumenes de vitiligo retenidos.
- Modelo solo en ingles y sin capacidad de generar texto libre: clasifica relaciones, no resuelve deteccion de entidades.

## Casos de uso

- Construccion de grafos de conocimiento biomedico: el modelo convierte cada relacion extraida en una arista del grafo conservando la frase de origen, de modo que las relaciones de menor confianza pueden rastrearse y verificarse manualmente.
- Revisión sistematica asistida de literatura sobre vitiligo: permite procesar grandes volumenes de resumenes fuera de PubMed y cuerpos completos de articulos que PubTator 3.0 no cubre, filtrando por probabilidad de relacion.
- Enriquecimiento de bases de datos de interacciones farmaco-enfermedad: clasifica pares Chemical-Disease en Drug_Interaction, Cotreatment o Comparison para priorizar candidatos terapéuticos antes de la validación manual.
- Detección de asociaciones geneticas y variantes: con entidades del tipo Gene y Variant, identifica relaciones de asociacion, correlacion positiva o negativa y union en articulos de genetica de enfermedades autoinmunes.
- Tuberia de preanotacion para curadores humanos: generando candidatos con umbral de probabilidad alto (0,8 o mas en la practica del proyecto), reduce el trabajo de lectura al filtrar las relaciones mas plausibles y descartar tablas, leyendas de figuras y listas de farmacos.
- Analisis comparativo frente a PubTator 3.0: dado que no requiere que el texto este en PubMed y procesa pasajes completos, sirve para detectar relaciones ausentes en las anotaciones automaticas estandar y auditar discrepancias.
- Estudio de cohortes o epidemiologia basada en literatura: permite construir evidencia textual citable sobre un termino concreto (por ejemplo, vitiligo) filtrando relaciones con el prefijo "treats" solo cuando la enfermedad implicada es el vitiligo.

## Benchmarks y rendimiento

Los resultados publicados en la model card sobre el split de prueba de BioRED (100 resumenes anotados por expertos), micro-promediados, son los siguientes:

| Benchmark | F1 de par | F1 de par + tipo |
|---|---|---|
| Concurso con BioRED test (100 resumenes) | 0,730 | 0,602 |
| Concordancia con PubTator 3.0 (591 resumenes de vitiligo retenidos) | 0,748 | 0,645 |

Precision y recall en BioRED test: par + tipo tiene precision 0,624 y recall 0,580; solo par tiene precision 0,758 y recall 0,704.

Comparativa de configuraciones de entrenamiento reportada en la model card:

| Entrenamiento | Dev F1 | Test par F1 | Test par + tipo F1 |
|---|---|---|---|
| DeBERTa-v3-base sobre BioRED | 0,475 | 0,645 | 0,451 |
| BiomedBERT sobre BioRED | 0,499 | 0,642 | 0,459 |
| BiomedBERT sobre PubTator silver | 0,510 | 0,635 | 0,537 |
| BiomedBERT sin context pooling, silver y luego BioRED | 0,554 | 0,687 | 0,540 |
| BiomedBERT + ATLOP + Span, silver y luego BioRED (este modelo) | 0,603 | 0,730 | 0,602 |

Se cita tambien que el PubMedBERT del articulo de BioRED alcanza 0,729 y 0,589, por lo que este modelo supera ambos valores (0,730 y 0,602) codificando cada pasaje una sola vez.

## Requisitos de hardware

- VRAM estimada: con 113,6 millones de parametros, la inferencia en fp32 ronda los 0,45 GB de pesos; en fp16/bf16 en torno a 0,23 GB, y en cuantizacion int8 aproximadamente 0,12 GB. Añadir memoria para activaciones segun la longitud de secuencia y el numero de pares de entidades.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo es viable en cualquier GPU moderna; una RTX 4090 o incluso GPUs de gama media ofrecen margen de sobra.
- GPU de consumo: si, cabe en cualquier GPU de consumo con 4 GB o mas de VRAM, y probablemente incluso en CPU para lotes pequeños.
- Opciones de despliegue: la model card indica que el modelo se ejecuta mediante el codigo propio del proyecto (`vitiligo.relations.train.load`), no mediante una clase estandar de transformers. No se documentan otros backends (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles de forma oficial. El articulo menciona que procesar 821.413 pares candidatos en textos completos es practico gracias a la codificacion unica por pasaje, pero no se dan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en BioRED test (par / par + tipo) |
|---|---|---|---|---|
| vitiligo-relation-extractor (este modelo) | 113,6 M | no disponible | Apache-2.0 | 0,730 / 0,602 |
| PubMedBERT del articulo BioRED (por pares) | similar (no disponible) | no disponible | MIT (base) | 0,729 / 0,589 |
| DeBERTa-v3-base afinado sobre BioRED | no disponible | no disponible | MIT | 0,645 / 0,451 |
| BiomedBERT afinado sobre BioRED | 113 M aprox. | no disponible | MIT | 0,642 / 0,459 |

El modelo destaca por el empleo de pooling de contexto ATLOP, entrenamiento en dos fases (silver de PubTator y gold de BioRED) y procesamiento eficiente en una unica pasada por pasaje. Los modelos DeBERTa y BiomedBERT afinados directamente sobre BioRED se incluyen solo a efectos comparativos segun la model card; no se han identificado otros modelos publicados de extraccion de relaciones especificamente orientados a vitiligo en la informacion disponible.

## Limitaciones y advertencias

- Aproximadamente una de cada cuatro relaciones que carga en la practica es incorrecta; la model card recomienda leer cada relacion junto a la frase de la que procede.
- Las filas de tablas, los pies de figura y las listas de farmacos son fuentes frecuentes de error.
- Los datos silver proceden de la literatura de una unica enfermedad (vitiligo); la precision en otros dominios no esta probada mas alla de BioRED.
- No detecta entidades por si mismo: requiere una anotacion previa, por ejemplo con PubTator 3.0.
- No es apto para decisiones clinicas ni para cualquier uso en el que una relacion no verificada se tome como hecho.
- Solo funciona en ingles.
- El modelo se ejecuta a traves del codigo del proyecto, no de una pipeline estandar de transformers, lo que anade una dependencia de instalacion.
- El umbral de decision (0,4) y otros filtros (exclusion de tablas y figuras, rechazo de co-administracion, "treats" solo cuando la enfermedad es vitiligo) fueron ajustados en el contexto del proyecto y conviene revisarlos en otros usos.
- Aunque la licencia Apache-2.0 es permisiva, el modelo se afino sobre BioRED (distribuido por NCBI como de libre acceso) y sobre anotaciones de PubTator 3.0 (obra del Gobierno de EE. UU.); conviene revisar las condiciones de uso de esas fuentes en despliegues comerciales.

## Enlaces

- Hugging Face: https://huggingface.co/re-cep/vitiligo-relation-extractor
- Modelo base BiomedBERT: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
- Repositorio del proyecto Vitiligo Initiative: https://github.com/recepsirin/vitiligo-initiative
- Codigo de relaciones: https://github.com/recepsirin/vitiligo-initiative/tree/master/src/vitiligo/relations
- Publicacion Zenodo del proyecto (DOI): https://doi.org/10.5281/zenodo.25637393
- Publicacion Zenodo del proyecto (DOI de concepto): https://doi.org/10.5281/zenodo.25288392
- Articulo de BioRED: Luo L, Lai PT, Wei CH, Arighi CN, Lu Z. BioRED: a rich biomedical relation extraction dataset. *Briefings in Bioinformatics* 2022;23(5):bbac282.
- Referencia adicional en la model card: Gu Y, Tinn R, Cheng H, et al. Domain-specific language model (referencia truncada en la informacion disponible).
