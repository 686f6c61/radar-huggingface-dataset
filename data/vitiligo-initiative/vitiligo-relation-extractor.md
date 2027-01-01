# vitiligo-initiative/vitiligo-relation-extractor

## Resumen

Vitiligo Relation Extractor es un modelo de extraccion de relaciones biomedicas desarrollado por Vitiligo Initiative, una plataforma de investigacion abierta y sin animo de lucro. Se trata de un ajuste fino de BiomedBERT (base, uncased, entrenado sobre resumenes y texto completo de PubMed) que clasifica la relacion existente entre cada par de entidades biomedicas previamente anotadas (farmaco, enfermedad, gen y variante) en uno de los ocho tipos de relacion de BioRED, o en ninguna.

El modelo resuelve un problema concreto: leer relaciones en textos que PubTator 3.0 no procesa, como el cuerpo completo de articulos y resumenes fuera de PubMed. Para ello codifica cada pasaje una sola vez y puntua todos los pares de entidades de ese pasaje en una unica pasada, lo que hace viable procesar conjuntos grandes (el proyecto cita 821.413 pares candidatos en textos completos).

Es relevante porque combina un rendimiento competitivo en BioRED (F1 de par de 0,730 y F1 de par mas tipo de 0,602) con un coste de inferencia reducido frente a enfoques que codifican cada par por separado. Su tamano de 113 millones de parametros y su licencia Apache-2.0 lo hacen desplegable en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiomedBERT encoder con ATLOP (localized context pooling), pooling entre menciones mas cercanas, embeddings de distancia entre tokens y co-frase, y enmascarado de dominio por tipo de entidad |
| Parametros totales | 113.587.954 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (depende de la configuracion de BiomedBERT; no se indica en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precision de entrenamiento; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors), acompanado de config.json, tokenizer.json, tokenizer_config.json y relations.json |

## Arquitectura y entrenamiento

El modelo parte de BiomedBERT base uncased (entrenado por Microsoft sobre resumenes y texto completo de PubMed) y anade sobre el una cabeza de clasificacion de pares con ATLOP: localized context pooling con self-attention de pares, pooling entre menciones mas cercanas, embeddings de distancia entre tokens y de co-frase, y enmascarado de dominio por tipo de entidad. Cada pasaje se codifica una sola vez y todos los pares de entidades se puntuan a partir de esa pasada, lo que reduce el coste frente a enfoques que procesan cada par de forma independiente.

El entrenamiento es en dos fases. Primero se genera un modelo "silver" con las relaciones de PubTator 3.0 en 11.106 resumenes del corpus de Vitiligo Initiative, excluyendo todos los resumenes de BioRED y un conjunto fijo de retencion de 1 de cada 20. Despues se ajusta sobre los 400 resumenes de entrenamiento de BioRED partiendo del modelo silver. La epoca (5 de 10) y el umbral de decision (bias = 0,4) se eligieron sobre el split de desarrollo de BioRED (F1 0,603). Los tipos de relacion son Association, Positive_Correlation, Negative_Correlation, Bind, Cotreatment, Comparison, Drug_Interaction y Conversion, mas la opcion de ninguna; los tipos de entidad considerados son Chemical, Disease, Gene y Variant.

## Capacidades

- Clasificacion de relaciones entre pares de entidades biomedicas ya anotadas en uno de ocho tipos de BioRED.
- Deteccion de ausencia de relacion entre pares de entidades.
- Procesamiento de pasajes codificandolos una sola vez y puntuando todos los pares internos, lo que permite procesar corpus grandes.
- Trabajo con entidades de tipos Chemical, Disease, Gene y Variant.
- Extraccion de relaciones en texto completo de articulos y resumenes fuera de PubMed (casos que PubTator 3.0 no cubre).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Construccion de grafos de conocimiento biomedicos: los pares entidad-relacion extraidos se incorporan como aristas del grafo con una confianza inferior a la de fuentes curadas o registros oficiales, y cada arista conserva la frase de procedencia para su verificacion manual.
- Extraccion de relaciones en textos completos: el modelo lee el cuerpo de articulos (no solo resumenes) que PubTator 3.0 no procesa, ampliando la cobertura documental del corpus de vitiligo.
- Enriquecimiento de corpus fuera de PubMed: clasifica relaciones en resumenes de revistas no indexadas en PubMed alli donde hay entidades anotadas previamente.
- Verificacion asistida de hallazgos: al devolver la frase de origen de cada relacion, un revisor humano puede comprobar hipotesis farmaco-enfermedad o gen-enfermedad antes de incorporarlas.
- Deteccion de interacciones farmacologicas y co-tratamientos: los tipos Drug_Interaction y Cotreatment permiten filtrar pares farmaco-farmaco o farmaco-enfermedad en literatura de vitiligo.
- Analisis de correlaciones positivas y negativas: los tipos Positive_Correlation y Negative_Correlation sirven para senalar asociaciones potencialmente relevantes entre genes o variantes y enfermedad.
- Integracion como componente de un pipeline de extraccion: dado un texto con entidades detectadas por PubTator 3.0 u otro anotador, este modelo produce las relaciones del grafo como paso intermedio antes del analisis aguas abajo.
- Etiquetado asistido de datos para investigacion: la ejecucion sobre 11.106 resumenes silver demuestra que puede usarse para generar anotaciones que luego se revisen o se usen como pre-entrenamiento.

## Benchmarks y rendimiento

Resultados en BioRED test (100 resumenes anotados por expertos), micro-promediados segun el articulo de BioRED:

| Modelo / entrenamiento | Dev F1 | Test par F1 | Test par + tipo F1 |
|---|---|---|---|
| DeBERTa-v3-base on BioRED | 0,475 | 0,645 | 0,451 |
| BiomedBERT on BioRED | 0,499 | 0,642 | 0,459 |
| BiomedBERT on PubTator silver | 0,510 | 0,635 | 0,537 |
| BiomedBERT (sin context pooling), silver then BioRED | 0,554 | 0,687 | 0,540 |
| BiomedBERT + ATLOP + Span, silver then BioRED (este modelo) | 0,603 | 0,730 | 0,602 |
| PubMedBERT (articulo BioRED, un par por pasada) | no disponible | 0,729 | 0,589 |

Metricas adicionales publicadas:
- BioRED test: precision par + tipo 0,624, recall par + tipo 0,580; precision solo par 0,758, recall solo par 0,704.
- Acuerdo con PubTator 3.0 sobre 591 resumenes de vitiligo reservados: 0,748 (par), 0,645 (par + tipo).
- Uso real sobre textos completos: de 120 relaciones extraidas del cuerpo de articulos y comprobadas a mano, 68 % correctas. Con el filtro del proyecto (probabilidad >= 0,8, fuera de tablas y figuras, sin afirmaciones de co-administracion, y "treats" solo si la enfermedad es vitiligo), 45 de 60 relaciones frescas (75 %) fueron correctas, y 15 de 17 cuando vitiligo forma parte del par.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 1 GB o menos en fp32 (113,6 M de parametros); el repositorio pesa 0,9 GB en safetensors.
- GPU recomendadas: no restringido; cabe en cualquier GPU consumidora actual (por ejemplo, RTX 3060 8 GB o superior) y tambien en CPU.
- Cabe en consumer GPU: si, con margen amplio.
- Despliegue: el modelo no se ejecuta mediante una clase de transformers estandar segun la model card; se usa a traves del codigo del proyecto (`vitiligo.relations.train.load`). Opciones como vLLM, llama.cpp o TGI: no disponible / no documentadas.
- Latencia y throughput: no disponibles. La ventaja es que codifica cada pasaje una sola vez para todos sus pares, lo que hace viable procesar 821.413 pares candidatos en textos completos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento BioRED (par / par + tipo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vitiligo Relation Extractor (este) | 113,6 M | no disponible | 0,730 / 0,602 (test) | Apache-2.0 | Hugging Face, codigo en GitHub |
| DeBERTa-v3-base on BioRED | no disponible (base) | no disponible | 0,645 / 0,451 (test) | no disponible | comparativa interna de la model card |
| BiomedBERT on BioRED | no disponible (base BiomedBERT) | no disponible | 0,642 / 0,459 (test) | no disponible | comparativa interna de la model card |
| PubMedBERT en articulo BioRED (un par por pasada) | no disponible | no disponible | 0,729 / 0,589 (test) | no disponible | articulo de BioRED |

## Limitaciones y advertencias

- Aproximadamente una cuarta parte de las relaciones que el modelo carga en la practica son incorrectas; cada relacion debe leerse junto con la frase de origen.
- Las filas de tablas, los pies de figura y las listas de farmacos son fuentes frecuentes de error.
- Los datos silver de entrenamiento provienen de la literatura de una sola enfermedad (vitiligo); la precision en otros dominios no se ha comprobado mas alla de BioRED.
- El modelo no detecta entidades: requiere una anotacion previa (por ejemplo, de PubTator 3.0).
- Uso fuera de alcance: decisiones clinicas o cualquier aplicacion en la que una relacion no verificada se tome como hecho.
- Limitacion de idioma: solo ingles.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la atribucion exigida: modelo base BiomedBERT (MIT, Microsoft), datos BioRED (NCBI, de libre acceso) y anotaciones PubTator 3.0 (obra del Gobierno de EE. UU.).
- La integracion depende del codigo del proyecto `vitiligo.relations`; no es un modelo invocable directamente con un pipeline estandar de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/vitiligo-initiative/vitiligo-relation-extractor
- Repositorio del proyecto (GitHub): https://github.com/recepsirin/vitiligo-initiative
- Codigo de relaciones: https://github.com/recepsirin/vitiligo-initiative/tree/master/src/vitiligo/relations
- Modelo base BiomedBERT: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
- Dataset BioRED: https://huggingface.co/datasets/bigbio/biored
- Publicacion Zenodo del proyecto: https://doi.org/10.5281/zenodo.25637393
- Concept DOI Zenodo: https://doi.org/10.5281/zenodo.25288392
- Referencia BioRED: Luo L, Lai PT, Wei CH, Arighi CN, Lu Z. BioRED: a rich biomedical relation extraction dataset. *Briefings in Bioinformatics* 2022;23(5):bbac282.
