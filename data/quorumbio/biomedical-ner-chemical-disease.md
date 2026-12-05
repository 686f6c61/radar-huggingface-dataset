# quorumbio/biomedical-ner-chemical-disease

## Resumen

biomedical-ner-chemical-disease es un modelo de reconocimiento de entidades nombradas (NER) biomédicas desarrollado por quorumbio. Se trata de un fine-tuning de `microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext` (108,9 millones de parámetros, arquitectura BERT base) especializado en etiquetar menciones de compuestos químicos y enfermedades en texto biomédico en inglés. El modelo se distribuye con licencia Apache-2.0 y pesos en safetensors y ONNX (fp32 e int8), lo que facilita su despliegue tanto en servidores como en navegador mediante transformers.js.

La versión actual (v2) se ha entrenado conjuntamente sobre los conjuntos de entrenamiento de BC5CDR (químicos y enfermedades) y NCBI-disease (enfermedades), lo que mejora notablemente el rendimiento en el segundo corpus respecto a la v1 (solo BC5CDR). El autor reporta F1 de entidad de 0,889 en BC5CDR y 0,878 en NCBI-disease, con intervalos de confianza bootstrap y variación entre semillas documentados, lo que aporta una trazabilidad poco habitual en modelos de este tamaño.

Su relevancia práctica reside en que ofrece un extractor de entidades ligero, rápido en CPU (24,47 ms por frase en fp32, 13,63 ms en int8) y con licencia permisiva, adecuado para pipelines de minería de literatura científica, anotación de historiales clínicos o preprocesamiento de bases de datos farmacológicas, sin depender de modelos generativos de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT base (BiomedBERT-base-uncased-abstract-fulltext) con cabeza de token classification |
| Parametros totales | 108.895.493 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitación estándar de BERT base: 512 tokens; no confirmado explícitamente en la información) |
| Tipos de cuantizacion | ONNX fp32 y ONNX int8 (cuantización dinámica); no se listan GGUF ni otras |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 435,8 MB; int8 109,7 MB) |

## Arquitectura y entrenamiento

El modelo parte de BiomedBERT-base-uncased-abstract-fulltext, un encoder BERT base preentrenado sobre abstracts y texto completo de PubMed, y añade una cabeza de clasificación token a token para BIO tagging de entidades Chemical y Disease. El fine-tuning se realizó sobre las particiones de entrenamiento de BC5CDR y NCBI-disease. El checkpoint liberado corresponde a la época 5, seleccionada por mejor F1 de entidad medio en validación entre ambos corpus, y a la semilla 13.

El autor documenta un proceso de evaluación inusualmente cuidadoso: cinco semillas (1, 2, 3, 4 y 13) con intervalo de F1 de 0,887 a 0,891 en BC5CDR y de 0,870 a 0,875 en NCBI-disease, además de intervalos bootstrap al 95 % sobre abstracts completos para cuantificar la incertidumbre de los test sets pequeños. También se probó una variante que ignoraba las etiquetas O en NCBI-disease para no penalizar químicos no anotados, pero colapsó la precisión (F1 0,427) y fue descartada. No se menciona uso de RLHF ni DPO, algo esperable en un modelo discriminativo de este tipo.

## Capacidades

- Reconocimiento de entidades de tipo Chemical (fármacos, compuestos, sustancias) en texto biomédico en inglés.
- Reconocimiento de entidades de tipo Disease (enfermedades, síndromes, patologías).
- Etiquetado a nivel de token con agregación a nivel de entidad (seqeval) y estrategia `simple` en el pipeline de transformers.
- Ejecución en CPU con latencia baja gracias a los artefactos ONNX fp32 e int8.
- Despliegue en navegador mediante transformers.js (tag declarado en el repositorio).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un modelo puramente extractivo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Minería de literatura científica: extracción automática de fármacos y enfermedades de abstracts de PubMed para construir grafos de conocimiento o bases de datos de relaciones fármaco-enfermedad. El modelo está entrenado sobre BC5CDR, derivado precisamente de PubMed, por lo que el dominio coincide.
- Anotación asistida de historiales clínicos: preetiquetado de notas en inglés para que revisores humanos validen menciones de enfermedades y medicamentos, reduciendo el coste de anotación manual.
- Farmacovigilancia: detección de menciones de compuestos y eventos adversos en informes y resúmenes para alimentar sistemas de señalización temprana.
- Indexación y búsqueda semántica: enriquecer documentos con entidades normalizables para mejorar motores de búsqueda internos de repositorios biomédicos.
- Preprocesamiento para pipelines de relación: servir como primer eslabón que identifica candidatos de entidades antes de un modelo de relación o de un LLM que extraiga interacciones.
- Despliegue en el navegador o en el borde: con el ONNX int8 de 109,7 MB y 13,63 ms por frase en CPU, puede ejecutarse en clientes web o dispositivos sin GPU para anonimizar o etiquetar texto localmente.
- Enriquecimiento de bases de datos de fármacos: normalización de nombres de compuestos en catálogos y fichas técnicas antes de un mapeo a ontologías como MeSH o ChEBI.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), F1 de entidad con seqeval sobre tokenización propia por palabras, por lo que no son comparables con cifras publicadas de BC5CDR:

| Test set | Tipos | Precisión / Recall / F1 |
|---|---|---|
| BC5CDR (500 abstracts) | Chemical, Disease | 0,881 / 0,897 / 0,889 |
| NCBI-disease (100 abstracts) | Disease | 0,859 / 0,898 / 0,878 |

Desglose por tipo en BC5CDR: Chemical 0,927 / 0,916 / 0,922; Disease 0,828 / 0,875 / 0,850.

Variación entre semillas (5 ejecuciones): BC5CDR 0,889 ± 0,002 (rango 0,887-0,891); NCBI-disease 0,872 ± 0,002 (rango 0,870-0,875).

Intervalos bootstrap al 95 % (2000 remuestreos): BC5CDR global 0,879-0,898; Chemical 0,909-0,934; Disease 0,836-0,863; NCBI-disease 0,851-0,904.

Rendimiento en runtime (ONNX con onnxruntime en CPU):

| Variante | F1 BC5CDR | F1 NCBI-disease | ms/frase | Tamano |
|---|---|---|---|---|
| fp32 | 0,889 | 0,878 | 24,47 | 435,8 MB |
| int8 dinámico | 0,886 | 0,879 | 13,63 | 109,7 MB |

La diferencia máxima absoluta de logits entre ONNX fp32 y PyTorch es 3,43e-05, con concordancia de argmax de 1,0000 sobre 300 frases de BC5CDR.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para inferencia por lotes pequeños; el modelo pesa unos 436 MB en safetensors y 435,8 MB en ONNX fp32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria es suficiente (GTX 1650, RTX 3060, T4). Para lotes grandes, A10G o L4 ofrecen buen rendimiento; A100/H100 no son necesarias.
- Cabe holgadamente en GPU de consumo: RTX 4090, RTX 3080, RTX 3060 e incluso iGPU con suficiente memoria compartida.
- Despliegue: transformers (pipeline token-classification), onnxruntime (CPU, fp32 o int8), transformers.js en navegador. No se mencionan integraciones con vLLM, TGI ni llama.cpp, que no aplican a un encoder BERT de clasificación.
- Latencia: 24,47 ms por frase en CPU con ONNX fp32 y 13,63 ms con int8; en GPU la latencia será considerablemente menor, aunque no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 BC5CDR reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quorumbio/biomedical-ner-chemical-disease | 108,9 M | no disponible | 0,889 (tokenización propia) | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| quorumbio/biomedical-ner-gene-chemical-disease-species | no disponible | no disponible | similar en BC5CDR, algo inferior en NCBI-disease | no disponible | Hugging Face |
| d4data/biomedical-ner-all | no disponible | no disponible | no comparable (84 tipos de entidad, modelo clínico general) | no disponible | Hugging Face |

El autor compara explícitamente con `d4data/biomedical-ner-all`, un modelo clínico general de 84 tipos de entidad, ejecutado con el mismo pipeline y métrica; no se aportan cifras concretas de esa comparación en la información disponible. La alternativa más directa dentro del mismo autor es la variante de seis tipos (gen, químico, enfermedad, especie, variante y línea celular), que cubre más entidades a costa de un rendimiento ligeramente inferior en NCBI-disease.

## Limitaciones y advertencias

- Solo cubre inglés; el rendimiento en otros idiomas no está evaluado y probablemente sea deficiente.
- Solo reconoce dos tipos de entidad (Chemical y Disease); no detecta genes, especies, variantes, líneas celulares ni entidades clínicas generales.
- Las métricas declaradas usan tokenización propia por palabras y no son comparables con cifras publicadas de BC5CDR; el propio autor lo advierte.
- Los resultados no están verificados de forma independiente (campo `verified: false` en el model-index).
- El test set de NCBI-disease es pequeño (100 abstracts), lo que amplía los intervalos de confianza (0,851-0,904).
- Riesgo de alucinación estructuralmente bajo por ser un modelo extractivo, pero puede producir falsos positivos y negativos en fronteras de entidades y en textos con abreviaturas o jerga clínica no vista.
- Sesgos potenciales derivados del corpus de preentrenamiento (PubMed) y de los conjuntos de anotación, con posible infrarrepresentación de terminología clínica no publicada.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de origen (BC5CDR y NCBI-disease) para usos derivados.
- No apto para decisiones clínicas directas sin supervisión humana; debe tratarse como componente de preetiquetado o extracción, no como sistema de diagnóstico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quorumbio/biomedical-ner-chemical-disease
- Modelo base: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
- Variante de seis entidades: https://huggingface.co/quorumbio/biomedical-ner-gene-chemical-disease-species
- Modelo comparado: https://huggingface.co/d4data/biomedical-ner-all
- Dataset BC5CDR: https://huggingface.co/datasets/bigbio/bc5cdr
- Dataset NCBI-disease: https://huggingface.co/datasets/ncbi/ncbi_disease
- DOI del modelo: https://doi.org/10.57967/hf/12058
