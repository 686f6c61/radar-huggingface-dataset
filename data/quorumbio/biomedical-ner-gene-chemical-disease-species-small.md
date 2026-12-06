# quorumbio/biomedical-ner-gene-chemical-disease-species-small

## Resumen

El modelo `quorumbio/biomedical-ner-gene-chemical-disease-species-small` es un modelo de reconocimiento de entidades nombradas (NER) biomédicas en inglés, desarrollado por quorumbio. Etiqueta seis tipos de entidades en texto biomédico: gen/proteína, compuesto químico, enfermedad, especie, variante y línea celular. Es la versión reducida del modelo completo del mismo autor, con 66,4 millones de parámetros y 6 capas transformer en lugar de 12.

La relevancia práctica del modelo está en su perfil de despliegue: mantiene el rendimiento del modelo completo con una diferencia media de F1 de 0,013 en validación, pero reduce el coste de inferencia a la mitad. El autor reporta 8,61 ms por frase en CPU frente a 16,48 ms del modelo completo, y el fichero ONNX cuantizado en int8 ocupa 66,8 MB (frente a 109,7 MB del modelo completo). Esto lo hace apto para navegadores (transformers.js), CPUs y volúmenes altos de procesado.

Se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones de atribución más allá de las habituales de la licencia, y está disponible tanto en formato safetensors como ONNX (fp32 e int8 cuantizado dinámico).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT (encoder), 6 capas |
| Parámetros totales | 66.374.413 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX fp32 (265,6 MB) y ONNX int8 dinámico (66,8 MB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 6 capas derivado por destilación del modelo completo `quorumbio/biomedical-ner-gene-chemical-disease-species`. El estudiante se construye conservando las capas pares del profesor (capas 2, 4, 6, 8, 10 y 12 de 12), de modo que arranca desde pesos ya entrenados. La función de pérdida combina una pérdida de etiquetas parciales (una palabra marcada como O en un corpus significa "ninguno de los tipos de ese corpus") y destilación desde el profesor: `loss = 0,5 × partial-label loss + 0,5 × T² × KL(teacher || student)`, con temperatura T = 2, aplicada sobre el primer subtoken de cada palabra.

Los datos de entrenamiento provienen de los corpus BC5CDR, NCBI-disease, NLM-Gene y BioRED. El checkpoint se seleccionó por validación, con una media de F1 de entidad de 0,881 sobre los cuatro conjuntos de validación (el modelo completo alcanza 0,894). El autor estableció como criterio de publicación mantenerse dentro de 0,02 del modelo completo en esa media de validación. La salida tiene 13 etiquetas: O y B-/I- para cada uno de los seis tipos.

## Capacidades

- Reconocimiento de entidades nombradas biomédicas en inglés: gen/proteína, compuesto químico, enfermedad, especie, variante y línea celular.
- Etiquetado a nivel de token con agregación de spans (`aggregation_strategy="simple"` en el pipeline de transformers).
- Inferencia en navegador mediante transformers.js y pesos ONNX.
- Ejecución en CPU con latencia reducida (8,61 ms por frase reportados por el autor).
- Entrada de frases con tokenización propia del pipeline; admite `input_ids`, `attention_mask` y `token_type_ids` en la exportación ONNX.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un modelo de clasificación de tokens.
- Capacidad multilingüe: no, solo inglés.

## Casos de uso

- Extracción de entidades en literatura científica: procesar resúmenes de PubMed para poblar bases de datos de genes, enfermedades y compuestos, usando el modelo sobre frases segmentadas y agregando los spans devueltos por el pipeline.
- Anotación asistida de corpus clínicos y biológicos: preetiquetar textos para revisión humana, aprovechando que cubre seis tipos de entidad en un único pase y que su coste en CPU permite procesar lotes grandes.
- Enriquecimiento de bases de datos de fármacos y dianas: detectar compuestos químicos y genes en patentes o informes para construir grafos de interacción, dado que el modelo etiqueta ambos tipos de forma conjunta.
- Procesamiento en el navegador: integrar el ONNX int8 (66,8 MB) con transformers.js en una herramienta web de análisis de texto biomédico sin enviar datos a un servidor, adecuado por tamaño y latencia.
- Normalización previa a entity linking: usar los spans de gen, enfermedad y variante como paso previo a resolverlos contra ontologías (HGNC, MeSH, ClinVar), ya que el modelo delimita menciones con precisión y tipo.
- Monitorización de contenido biomédico a gran escala: clasificar flujos de noticias científicas o registros regulatorios en CPU, donde el rendimiento de 8,61 ms por frase permite volúmenes altos sin GPU.
- Detección de especies y líneas celulares en metodología: extraer especies y líneas celulares de secciones de materiales y métodos para auditar reproducibilidad experimental, un tipo de entidad con F1 de 0,964 en BioRED según el autor.

## Benchmarks y rendimiento

Resultados declarados por el autor (seqeval, span y tipo exactos, tokenización propia por regex, entrada dividida en frases, pipeline de transformers con `aggregation_strategy="simple"`; cada conjunto se puntúa solo con los tipos que anota su corpus). No son comparables con cifras publicadas de otros trabajos, según advierte el propio autor.

| Conjunto de test | Tipos evaluados | P / R / F1 | Intervalo F1 95 % |
|---|---|---|---|
| BC5CDR (500 resúmenes) | Chemical, Disease | 0,860 / 0,895 / 0,877 | 0,867–0,887 |
| NCBI-disease (100 resúmenes) | Disease | 0,850 / 0,887 / 0,869 | 0,845–0,891 |
| NLM-Gene (100 resúmenes) | Gene | 0,905 / 0,925 / 0,915 | 0,896–0,930 |
| BioRED (100 resúmenes) | Chemical, Disease, Gene, Species, Variant, CellLine | 0,873 / 0,892 / 0,882 | 0,864–0,901 |

Comparación con el modelo completo, mismo pipeline y puntuación:

| Conjunto de test | Este modelo | Modelo completo | Diferencia |
|---|---|---|---|
| BC5CDR | 0,877 | 0,888 | −0,011 |
| NCBI-disease | 0,869 | 0,865 | +0,004 |
| NLM-Gene | 0,915 | 0,933 | −0,018 |
| BioRED | 0,882 | 0,898 | −0,016 |

Desglose por tipo en BioRED (parcial, según la información disponible):

| Tipo | Menciones | P / R / F1 | Intervalo F1 95 % |
|---|---|---|---|
| Gene | 1180 | 0,891 / 0,892 / 0,891 | 0,864–0,917 |
| Chemical | 754 | 0,869 / 0,879 / 0,874 | 0,831–0,913 |
| Disease | 917 | 0,827 / 0,876 / 0,851 | 0,821–0,879 |
| Species | 393 | 0,962 / 0,967 / 0,964 | 0,941–0,984 |
| Variant | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (66,4 M de parámetros) y en torno a 100–200 MB en int8; cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060, RTX 4090, etc.) acelera el procesado por lotes, pero el modelo está pensado para CPU y navegador.
- Cabe en GPU consumer: sí, en todas, con margen amplio.
- Opciones de despliegue: pipeline de transformers, ONNX Runtime (fp32 o int8), transformers.js en navegador, y servidores de inferencia compatibles con modelos de token-classification (por ejemplo, TGI o endpoints de Hugging Face). Para CPU de alto volumen, llama.cpp no aplica directamente; ONNX Runtime es la vía indicada por el autor.
- Latencia y throughput: 8,61 ms por frase en CPU según el autor (modelo completo: 16,48 ms). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | F1 (BC5CDR, test) | Licencia | Formatos |
|---|---|---|---|---|---|---|
| Este modelo (small) | 66,4 M | 6 | no disponible | 0,877 | Apache 2.0 | safetensors, ONNX |
| quorumbio/biomedical-ner-gene-chemical-disease-species (completo) | no disponible (12 capas) | 12 | no disponible | 0,888 | Apache 2.0 (según el modelo base) | safetensors, ONNX |
| Otros modelos NER biomédicos comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría (por ejemplo, modelos BERT biomédicos tipo BioBERT o PubMedBERT afinados para NER) no está disponible en la información proporcionada, y las cifras del autor no son directamente comparables con las publicadas en la literatura por diferencias de tokenización y puntuación.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, lo que excluye texto biomédico en castellano u otras lenguas.
- Las métricas del autor no son comparables con cifras publicadas: usan tokenización propia por regex y puntúan solo los tipos de cada corpus, como advierte la propia model card.
- Rendimiento desigual por tipo: en BioRED, Disease obtiene F1 de 0,851 frente a 0,964 de Species; los tipos con menos menciones o mayor ambigüedad (variante, línea celular) tienen menor cobertura declarada.
- Riesgo de alucinación de spans: como todo modelo NER, puede etiquetar menciones espurias o asignar tipos incorrectos en texto con jerga o abreviaturas no vistas; conviene validación humana en flujos críticos.
- Pérdida de precisión respecto al modelo completo: entre 0,011 y 0,018 de F1 en tres de los cuatro conjuntos de test; si la exactitud prima sobre el coste, el autor recomienda el modelo completo.
- Longitud de contexto no especificada: la model card no documenta la ventana máxima; se recomienda segmentar por frases, como hace el propio autor en su evaluación.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los corpus de entrenamiento (BC5CDR, NCBI-disease, NLM-Gene, BioRED) si se redistribuyen datos derivados.
- Sin verificación independiente: las métricas están marcadas como `verified: false` en el model-index; no hay evaluación de terceros disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quorumbio/biomedical-ner-gene-chemical-disease-species-small
- Modelo completo (profesor): https://huggingface.co/quorumbio/biomedical-ner-gene-chemical-disease-species
- Dataset BC5CDR: https://huggingface.co/datasets/bigbio/bc5cdr
- Dataset NCBI-disease: https://huggingface.co/datasets/ncbi/ncbi_disease
- Dataset NLM-Gene: https://huggingface.co/datasets/bigbio/nlm_gene
- Dataset BioRED: https://huggingface.co/datasets/bigbio/biored
- Repositorio de transformers: https://github.com/huggingface/transformers
- transformers.js: https://github.com/huggingface/transformers.js
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
