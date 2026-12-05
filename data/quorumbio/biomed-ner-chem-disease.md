# quorumbio/biomed-ner-chem-disease

## Resumen

biomed-ner-chem-disease es un modelo de reconocimiento de entidades nombradas (NER) biomédico especializado en la extracción de menciones de compuestos químicos y enfermedades en texto científico en inglés. Lo desarrolla quorumbio y se distribuye bajo licencia Apache-2.0. Se trata de un fine-tuning del encoder BERT biomédico `microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext`, con 108,9 millones de parámetros, entrenado sobre los conjuntos de entrenamiento de BC5CDR y NCBI-disease.

El modelo resuelve una tarea acotada y bien definida: el etiquetado a nivel de token (token classification) con dos tipos de entidad (Chemical y Disease). Su relevancia práctica radica en que combina un rendimiento sólido (F1 de entidad de 0,889 en BC5CDR y 0,878 en NCBI-disease) con un tamaño reducido y artefactos ONNX optimizados, lo que permite desplegarlo en CPU y en el navegador mediante transformers.js.

La versión publicada es la v2, que incorpora NCBI-disease al entrenamiento respecto a la v1 (solo BC5CDR, conservada como revisión `v1.0`). La model card documenta de forma poco habitual la variación entre semillas y la incertidumbre de los conjuntos de test, lo que facilita una evaluación realista del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, tipo BiomedBERT) |
| Parametros totales | 108.895.493 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del BERT base; la model card no la declara) |
| Tipos de cuantizacion | fp32 (ONNX) e int8 dinamica (ONNX cuantizado) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |
| Tarea | token-classification (NER) |
| Etiquetas de entidad | Chemical, Disease |
| Modelo base | microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext |
| Datasets de entrenamiento | bigbio/bc5cdr, ncbi/ncbi_disease |
| Tamano del repositorio | 2,0 GB |

## Arquitectura y entrenamiento

El modelo es un encoder BERT base (12 capas, dimension oculta 768, mecanismo de atención estándar) inicializado desde BiomedBERT, un checkpoint de dominio entrenado sobre resúmenes y texto completo de PubMed. Sobre esa base se añade una cabeza de clasificación token a token y se realiza un fine-tuning supervisado con las anotaciones de entidad de BC5CDR (Chemical y Disease) y NCBI-disease (Disease). No se documenta en la información disponible el uso de RLHF, DPO ni objetivos de entrenamiento adicionales; se trata de un ajuste discriminativo clásico.

El checkpoint liberado corresponde a la semilla 13, seleccionado por mejor F1 de entidad medio en validación (época 5). La model card reporta un estudio de cinco semillas (1, 2, 3, 4 y 13) con desviación estándar de ±0,002 en ambos corpus, lo que indica que el resultado no depende de una semilla afortunada. También documenta un análisis de bootstrap sobre abstracts completos (2000 remuestreos) para acotar la incertidumbre de los conjuntos de test. La innovación técnica destacable no está en la arquitectura sino en el empaquetado: se incluyen artefactos ONNX en fp32 (435,8 MB) e int8 dinámico (109,7 MB), con una diferencia máxima de logits frente a PyTorch de 3,43e-05 y una coincidencia de argmax del 100 % sobre 300 frases de BC5CDR.

## Capacidades

- Reconocimiento de entidades de tipo Chemical (fármacos, compuestos, sustancias) en texto biomédico en inglés.
- Reconocimiento de entidades de tipo Disease (enfermedades, trastornos, síndromes).
- Etiquetado a nivel de token con agregación a entidades (aggregation_strategy="simple" en el pipeline de transformers).
- Inferencia en CPU con ONNX Runtime, con versiones fp32 e int8.
- Ejecución en navegador mediante transformers.js (etiqueta declarada en el repositorio).
- Procesamiento por frases: el modelo está pensado para entradas divididas en oraciones.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Extracción de entidades en literatura científica: procesar resúmenes de PubMed para poblar una base de datos de relaciones fármaco-enfermedad, usando el modelo como primer paso de un pipeline de minería de textos biomédicos.
- Enriquecimiento de historiales clínicos en inglés: detectar menciones de enfermedades y medicamentos en notas clínicas en inglés para su normalización posterior contra ontologías (MeSH, UMLS, SNOMED).
- Indexación y búsqueda semántica: etiquetar documentos con entidades Chemical y Disease para mejorar la recuperación de información en repositorios documentales biomédicos.
- Construcción de grafos de conocimiento: alimentar un grafo de interacciones entre compuestos y patologías a partir de corpus de artículos, aprovechando la salida token a token.
- Farmacovigilancia asistida: identificar menciones de fármacos y eventos adversos descritos como enfermedades en informes en inglés, como señal para revisión humana.
- Despliegue en el navegador o en el borde: usar la versión ONNX int8 (109,7 MB) con transformers.js para anotar texto biomédico en una aplicación web sin backend de GPU.
- Preprocesado de bajo coste en pipelines de LLM: usar el modelo como extractor barato de entidades antes de pasar el texto a un modelo generativo mayor, reduciendo el contexto y el coste por consulta.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). La métrica es F1 de entidad con seqeval sobre palabras de un tokenizador regex propio, con entrada dividida por frases; el autor advierte que no son comparables con las cifras publicadas de BC5CDR.

| Conjunto de test | Tipos evaluados | Precisión | Recall | F1 |
|---|---|---|---|---|
| BC5CDR (500 abstracts) | Chemical, Disease | 0,881 | 0,897 | 0,889 |
| NCBI-disease (100 abstracts) | Disease | 0,859 | 0,898 | 0,878 |

Desglose por tipo en BC5CDR:

| Tipo | Precisión | Recall | F1 |
|---|---|---|---|
| Chemical | 0,927 | 0,916 | 0,922 |
| Disease | 0,828 | 0,875 | 0,850 |

Variación entre semillas (5 ejecuciones, incluida la liberada):

| Conjunto de test | Media ± DE | Rango |
|---|---|---|
| BC5CDR | 0,889 ± 0,002 | 0,887 a 0,891 |
| NCBI-disease | 0,872 ± 0,002 | 0,870 a 0,875 |

Intervalos de confianza al 95 % por bootstrap de abstracts (checkpoint liberado):

| Conjunto de test | F1 | Intervalo 95 % |
|---|---|---|
| BC5CDR, todos los tipos | 0,889 | 0,879 a 0,898 |
| BC5CDR, Chemical | 0,922 | 0,909 a 0,934 |
| BC5CDR, Disease | 0,850 | 0,836 a 0,863 |
| NCBI-disease, Disease | 0,878 | 0,851 a 0,904 |

Comparación de runtime en CPU con ONNX Runtime:

| Variante | F1 BC5CDR | F1 NCBI-disease | ms/frase | Tamano |
|---|---|---|---|---|
| fp32 | 0,889 | 0,878 | 24,47 | 435,8 MB |
| int8 (cuantización dinámica) | 0,886 | 0,879 | 13,63 | 109,7 MB |

La v1 (solo BC5CDR) obtenía 0,896 en BC5CDR y 0,735 en NCBI-disease. La v2 baja ligeramente en BC5CDR (diferencia pareada de -0,0069, intervalo -0,0121 a -0,0020) y sube de forma notable en NCBI-disease al pasar a ser dominio de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos más activaciones, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- VRAM estimada en int8: alrededor de 0,15 GB de pesos; ejecutable en CPU sin GPU.
- GPU recomendadas: no requiere GPU dedicada. Cualquier GPU con 4 GB o más (RTX 3050, RTX 4060, T4, L4) es suficiente; A100 o H100 solo tienen sentido para lotes masivos.
- Cabe en GPU consumer: sí, en todas las GPU modernas, e incluso en CPU y en navegador.
- Opciones de despliegue: transformers (pipeline de token-classification), ONNX Runtime (fp32 e int8), transformers.js para navegador; también es compatible con servidores de inferencia estándar de Hugging Face (etiqueta endpoints_compatible).
- Latencia estimada: 24,47 ms por frase en fp32 y 13,63 ms por frase en int8 sobre CPU (medición del autor con ONNX Runtime). El throughput en GPU no está documentado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 BC5CDR | F1 NCBI-disease | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| quorumbio/biomed-ner-chem-disease | 108,9 M | no disponible | 0,889 (metrica propia) | 0,878 (metrica propia) | Apache-2.0 | Hugging Face, ONNX |
| quorumbio/biomedical-ner-gene-chemical-disease-species | no disponible | no disponible | similar (segun el autor) | algo inferior (segun el autor) | no disponible | Hugging Face |
| d4data/biomedical-ner-all | no disponible | no disponible | no comparable (84 tipos de entidad, modelo clínico general) | no disponible | no disponible | Hugging Face |

El autor indica que la comparación con `d4data/biomedical-ner-all` se realizó con el mismo pipeline y sistema de puntuación, pero la información disponible no incluye las cifras resultantes. No se dispone de datos suficientes para comparar con otras alternativas de NER biomédico.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, lo que limita su uso en textos clínicos en castellano sin traducción previa.
- Solo dos tipos de entidad (Chemical y Disease): no detecta genes, especies, variantes, líneas celulares ni otras categorías biomédicas; para ello el autor remite a otro modelo del mismo repositorio.
- Las métricas son declaradas por el autor y no están verificadas de forma independiente; además, el propio autor advierte que no son comparables con las cifras publicadas de BC5CDR por diferencias en la tokenización y el procesamiento de entrada.
- Conjuntos de test pequeños: NCBI-disease tiene solo 100 abstracts, lo que amplía la incertidumbre (intervalo de 0,851 a 0,904 en F1).
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos y negativos en la detección de entidades; la precisión en Disease (0,828 en BC5CDR) es notablemente inferior a la de Chemical (0,927).
- Entrenado sobre literatura biomédica (PubMed); el rendimiento puede degradarse en notas clínicas, texto coloquial o dominios distintos.
- Procesamiento por frases: entradas largas deben dividirse, lo que puede fragmentar entidades que cruzan límites de oración.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene revisar las condiciones de los datasets de origen (BC5CDR y NCBI-disease) si se redistribuyen datos derivados.
- La cuantización int8 introduce una pérdida mínima (F1 BC5CDR de 0,889 a 0,886), aceptable para la mayoría de usos pero a tener en cuenta en aplicaciones sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quorumbio/biomed-ner-chem-disease
- Modelo base: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
- Modelo alternativo del mismo autor (seis tipos de entidad): https://huggingface.co/quorumbio/biomedical-ner-gene-chemical-disease-species
- Modelo comparado en la model card: https://huggingface.co/d4data/biomedical-ner-all
- Dataset BC5CDR: https://huggingface.co/datasets/bigbio/bc5cdr
- Dataset NCBI-disease: https://huggingface.co/datasets/ncbi/ncbi_disease
- DOI del modelo: 10.57967/hf/12058
