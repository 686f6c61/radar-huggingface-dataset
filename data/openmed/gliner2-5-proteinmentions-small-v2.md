# OpenMed/GLiNER2.5-ProteinMentions-Small-v2

## Resumen

OpenMed GLiNER2.5 ProteinMentions Small v2 es un modelo de extracción de menciones de genes y proteínas en texto biomédico en inglés, desarrollado por OpenMed como ajuste fino del modelo generalista fastino/gliner2.5-small-v1. El modelo resuelve una tarea concreta de reconocimiento de entidades nombradas (NER) biomédico: identificar y devolver los fragmentos exactos de texto que corresponden a genes o proteínas, junto con sus offsets de carácter y una puntuación de confianza. Es relevante porque ofrece una alternativa ligera (73,9 millones de parámetros), con licencia Apache-2.0 y ejecutable en CPU, para pipelines de minería de literatura científica y anotación biomédica sin depender de servicios externos.

Arquitectura GLiNER2 (reconocimiento de entidades de tipo zero-shot guiado por prompt), ajustada sobre el corpus CRAFT. El modelo trabaja con una única etiqueta, `gene or protein`, que es el prompt con el que fue entrenado, y devuelve como salida `text`, `start`, `end` y `score`. Su tamaño reducido y su naturaleza de token-classification lo hacen apropiado para procesar grandes volúmenes de artículos en local.

La evaluación publicada es de desarrollo, no sobre un conjunto de test sellado: 12 artículos retenidos de CRAFT v3.1.3 (858 pasajes, 3.914 menciones anotadas), con F1 exacto de 69,92 a umbral 0,8. El ajuste fino de OpenMed supuso una mejora de +28,70 puntos de F1 frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 (extractor de entidades zero-shot guiado por prompt) |
| Parametros totales | 73.881.879 (73,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de entrenamiento de hasta 438 bytes; agrupacion practica a 480 caracteres) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Etiqueta / prompt | `gene or protein` (unica) |
| Umbral por defecto | 0,8 |
| Salida | `text`, `start`, `end`, `score` (offsets exactos de caracter) |
| Modelo base | fastino/gliner2.5-small-v1 |
| Libreria | openmed (extra `openmed[gliner2]`, OpenMed 3.2 o superior) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de fastino/gliner2.5-small-v1, un extractor GLiNER2 de 73,9 M de parámetros. GLiNER2 plantea la extraccion de entidades como una tarea guiada por prompt: se le indica la etiqueta deseada (`gene or protein`) y el modelo propone spans candidatos con una puntuacion de confianza, devolviendo los offsets exactos de caracter. La decodificacion combina un umbral de propuesta bajo (`threshold=0.05`) con un umbral de confianza (`confidence_threshold=0.8`) que filtra los spans finales; este esquema es el que se uso en la evaluacion publicada.

El entrenamiento se realizo sobre 38 articulos del corpus CRAFT (v3.1.3), con anotaciones de la Protein Ontology de CRAFT (spans contiguos simples). La evaluacion se hizo sobre 12 articulos retenidos, sin solapamiento de articulos entre entrenamiento y evaluacion, y solo se conservaron pasajes con anotaciones planas y contiguas. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo RLHF/DPO; al tratarse de un modelo de token-classification, no aplica un pipeline de preferencias al uso.

## Capacidades

- Extraccion de menciones de genes y proteinas en texto biomedico en ingles, con spans exactos y offsets de caracter.
- Salida estructurada con `text`, `start`, `end` y `score` por entidad, apta para anotacion automatica y post-procesado.
- Procesamiento de textos largos: la funcion `analyze_text` divide en frases y devuelve offsets sobre el texto original.
- Procesamiento por lotes: el modelo se carga una vez y queda en cache para llamadas repetidas en bucle.
- Ejecucion en CPU y, opcionalmente, en GPU (`device="cuda"`).
- Capacidad zero-shot heredada de la familia GLiNER2, aunque el ajuste esta especializado en la etiqueta `gene or protein`.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; es un modelo de token-classification, no un LLM generativo.

## Casos de uso

- Mineria de literatura cientifica: procesar abstracts y textos completos de articulos biomedicos para extraer todas las menciones de genes y proteinas con sus offsets, alimentando indices de busqueda o bases de conocimiento.
- Anotacion asistida de corpus: pre-anotar pasajes con CRAFT u otras ontologias para que anotadores humanos revisen, reduciendo el coste de construccion de datasets NER.
- Construccion de grafos de conocimiento biomedicos: extraer entidades y normalizarlas contra ontologias (Protein Ontology, UniProt) para enlazar genes/proteinas con relaciones en pipelines downstream.
- Enriquecimiento de bases de datos internas: detectar menciones en documentacion clinica o preclinica en ingles y poblar campos estructurados.
- Preprocesado para modelos mayores: usar las menciones extraidas como contexto estructurado antes de pasar el texto a un LLM generativo para resumen o respuesta a preguntas.
- Despliegue en entornos con recursos limitados: al caber en CPU y ocupar 0,3 GB, permite ejecutar NER biomedico en portatiles, contenedores pequenos o entornos sin GPU.
- Filtrado y triaje de documentos: identificar rapidamente articulos o pasajes que mencionan genes/proteinas de interes antes de un analisis mas costoso.

## Benchmarks y rendimiento

Evaluacion sobre CRAFT v3.1.3, 12 articulos retenidos, 858 pasajes, 3.914 menciones anotadas. F1 de span exacto, umbral 0,8. Datos declarados por el autor (no verificados).

| Modelo | Precision | Recall | F1 |
|---|---:|---:|---:|
| OpenMed GLiNER2.5 ProteinMentions Small v2 (umbral 0,8) | 77,68 | 63,57 | 69,92 |
| fastino/gliner2.5-small-v1 sin ajuste (umbral 0,65) | 42,24 | 40,24 | 41,21 |

El ajuste fino de OpenMed aporta +28,70 puntos de F1 (intervalo del 95%: +18,24 a +40,43, apareado). El autor advierte que es una evaluacion pequena (12 articulos, 858 pasajes), que ambos umbrales se eligieron sobre los mismos articulos y que no se usaron los articulos de test oficiales de CRAFT, por lo que las cifras no son comparables con resultados publicados de CRAFT.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 73,9 M de parametros y pesos safetensors de 0,3 GB, la inferencia en FP32 ronda los 0,3 GB y en FP16 aproximadamente 0,15 GB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) es mas que suficiente y acelera el procesamiento por lotes.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU (portatiles, contenedores, CI).
- Opciones de despliegue: SDK OpenMed (`pip install -U "openmed[gliner2]"`, OpenMed 3.2+) mediante `analyze_text`; soporte de `device="cuda"` para GPU. No se documentan en la informacion disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en CRAFT (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMed GLiNER2.5 ProteinMentions Small v2 | 73,9 M | no disponible | 69,92 | Apache-2.0 | Hugging Face (OpenMed) |
| fastino/gliner2.5-small-v1 (base, sin ajuste) | 73,9 M | no disponible | 41,21 | no disponible | Hugging Face (fastino) |
| Otros NER biomedicos especializados (p. ej. modelos BERT biomedical) | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es con el modelo base, sobre el que el ajuste mejora en +28,70 puntos de F1. No se dispone de datos de benchmarks de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el modelo esta entrenado y evaluado exclusivamente en texto biomedico en ingles.
- Una unica etiqueta: solo extrae `gene or protein`; no distingue genes de proteinas ni cubre otras entidades (enfermedades, farmacos, etc.).
- Evaluacion de desarrollo, no de test sellado: 12 articulos y 858 pasajes, con umbrales elegidos sobre los mismos datos; el intervalo de confianza es amplio y las cifras no son comparables con resultados publicados de CRAFT.
- Riesgo de alucinacion de spans: como extractor, puede proponer menciones incorrectas o limites de span erroneos; el recall (63,57) indica que se pierden menciones reales.
- Rendimiento sensible al umbral: bajar `confidence_threshold` aumenta el recall a costa de precision; hay que calibrarlo por caso de uso.
- Dependencia de la formulacion del prompt: la etiqueta debe mantenerse como `gene or protein`; cambiarla puede degradar el rendimiento.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del corpus CRAFT para usos derivados.
- No apto para generacion de texto, razonamiento, codigo ni tareas generativas; es un modelo de token-classification.
- Para produccion en dominios distintos de CRAFT (por ejemplo, notas clinicas reales) se recomienda validacion adicional, ya que el entrenamiento se hizo sobre articulos cientificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/GLiNER2.5-ProteinMentions-Small-v2
- Modelo base: https://huggingface.co/fastino/gliner2.5-small-v1
- Organizacion OpenMed: https://huggingface.co/OpenMed
- SDK OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- Paquete OpenMed en PyPI: https://pypi.org/project/openmed/
- Corpus CRAFT: https://github.com/lhunter-lab/CRAFT
- OpenMed en X: https://x.com/OpenMed_AI
