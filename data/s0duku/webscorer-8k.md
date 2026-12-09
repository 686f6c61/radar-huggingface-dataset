# s0duku/webscorer-8k

## Resumen

WebScorer-8K es un modelo de regresion escalar especializado en puntuar la calidad de documentos web con un valor continuo entre 0 y 10. Lo desarrolla el usuario independiente s0duku y se construye sobre Qwen/Qwen3-Embedding-0.6B mediante un ajuste fino con LoRA de rango 8 aplicado a las 28 capas del transformer base, cuyos pesos se fusionan en el checkpoint final. Su proposito no es generar texto ni mantener conversaciones, sino actuar como filtro de calidad en pipelines de seleccion de datos para preentrenamiento.

La relevancia practica del modelo reside en su tamano reducido (595,7 millones de parametros, aproximadamente 1,2 GB de repositorio) frente a los clasificadores LLM de mayor tamano que suelen emplearse para tareas equivalentes. Esto permite prefiltrar grandes volumenes de documentos antes de pasar un evaluador mas caro, reduciendo coste computacional en la curaccion de corpus. El modelo fue destilado a partir de las etiquetas generadas por un profesor Qwen3.8-27B-FP8 aplicando una rubrica fija, sobre un conjunto de 175.061 documentos etiquetados, con un maximo de 8.192 tokens de contexto por documento.

Soporta chino e ingles, se distribuye con licencia MIT y esta pensado exclusivamente para inferencia de puntuacion, no para generacion. Su arquitectura anade a la representacion del embedding una cabeza lineal que proyecta la ultima representacion no rellenada a un escalar, seguida de una sigmoide escalada por 10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-Embedding-0.6B (transformer decoder) + LoRA all-layer fusionado + LayerNorm + Linear(1024 → 1) + 10*sigmoid |
| Parametros totales | 595.779.585 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (entradas superiores se rechazan por defecto) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Embedding-0.6B, un transformer decoder de 28 capas. Durante el entrenamiento se aplico LoRA de rango 8 con alpha 16 y dropout 0,05 sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de las 28 capas. Para el release, los pesos LoRA se fusionan en el modelo base, de modo que la inferencia no requiere PEFT ni adaptadores. La cabeza de regresion toma la secuencia oculta final, selecciona el ultimo token no rellenado, aplica LayerNorm y una proyeccion lineal de 1024 a 1, y escala el resultado con 10*sigmoid para producir un valor entre 0 y 10. No hay fusion de caracteristicas multicapa ni encoder transformer bidireccional adicional.

El entrenamiento consistio en destilar una rubrica fija (prompt con SHA-256 `344a12f3...`) aplicada por un profesor Qwen3.8-27B-FP8 con temperatura 0 y modo de razonamiento desactivado, sobre 175.061 documentos: 156.866 de entrenamiento, 8.792 de validacion y 9.234 de test, agrupados por hostname (con el ID de documento como respaldo) para evitar fugas entre particiones. La longitud maxima de entrenamiento fue de 8.192 tokens. El modelo publicado es la variante de baja fuga seleccionada de un estudio de ablacion; se eligio la cabeza lineal frente a una alternativa MLP de ultimo token porque, aunque esta ultima lograba mayor recall en puntuaciones altas, dejaba pasar un 9,55% de documentos con puntuacion del profesor inferior a 5 frente a un 8,60% de la variante lineal. No se menciona uso de RLHF ni DPO; el paradigma es destilacion supervisada de etiquetas escalares.

## Capacidades

- Puntuacion de calidad de documentos web: devuelve un escalar continuo entre 0 y 10 por documento, no texto generativo.
- Clasificacion binaria implicita por umbral: permite filtrar documentos por encima o por debajo de un corte (por ejemplo, 5) para seleccion de datos.
- Procesamiento de documentos largos: acepta hasta 8.192 tokens por documento, suficiente para articulos y paginas extensas.
- Multilingue limitado a chino e ingles, los dos idiomas cubiertos por el dataset de entrenamiento.
- Extraccion de caracteristicas con cabeza de regresion: el modelo expone `logits` como puntuacion escalar a traves de `AutoModel` con codigo remoto.
- Integracion en pipelines de datos: incluye script CLI (`score_text.py`) que emite JSON por linea con indice, puntuacion y vista previa del texto.
- Compatibilidad con text-embeddings-inference y endpoints segun los tags del repositorio.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento; no es un modelo conversacional.

## Casos de uso

- Filtrado de corpus para preentrenamiento: el modelo puntua cada documento y permite descartar los que quedan por debajo de un umbral calibrado, reduciendo el ruido del corpus antes de alimentar un LLM. Su tamano de 0,6B permite procesar millones de documentos con coste bajo comparado con un clasificador de 27B.
- Precribado antes de un evaluador caro: se usa como primera etapa de un pipeline de dos niveles, donde solo los documentos con puntuacion alta pasan al evaluador grande, ahorrando inferencia del modelo de mayor tamano.
- Curacion de datasets bilingues chino-ingles: util en equipos que construyen corpus en estos dos idiomas y necesitan una senal de calidad homogenea y reproducible derivada de una rubrica fija.
- Monitorizacion de calidad de contenido web rastreado: al puntuar paginas de forma continua se pueden detectar degradaciones en la distribucion de calidad de un crawl y ajustar los umbrales de recoleccion.
- Ranking relativo de documentos dentro de un dominio: tras calibrar umbrales en un dominio concreto, el modelo ordena documentos por calidad relativa para tareas de seleccion o deduplicacion priorizada.
- Investigacion en seleccion de datos: como baseline reproducible para experimentos de data selection, dado que la rubrica del profesor y el dataset de etiquetas estan publicados y permiten replicar el proceso.
- Analisis de procedencia de contenido: deteccion de paginas de baja calidad (spam, contenido generado automaticamente, paginas de relleno) en conjuntos de datos web antes de su inclusion en un corpus.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el cohorte de validacion (8.792 documentos) y test retenido (9.234 documentos), separados por hostname/grupo:

| Split | MAE | Spearman | Within 1 | Recall >=7 | Recall >=8 | Fuga <5 a >=5 |
|---|---:|---:|---:|---:|---:|---:|
| Validacion | 0,69973 | 0,82836 | 76,13% | 48,08% | 24,63% | 8,83% |
| Test | 0,70428 | 0,82822 | 75,76% | 44,67% | 21,37% | 8,60% |

El autor compara con una variante MLP de ultimo token que alcanzo MAE de test 0,70111 y mayor recall en puntuaciones altas, pero con una fuga del 9,55% de documentos con puntuacion del profesor inferior a 5. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en bfloat16 (595,7M parametros mas overhead de activaciones para 8.192 tokens de contexto).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. El modelo es muy ligero y no requiere GPU de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas, e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por la cabeza de regresion en `modeling_webscorer.py`), script CLI `score_text.py`, y compatibilidad declarada con text-embeddings-inference y endpoints. No se documentan variantes GGUF ni soporte para llama.cpp u Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada. Por el tamano del modelo y la longitud de contexto, se espera throughput alto en GPU, pero no hay cifras publicadas.
- Requiere Transformers 4.51 o superior (probado con 5.17.0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WebScorer-8K | 595,7M | 8.192 tokens | Regresion de calidad web (0-10) | MIT | Hugging Face |
| Qwen/Qwen3-Embedding-0.6B (base) | 595,7M | no disponible | Embeddings de texto | no disponible | Hugging Face |
| Qwen3.8-27B-FP8 (profesor) | 27B (aproximado) | no disponible | LLM generativo usado como etiquetador | no disponible | no disponible |

No se dispone de informacion sobre otros clasificadores de calidad web comparables en la documentacion proporcionada. La comparacion mas directa es con su modelo base, que produce embeddings pero no puntuaciones de calidad calibradas, y con el profesor de 27B, que genera las etiquetas pero a un coste computacional muy superior.

## Limitaciones y advertencias

- La puntuacion reproduce una rubrica especifica de un profesor concreto, no una medida universal de calidad documental; puede no coincidir con criterios humanos o de otros dominios.
- El modelo fue entrenado con documentos de hasta 8.192 tokens; entradas superiores se rechazan por defecto y truncarlas puede alterar la puntuacion.
- Documentos largos, dominios no vistos, paginas con paywall y paginas con mucho JavaScript pueden desplazar la distribucion de puntuaciones.
- El umbral fijo de 5 puede requerir recalibracion para nuevas colecciones o dominios.
- La fuga de documentos de baja puntuacion se concentra en las puntuaciones del profesor 3 y 4, lo que implica que parte del contenido mediocre puede superar el corte.
- El dataset de etiquetas no es un estandar de oro adjudicado por humanos; las etiquetas provienen de destilacion de un profesor automatico.
- Solo cubre chino e ingles; otros idiomas no estan soportados.
- Debe usarse como asistencia, no como sustituto de revision humana, politica, licencia o seguridad.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio en el entorno de inferencia; conviene auditar `modeling_webscorer.py` antes de desplegar en produccion.
- No es un modelo generativo ni conversacional; no debe emplearse para tareas de generacion de texto, razonamiento o codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s0duku/webscorer-8k
- Dataset de etiquetas: https://huggingface.co/datasets/s0duku/scoreweb-qwen3.8-labels
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Informe de experimentos: experiments/REPORT.md (dentro del repositorio del modelo)
- Rubrica de referencia del profesor: reference/scoreweb-rubric-prompt.txt (dentro del repositorio del modelo)
