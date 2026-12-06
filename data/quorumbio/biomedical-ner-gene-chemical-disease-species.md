# quorumbio/biomedical-ner-gene-chemical-disease-species

## Resumen

El modelo `quorumbio/biomedical-ner-gene-chemical-disease-species` es un sistema de reconocimiento de entidades nombradas (NER) biomédicas desarrollado por quorumbio. Se trata de un fine-tuning del checkpoint `microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext` (108,9 millones de parámetros) que etiqueta en una sola pasada seis tipos de entidad en texto biomédico en inglés: gen (genes y productos génicos), químico, enfermedad (incluyendo rasgos fenotípicos según BioRED), especie, variante (variantes de secuencia) y línea celular.

El modelo resuelve un problema clásico en la extracción de información biomédica: los corpus públicos anotan subconjuntos distintos de tipos de entidad, de modo que un etiquetador convencional aprende sesgos espurios (por ejemplo, que un gen en una frase de BC5CDR "no es entidad" porque ese corpus no anota genes). Para evitarlo, el autor entrena con una función de pérdida de etiqueta parcial que trata las etiquetas O de cada corpus como "ninguno de los tipos de este corpus", agregando la probabilidad de O y de las etiquetas de tipos no anotados.

Es relevante porque unifica seis tipos de entidad en un único modelo Apache-2.0 de tamaño contenido (109 MB en int8), con exportación ONNX y ejecución en navegador mediante transformers.js, lo que facilita su integración en pipelines de minería de literatura científica y en aplicaciones web sin backend GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BiomedBERT-base) para token classification |
| Parametros totales | 108.901.645 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (derivada del backbone BiomedBERT-base; el autor no la declara explícitamente) |
| Tipos de cuantizacion | fp32 (safetensors y ONNX), int8 dinámica (ONNX) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 435,9 MB; int8 109,7 MB) |
| Etiquetas de salida | 13 (O y B-/I- para cada uno de los 6 tipos) |
| Modelo base | microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext |
| Tamano del repo | 1,0 GB |
| Pipeline | token-classification |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT base (BiomedBERT, preentrenado sobre abstracts y texto completo de PubMed) con una cabeza de clasificación de tokens que emite 13 etiquetas: O más B-/I- para gen, químico, enfermedad, especie, variante y línea celular. El fine-tuning se realizó sobre cuatro corpus públicos: BC5CDR (químico y enfermedad), NCBI-disease (enfermedad), NLM-Gene (gen) y BioRED (los seis tipos). El checkpoint liberado corresponde a la época 5, seleccionada por validación.

La innovación técnica destacable es la función de pérdida de etiqueta parcial: una palabra etiquetada como O en un corpus solo significa "ninguno de los tipos de ese corpus", por lo que la pérdida suma la probabilidad de O y de todas las etiquetas de tipos que ese corpus no anota, mientras que las palabras con etiqueta real deben recibir exactamente esa etiqueta. El autor compara este objetivo con el objetivo plano (todo O es O) con los mismos datos y ajustes: la selección en validación dio F1 medio de 0,894 (etiqueta parcial) frente a 0,869 (plano). En test, el objetivo plano perdió sobre todo recall en BioRED (F1 0,799 frente a 0,898) y fue algo mejor en NCBI-disease (0,883 frente a 0,867), dato que el autor reporta explícitamente.

## Capacidades

- Reconocimiento de entidades biomédicas de seis tipos en una sola pasada: gen/producto génico, químico, enfermedad (incluye rasgos fenotípicos), especie, variante de secuencia y línea celular.
- Etiquetado a nivel de token con agregación de spans (estrategia simple del pipeline de transformers).
- Ejecución en navegador con transformers.js mediante el modelo ONNX int8.
- Inferencia en CPU viable gracias al tamaño contenido y a la cuantización int8.
- Procesamiento de abstracts y frases biomédicas en inglés con tokenización por palabras y división en frases.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un modelo discriminativo de etiquetado, no generativo.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Minería de literatura científica: procesar abstracts de PubMed para extraer genes, químicos, enfermedades, especies, variantes y líneas celulares, y construir índices de entidades para búsqueda semántica o grafos de conocimiento.
- Curaduría de bases de datos biomédicas: preetiquetar menciones de entidades en textos para que revisores humanos validen, reduciendo el coste de anotación manual en pipelines de biocuración.
- Extracción de relaciones aguas abajo: usar los spans de entidad como entrada para modelos de relación (por ejemplo, gen-enfermedad o químico-enfermedad) en tareas de farmacogenómica y descubrimiento de dianas.
- Procesamiento en el navegador: integrar el modelo ONNX int8 con transformers.js en una aplicación web de anotación de textos biomédicos sin enviar datos a un servidor, útil por privacidad y por coste cero de GPU.
- Enriquecimiento de historiales clínicos o notas de laboratorio en inglés: detectar enfermedades, químicos y variantes en texto libre para poblar sistemas de codificación o alertas.
- Filtrado y clasificación de documentos: etiquetar grandes volúmenes de artículos para priorizar los que mencionan variantes o líneas celulares concretas antes de un análisis más costoso.
- Preprocesamiento en pipelines de NLP biomédico: normalización y enlace de entidades (entity linking) a ontologías como MeSH, NCBI Gene o HGNC usando los spans detectados como paso previo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card. La métrica es F1 de entidad (seqeval, span y tipo exactos) sobre palabras de un tokenizador regex simple, entrada dividida en frases, a través del pipeline de transformers con `aggregation_strategy="simple"`. Cada conjunto de test se puntúa solo con los tipos que anota su corpus y se evaluó una vez tras elegir el checkpoint en validación. Los valores no son comparables con cifras publicadas de otros trabajos según el propio autor.

| Conjunto de test | Tipos evaluados | P / R / F1 | Intervalo F1 95% |
|---|---|---|---|
| BC5CDR (500 abstracts) | Chemical, Disease | 0,872 / 0,905 / 0,888 | 0,879 a 0,898 |
| NCBI-disease | Disease | 0,846 / 0,884 / 0,865 | no disponible |
| NLM-Gene | Gene | 0,930 / 0,935 / 0,933 | no disponible |
| BioRED | Chemical, Disease, Gene, Species, Variant, CellLine | 0,892 / 0,905 / 0,898 | no disponible |

Comparación del objetivo de etiqueta parcial (liberado) frente al objetivo plano, en F1 de test:

| Conjunto de test | Etiqueta parcial (liberado) | Objetivo plano |
|---|---|---|
| BC5CDR | 0,889 | 0,883 |
| NCBI-disease | 0,867 | 0,883 |
| NLM-Gene | 0,933 | 0,922 |
| BioRED | 0,898 | 0,799 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (modelo de 108,9 M de parámetros, unos 436 MB de pesos) y en torno a 150-250 MB en int8, más el overhead de activaciones y del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, L4, RTX 3060 y superiores. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el tamaño reducido del modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 20xx en adelante) e incluso en CPU.
- Opciones de despliegue: pipeline de transformers (PyTorch), ONNX Runtime (fp32 o int8), transformers.js en navegador, y servidores de inferencia compatibles con modelos de token classification (por ejemplo, TGI o vLLM si soportan BERT para token classification; verificar compatibilidad).
- Latencia y throughput: el autor indica que la variante small (6 capas, 66,8 MB int8) es aproximadamente 2 veces más rápida en CPU que este modelo; no se publican cifras absolutas de latencia ni throughput para el modelo completo.

## Comparativa con modelos similares

| Modelo | Parametros | Tipos de entidad | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quorumbio/biomedical-ner-gene-chemical-disease-species | 108,9 M | 6 (gen, químico, enfermedad, especie, variante, línea celular) | no disponible | apache-2.0 | Hugging Face, ONNX, transformers.js |
| quorumbio/biomedical-ner-gene-chemical-disease-species-small | no disponible (destilado de 6 capas, 66,8 MB int8) | 6 | no disponible | no disponible | Hugging Face |
| quorumbio/biomedical-ner-chemical-disease | no disponible | 2 (químico, enfermedad) | no disponible | no disponible | Hugging Face |
| microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext | 108,9 M (base) | ninguno (modelo de lenguaje) | no disponible | no disponible | Hugging Face |

Según el autor, en el mismo pipeline el modelo de dos tipos (chemical-disease) obtiene un resultado similar en BC5CDR, algo inferior en NCBI-disease, y no cubre los otros cuatro tipos. La variante small pierde entre 0,01 y 0,02 de F1 y es aproximadamente el doble de rápida en CPU. No se dispone de comparación con otros modelos NER biomédicos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se han validado otros idiomas.
- Es un modelo discriminativo de etiquetado de tokens: no genera texto, no razona y no soporta tool calling ni agentes.
- Los resultados de benchmark no son comparables con cifras publicadas de otros trabajos, según advierte el propio autor, por diferencias de tokenización y de evaluación por subconjunto de tipos.
- Riesgo de falsos positivos y negativos en fronteras de span y en tipos poco representados; el rendimiento en NCBI-disease (F1 0,865) es inferior al de los otros conjuntos.
- El modelo se entrenó con etiquetas parciales; aunque mitiga el sesgo de los corpus incompletos, puede seguir mostrando desequilibrios entre tipos según la distribución de los datos de entrenamiento.
- No se han publicado análisis de sesgos demográficos, geográficos o de otro tipo en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los corpus de entrenamiento (BC5CDR, NCBI-disease, NLM-Gene, BioRED) si se redistribuyen datos derivados.
- El repositorio ocupa 1,0 GB, aunque los pesos útiles son mucho menores; conviene descargar solo los archivos necesarios (safetensors u ONNX).
- Para producción en dominios clínicos, validar con datos propios y considerar revisión humana dado el riesgo de errores de extracción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quorumbio/biomedical-ner-gene-chemical-disease-species
- Variante small: https://huggingface.co/quorumbio/biomedical-ner-gene-chemical-disease-species-small
- Modelo complementario de dos tipos: https://huggingface.co/quorumbio/biomedical-ner-chemical-disease
- Modelo base: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
- Dataset BC5CDR: https://huggingface.co/datasets/bigbio/bc5cdr
- Dataset NCBI-disease: https://huggingface.co/datasets/ncbi/ncbi_disease
- Dataset NLM-Gene: https://huggingface.co/datasets/bigbio/nlm_gene
- Dataset BioRED: https://huggingface.co/datasets/bigbio/biored
