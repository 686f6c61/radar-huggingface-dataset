# vultr/VultronRetrieverPrime-Qwen3.5-8B-v2

## Resumen

VultronRetrieverPrime-Qwen3.5-8B-v2 es un recuperador visual de documentos de tipo late-interaction (estilo ColBERT) desarrollado por Vultr. A diferencia de los recuperadores textuales clasicos, puntua paginas de documento directamente desde su imagen renderizada, capturando layout, tablas, graficos y texto de forma conjunta. Es la segunda version del modelo insignia de la familia VultronRetriever, que se completa con las variantes Core (4,5B) y Flash (0,8B).

La v2 introduce dos cambios tecnicos principales respecto a la v1: pasa de multi-vectores de 320 dimensiones a 4096, y ejecuta sus capas de atencion completa de forma bidireccional. El modelo parte de Qwen/Qwen3.5-9B, cuenta con 8.409.476.336 parametros reales (etiquetado comercialmente como 8B) y ocupa aproximadamente 17 GB en bf16, por lo que cabe en una sola GPU.

Su relevancia actual radica en que compite en la parte alta del leaderboard ViDoRe V3 con 67,46 de nDCG@10 medio sobre las 8 tareas publicas, por delante de alternativas como EVIE-8B (66,45) o microsoft-embedding-1-large (66,24), y con soporte para seis idiomas. Ademas, permite truncar los vectores a 1024 o 256 dimensiones con perdida minima de calidad, lo que reduce el indice hasta 16 veces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con late interaction (ColBERT-style, ColQwen3.5) y atencion bidireccional en capas de atencion completa |
| Parametros totales | 8.409.476.336 (8,4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1792 tokens visuales por pagina |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; el truncado dimensional de embeddings no es cuantizacion de pesos) |
| Idiomas soportados | Ingles, frances, aleman, espanol, italiano y portugues |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de late interaction multi-vector: en lugar de producir un unico embedding por documento, genera un conjunto de vectores por pagina (hasta 1792 tokens visuales) y calcula la similitud mediante MaxSim contra los vectores de la consulta. La innovacion de la v2 es doble: multi-vectores de 4096 dimensiones (frente a 320 en la v1) y atencion bidireccional en las capas de atencion completa, lo que permite que cada token visual atienda a todo el contexto de la pagina. Se trata de un model merge por bloques (per-block merge) sobre el modelo base Qwen/Qwen3.5-9B, con fine-tuning posterior.

Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La evaluacion se realizo con mteb 2.26.3 sobre los benchmarks ViDoRe V1, V2 y V3, y el entrenamiento y la evaluacion se ejecutaron en Vultr Cloud. Una propiedad practica destacable es que los vectores pueden acortarse conservando las primeras N dimensiones y re-normalizando, lo que permite ajustar el tamano del indice en produccion sin reentrenar.

## Capacidades

- Recuperacion visual de documentos: puntua paginas renderizadas como imagen, incluyendo layout, tablas, graficos y texto.
- Recuperacion multimodal: combina senal visual y textual en una sola representacion multi-vector.
- Late interaction con MaxSim: scoring fino token a token entre consulta y pagina.
- Multilingue: consultas y documentos en ingles, frances, aleman, espanol, italiano y portugues.
- Vectores de dimension ajustable: 4096, 2048, 1024, 512 o 256 dimensiones con re-normalizacion.
- Integracion con sentence-transformers y con el ecosistema MTEB.
- No se documentan capacidades de generacion de texto, tool calling ni razonamiento agentico: es un modelo de retrieval, no un LLM generativo de proposito general.

## Casos de uso

- Busqueda documental empresarial: indexar contratos, informes y memorandos escaneados como imagenes de pagina y recuperarlos por consulta en lenguaje natural, aprovechando que el modelo lee tablas y layout sin necesidad de OCR previo.
- Recuperacion en informes financieros: las tareas Finance EN (72,62) y Finance FR (57,04) de ViDoRe V3 demuestran buen rendimiento en documentos financieros con tablas densas; util para analistas que buscan cifras concretas en informes anuales.
- Gestion documental de recursos humanos: con 70,00 en la tarea HR de V3, es adecuado para buscar politicas, nominas o expedientes en repositorios internos multilingues.
- Documentacion tecnica y cientifica: los resultados en Physics (53,54) y Computer Science (82,84) lo hacen util para buscar en papers, manuales tecnicos y documentacion de ingenieria.
- Cumplimiento normativo y sector farmaceutico: la tarea Pharma alcanza 71,0, lo que permite recuperar documentacion regulatoria y prospectos con estructura compleja.
- Despliegue con indice reducido: en escenarios con millones de paginas y presupuesto de almacenamiento limitado, truncar a 1024 dimensiones mantiene 67,17 de nDCG@10 en V3 con un indice cuatro veces menor.
- Busqueda multilingue transfronteriza: un unico indice sirve consultas en seis idiomas europeos, evitando pipelines separados por idioma.

## Benchmarks y rendimiento

Resultados nDCG x100 con mteb 2.26.3, embeddings de 4096 dimensiones y hasta 1792 tokens visuales por pagina.

ViDoRe V3 (nDCG@10, 8 tareas publicas):

| Industrial | Finance EN | Finance FR | Pharma | Energy | Physics | Computer Science | HR | Media |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 59,65 | 72,62 | 57,04 | 70,96 | 73,03 | 53,54 | 82,84 | 70,00 | 67,46 |

ViDoRe V1 (nDCG@5):

| ArxivQA | DocVQA | InfoVQA | ShiftProject | SynAI | SynEnergy | SynGov | SynHealth | TabFQuAD | TAT-DQA | Media |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 93,53 | 70,37 | 95,36 | 95,55 | 99,63 | 97,63 | 99,26 | 100,00 | 97,74 | 84,46 | 93,35 |

ViDoRe V2 (nDCG@5):

| BioMedical Lectures | ESG Reports HL | ESG Reports | Economics Reports | Media |
|---:|---:|---:|---:|---:|
| 70,98 | 79,24 | 73,08 | 68,35 | 72,91 |

Efecto del truncado dimensional (nDCG x100):

| Dimension | Tamano indice | V1 | V2 | V3 (8 publicas) |
|---:|---:|---:|---:|---:|
| 4096 | 1x | 93,35 | 72,91 | 67,46 |
| 2048 | 1/2 | 93,28 | 72,85 | 67,37 |
| 1024 | 1/4 | 93,29 | 73,06 | 67,17 |
| 512 | 1/8 | 93,14 | 73,13 | 66,79 |
| 256 | 1/16 | 92,73 | 71,80 | 66,40 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 17 GB en bf16 para los pesos; con overhead de activaciones y tokens visuales conviene prever 20-24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o cualquier GPU con 24 GB o mas (RTX 4090, RTX 3090) para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con 24 GB en bf16; en GPUs de 16 GB requeriria cuantizacion, no documentada en la informacion disponible.
- Opciones de despliegue: sentence-transformers como via principal; el pipeline visual-document-retrieval es compatible con el ecosistema MTEB. Soporte especifico de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste de indexacion crece con el numero de tokens visuales por pagina (hasta 1792) y con la dimension de los vectores; truncar a 256 dimensiones reduce el almacenamiento del indice 16 veces.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | ViDoRe V1 | ViDoRe V2 | ViDoRe V3 (8 publicas) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| VultronRetrieverPrime-Qwen3.5-8B-v2 | 8,4B | 4096 | 93,35 | 72,91 | 67,46 | Apache 2.0 |
| athrael-soju/ColQwen3.5-4.5B-v4 | 4,5B | 2048 | 93,09 | 69,78 | 67,14 | No disponible |
| tencent/EVIE-8B | 8,4B | 4096 | 92,90 | 74,12 | 66,45 | No disponible |
| Microsoft/microsoft-embedding-1-large | No disponible | 1024 | No disponible | No disponible | 66,24 | No disponible |
| tencent/EVIE-4.5B | 4,5B | 2048 | 92,86 | 72,92 | 65,88 | No disponible |
| VultronRetrieverPrime-Qwen3.5-8B (v1) | 8,4B | 320 | 92,08 | 68,18 | 64,72 | Apache 2.0 |

El modelo lidera la media de V3 entre los modelos publicos listados y gana en cuatro tareas individuales (Energy, Finance EN, Finance FR, Industrial, Physics). EVIE-8B obtiene mejor resultado en V2 (74,12 frente a 72,91) y en las tareas privadas de V3 (74,3 en Telecom).

## Limitaciones y advertencias

- Es un modelo de retrieval, no generativo: no produce respuestas ni texto, solo puntuaciones de similitud y rankings.
- Las dos tareas privadas de ViDoRe V3 (Nuclear y Telecom) estan pendientes de puntuacion por los mantenedores, por lo que la media sobre 10 tareas no esta confirmada.
- La tarea de Physics es el punto debil relativo (53,54), y Finance FR (57,04) e Industrial (59,65) quedan por debajo de 60.
- El truncado dimensional, aunque degrada poco, reduce calidad de forma monotona; 256 dimensiones cuesta 1,06 puntos de nDCG en V3.
- Riesgo de sesgo derivado del modelo base Qwen3.5-9B y de la composicion del dataset de entrenamiento, no documentada.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos en el ranking cuando el layout de la imagen es enganoso.
- Cobertura linguistica limitada a seis idiomas europeos; no se documenta soporte de otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y de los datos de entrenamiento.
- Soporte de despliegue en servidores de inferencia de alto rendimiento (vLLM, TGI) no documentado; la integracion probada es sentence-transformers.
- El modelo tiene muy poca traccion publica (98 descargas, 1 like en el momento de la consulta), lo que limita la validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vultr/VultronRetrieverPrime-Qwen3.5-8B-v2
- Resultados por tarea (mteb): https://huggingface.co/vultr/VultronRetrieverPrime-Qwen3.5-8B-v2/tree/main/results
- Variante Core 4.5B: https://huggingface.co/vultr/VultronRetrieverCore-Qwen3.5-4.5B
- Variante Flash 0.8B: https://huggingface.co/vultr/VultronRetrieverFlash-Qwen3.5-0.8B
- Version anterior (v1): https://huggingface.co/vultr/VultronRetrieverPrime-Qwen3.5-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Vultr Cloud: https://www.vultr.com
