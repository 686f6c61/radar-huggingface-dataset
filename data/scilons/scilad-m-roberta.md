# scilons/SciLaD-M-roberta

## Resumen

SciLaD-M-roberta es un codificador (encoder) basado en la arquitectura RoBERTa-base, entrenado desde cero por el equipo scilons sobre el subconjunto en ingles del corpus cientifico SciLaD. Con 124,7 millones de parametros, utiliza el tokenizador original de `FacebookAI/roberta-base` en lugar de uno propio, lo que lo convierte en un sustituto directo (drop-in) en pipelines que ya tokenizan con RoBERTa.

El modelo resuelve tareas de procesamiento del lenguaje cientifico mediante ajuste fino supervisado: reconocimiento de entidades nombradas (biomedicas y de ciencias de la computacion), extraccion PICO, clasificacion de relaciones, intencion de citas, clasificacion de campo de investigacion y analisis de dependencias, ademas de relleno de tokens enmascarados (`fill-mask`) y generacion de embeddings contextuales. Su publicacion permite separar el efecto del corpus de entrenamiento del efecto del vocabulario, al coexistir con el hermano `SciLaD-M-custom`, que emplea un tokenizador entrenado especificamente sobre SciLaD.

Es relevante por su especializacion exclusiva en el dominio cientifico y por su licencia pormissiva Apache 2.0, pero conviene tener presente que el Hub registra un volumen de descargas muy bajo (22 descargas) y ningun "like", y que todos los resultados de benchmarks declarados en la model card estan marcados como no verificados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder, masked language model) |
| Parametros totales | 124.698.201 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PyTorch), libreria transformers |

## Arquitectura y entrenamiento

La arquitectura es la de RoBERTa-base: un encoder transformer bidireccional con objetivo de modelado de lenguaje enmascarado (masked language modeling), entrenado en este caso desde cero en lugar de continuar el preentrenamiento de un modelo previo. La variante `SciLaD-M-roberta` mantiene el tokenizador original de `FacebookAI/roberta-base` para aislar el efecto del corpus frente al del vocabulario y garantizar compatibilidad directa con pipelines existentes.

El entrenamiento utiliza el split en texto plano limpio en ingles del corpus SciLaD, publicado como `scilons/SciLaD-all-text-v1`: 10,99 millones de publicaciones cientificas y 68,7 mil millones de tokens (media de unos 6.000 tokens por documento). Las fuentes se recolectaron mediante un pipeline integramente abierto: instantanea de Unpaywall (14 de junio de 2023) convertida con Grobid, arXiv transformado con LaTeXML y PMC/PLOS procesados con Pub2TEI. El filtrado incluye deteccion de idioma con fastText (umbral ponderado de 0,8 para ingles), heuristicas de calidad Gopher y deduplicacion casi exacta con MinHash (5-gramas, 112 funciones hash, umbral de Jaccard del 75 %) mediante Datatrove. La informacion disponible no detalla hiperparametros de optimizacion, numero de pasos ni si hubo etapas de ajuste por instrucciones.

## Capacidades

- Modelado de lenguaje enmascarado (`fill-mask`): relleno de tokens enmascarados en texto cientifico en ingles.
- Embeddings contextuales para recuperacion, similitud y agrupamiento (clustering) de documentos cientificos.
- Ajuste fino para reconocimiento de entidades nombradas (NER), orgánulos y enfermedades en contexto biomedico.
- Extraccion de componentes PICO (poblacion, intervencion, comparacion, resultado) en abstracts de ensayos clinicos.
- Clasificacion de relaciones entre entidades quimicas y proteinas, y relaciones entre entidades cientificas.
- Clasificacion de intencion de citas y clasificacion del campo de investigacion de un articulo.
- Analisis de dependencias (dependency parsing) con cabeza etiquetada.
- Sustitucion directa en pipelines que ya usen tokenizacion RoBERTa.
- No soporta generacion de texto, seguimiento de instrucciones, tool calling ni razonamiento conversacional al no ser un modelo generativo.

## Casos de uso

- Extraccion de entidades biomedicas en literatura: ajustando `AutoModelForTokenClassification` sobre corpus como BC5CDR o NCBI-disease se pueden detectar enfermedades, farmacos y entidades quimicas con un F1 declarado de 96,54 y 91,63 respectivamente, integrándolo en flujos de mineria de hallazgos clinicos.
- Revisiones sistematicas con extraccion PICO: clasificar abstracts de ensayos clinicos en componentes Poblacion, Intervencion, Comparacion y Resultado (F1 de 78,47 en EBM-NLP) para automatizar la construccion de tablas de evidencia.
- Analisis de bibliografia e intencion de citas: identificar por que se cita un articulo (antecedente, apoyo, contraste) con F1 de 80,75 en SciCite, util para monitorizar como se difunden resultados en un campo.
- Clasificacion de articulos por campo de investigacion: etiquetar automaticamente publicaciones nuevas sobre un corpus tipo MAG (F1 de 73,59) para alimentar indices tematicos y sistemas de recomendacion de literatura.
- Deteccion de relaciones quimica-proteina: ajustando para clasificacion de secuencias sobre ChemProt (F1 micro de 82,64) para enriquecer bases de conocimiento farmacologicas.
- Ajuste de modelos NER sobre una base pretraining cientifica específica: partir de este encoder en lugar de un RoBERTa generalista para tareas de NER o chunking en articulos tecnicos con vocabulario especializado.
- Sustitucion directa en produccion: al emplear el tokenizador RoBERTa estandar, se puede reemplazar un `roberta-base` existente sin cambiar el pipeline de tokenizacion si el caso de uso es texto cientifico en ingles.
- Generacion de embeddings para busqueda y agrupamiento: usar las representaciones de contexto para agrupar articulos por temas o filtrar candidatos en un sistema de recuperacion semantica.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (todos marcados como no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Named Entity Recognition | BC5CDR | F1 (macro) | 96,54 |
| Named Entity Recognition | JNLPBA | F1 (macro) | 93,50 |
| Named Entity Recognition | NCBI-disease | F1 (macro) | 91,63 |
| Named Entity Recognition | SciERC | F1 (macro) | 42,49 |
| PICO Extraction | EBM-NLP | F1 (macro) | 78,47 |
| Relation Classification | ChemProt | F1 (micro) | 82,64 |
| Relation Classification | SciERC-rel | F1 (macro) | 72,10 |
| Citation Intent Classification | ACL-ARC | F1 (macro) | 59,08 |
| Paper Field Classification | MAG | F1 (macro) | 73,59 |
| Citation Intent Classification | SciCite | F1 (macro) | 80,75 |
| Dependency Parsing | GENIA | LAS | 53,23 |
| Dependency Parsing | GENIA | UAS | 58,57 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en una tabla unificada por parte del autor.

## Requisitos de hardware

- Modelo de 124,7 M de parametros: en precision FP32 (unos 500 MB de pesos) cabe en cualquier GPU consumer, incluidas GTX 1060/1660 y superiores; en FP16 o BF16 (unos 250 MB) cabe inclusive en iGPU o en CPU.
- VRAM estimada: alrededor de 0,5 GB en FP32, 0,25 GB en FP16/BF16 para inferencia en modo fill-mask con lotes pequenos; el ajuste fino con `AutoModelForTokenClassification` y lotes pequenos tipicamente requiere entre 1 y 4 GB adicionales segun secuencia y batch.
- GPU recomendadas: cualquiera moderada (RTX 3060 12 GB, RTX 4090, A100, H100) sirve para entrenamiento; la inferencia y el ajuste fino se pueden ejecutar en RTX 3060 o incluso en T4 con batch pequeno.
- Despliegue: `transformers` de Hugging Face es la opcion natural; para alto throughput en produccion se puede servir con TorchServe o convertirse a ONNX; vLLM no aplica de forma estandar a encoders (es un motor pensado para generacion), y llama.cpp/Ollama no publican variante GGUF oficial en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SciLaD-M-roberta | 124,7 M | No disponible | Apache-2.0 | Hugging Face (22 descargas) | Tokenizador RoBERTa original; F1 MACRO de hasta 96,54 en BC5CDR segun autor |
| SciLaD-M-custom | No disponible | No disponible | Apache-2.0 (mismo autor) | Hugging Face (`scilons/SciLaD-M-custom`) | Variante hermana con tokenizador entrenado sobre SciLaD; segun el autor obtiene puntuacion media ligeramente superior |
| SciBERT / BioBERT | ~110 M | Tipicamente 512 tokens | Variadas (MIT, Apache-2.0) | Hugging Face | Encoders cientificos/biomedicos establecidos con evaluaciones ampliamente replicadas |

Los modelos comparables citados se mencionan como referencia de categoria; no se dispone de datos cuantitativos en la informacion proporcionada para construir comparaciones numericas directas.

## Limitaciones y advertencias

- Es un encoder, no un modelo generativo: no sirve para generacion de texto, instrucciones ni dialogos con turnos.
- Los resultados de benchmarks publicados en la model card estan marcados como `verified: false`; se declaran por el autor y no cuentan por tanto con verificacion independiente.
- El modelo solo esta entrenado en ingles; el rendimiento en otros idiomas no esta garantizado ni documentado.
- Sesgos: al entrenarse sobre literatura de acceso abierto con sesgo hacia idiomas de publicacion y editoriales concretas (Unpaywall, arXiv, PMC/PLOS), puede heredar sesgos de tematica, area geografica y terminologia.
- Riesgo de alucinacion: en `fill-mask` el modelo puede proponer continuaciones plausibles de tokens enmascarados incluso cuando el contexto es ambiguo o la evidencia es insuficiente; no es fiable como fuente factual sin verificacion.
- Uso clinico: la propia model card recomienda no usar en contextos de alto riesgo clinico o diagnostico sin validacion adicional.
- Licencia Apache-2.0: permite uso comercial y modificaciones, pero conviene revisar las condiciones del dataset subyacente si se distribuye el modelo en productos; no se detallan restricciones adicionales en la informacion disponible.
- Advertencia de produccion: el numero de descargas registrado es muy bajo (22), por lo que el nivel de adopcion y validacion comunitaria es escaso.
- La longitud de contexto no se detalla en la informacion proporcionada; al derivar de RoBERTa-base, los usuarios deben comprobarla empiricamente antes de fijar la longitud maxima de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scilons/SciLaD-M-roberta
- Modelo hermano con tokenizador propio: https://huggingface.co/scilons/SciLaD-M-custom
- Dataset de entrenamiento: https://huggingface.co/datasets/scilons/SciLaD-all-text-v1
- Paper SciLaD (arXiv 2512.11192): https://arxiv.org/abs/2512.11192
- Paper Gopher (PubMed). 2021 (arXiv 2112.11446): https://arxiv.org/abs/2112.11446
- Grobid: https://github.com/kermitt2/grobid
- Datatrove: https://github.com/huggingface/datatrove
