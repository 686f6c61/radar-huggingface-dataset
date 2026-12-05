# tahamajs/bert-progressive-token-pruning-sst2

## Resumen

`tahamajs/bert-progressive-token-pruning-sst2` es un checkpoint de BERT-Base (110M parametros) en el que el autor, Taha Majlesi, ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por un mecanismo denominado `progressive_token_pruning`, perteneciente a su libreria NeuralOps. El modelo resultante se ha destilado sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles) y se distribuye como pesos de atencion en FP16 (~55 MB) que se aplican sobre los pesos congelados de `bert-base-uncased`.

La propuesta es relevante porque explora atencion subcuadratica (complejidad efectiva O(N) u O(N log N) frente a O(N^2)) manteniendo practicamente intacta la precision del profesor: 91,51% de accuracy frente al 91,63% del BERT-Base original, una perdida de solo 0,11 puntos. La destilacion se realizo con el protocolo "Cached Representation Distillation" de NeuralOps, que evita asignar VRAM al modelo profesor mediante cacheado offline de representaciones, y se ejecuto fisicamente en una unica RTX 3090 de 24 GB.

Se trata de un artefacto de investigacion acotado: no es un modelo generativo ni un modelo de proposito general, sino un clasificador de sentimiento especializado con un pipeline `text-classification`, licencia MIT y un unico idioma soportado (ingles). Su interes esta en la arquitectura y en la metodologia de destilacion mas que en su uso como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion `progressive_token_pruning` (subcuadratica) en las 12 capas |
| Parametros totales | 110M (base BERT-Base) + cabeza de clasificacion; los pesos distribuidos son solo de atencion + cabeza (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (hereda la de `bert-base-uncased`, 512 tokens, aunque no se explicita en la model card) |
| Tipos de cuantizacion | FP16 en los pesos publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, atencion + cabeza); requiere `trust_remote_code=True` o la libreria `neuralops` |
| Libreria | `neuralops` |
| Modelo base | `google-bert/bert-base-uncased` (congelado) |
| Dataset de evaluacion | GLUE / SST-2 (split de validacion, 872 muestras) |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atencion multi-cabeza estandar por `progressive_token_pruning`, un mecanismo de atencion subcuadratica que reduce la complejidad operativa efectiva a O(N) u O(N log N) mediante poda progresiva de tokens. Los pesos base de BERT permanecen congelados; solo se entrenan y serializan los parametros de atencion y la cabeza de clasificacion, lo que explica el reducido tamano de descarga (~55 MB frente a los ~450 MB del BERT completo). Un shim de codigo remoto (`modeling_neuralops_bert.py`) inicializa los pesos base desde `bert-base-uncased` y aplica los parametros destilados en tiempo de carga.

El entrenamiento siguio el protocolo "Cached Representation Distillation" de NeuralOps en dos etapas: primero una alineacion de subespacio oculto (Stage 1) y despues una combinacion de KL sobre logits y entropia cruzada de tarea (Stage 2). La destilacion se ejecuto en una NVIDIA GeForce RTX 3090 (24 GB) durante 59,6 segundos, con 176 pasos de optimizacion, un throughput efectivo de 24.172,8 tokens/s y un pico de VRAM de 7.934 MB. El autor destaca que la asignacion de VRAM al profesor es cero gracias al cacheado offline de representaciones.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles sobre texto corto, formato SST-2.
- Razonamiento limitado a la tarea de clasificacion; no es un modelo generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue: unicamente ingles.
- No dispone de modo thinking, vision ni audio.
- Inferencia estandar via `AutoModelForSequenceClassification` con `trust_remote_code=True` o via la API `neuralops.hub`.

## Casos de uso

- Clasificacion de resenas de producto en ingles: el modelo devuelve una etiqueta binaria de sentimiento por resena; adecuado por su precision cercana al BERT-Base original (91,51%) y su baja huella de memoria.
- Moderacion de comentarios en foros angloparlantes: filtrado rapido de tono negativo en pipelines de alto volumen, donde la atencion subcuadratica reduce el coste por secuencia en entradas largas.
- Analisis de sentimiento en redes sociales: procesamiento por lotes de tweets y posts cortos en ingles con un clasificador ligero que cabe holgadamente en una GPU de consumo.
- Investigacion en atencion eficiente: punto de partida reproducible para comparar `progressive_token_pruning` frente a atencion cuadratica en tareas GLUE, con pesos de solo 55 MB faciles de versionar.
- Docencia y experimentacion con destilacion: ejemplo completo de destilacion en dos etapas con cacheado offline de representaciones y telemetria de entrenamiento documentada.
- Preetiquetado en pipelines de anotacion: generacion de etiquetas iniciales de sentimiento para revision humana en corpus ingleses, reduciendo el esfuerzo de anotacion manual.
- Evaluacion comparativa de mecanismos de atencion: referencia para medir el impacto de la poda de tokens en precision y coste computacional dentro de la suite NeuralOps.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Estudiante destilado | Delta |
|---|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63% | 91,63% | 91,51% | -0,11% |
| Entropia cruzada de validacion | 0,2428 | no calibrado | 0,2997 | convergido |

Telemetria de entrenamiento (RTX 3090, 24 GB):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 59,6 s |
| Pasos de optimizacion | 176 |
| Throughput efectivo | 24.172,8 tokens/s |
| Pico de VRAM | 7.934 MB |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo solo se evalua en SST-2.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ronda los 220 MB de pesos base mas ~55 MB de atencion; en la practica cabe en cualquier GPU con 1-2 GB libres. El pico documentado de 7.934 MB corresponde al entrenamiento, no a la inferencia.
- GPU recomendadas: cualquier GPU moderna; el autor valido el entrenamiento en una RTX 3090. Para inferencia basta una GTX 1650, RTX 3060 o superior.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer con al menos 2 GB de VRAM, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API `neuralops.hub` (`load_pretrained_bert` o `load_surgeried_model`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; el throughput de 24.172,8 tokens/s corresponde al entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-progressive-token-pruning-sst2` | 110M (atencion + cabeza ~55 MB) | no disponible (base BERT: 512) | 91,51% | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 110M | 512 | 91,63% (segun la model card) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| `roberta-base` fine-tuned en SST-2 | 125M | 512 | no disponible en la informacion proporcionada | MIT | Hugging Face |

La comparativa se limita al profesor, del que el modelo hereda arquitectura y resultados; no se han aportado datos de otros clasificadores SST-2 en la informacion disponible.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en clasificacion binaria de sentimiento en ingles; no sirve para generacion, codigo, matematicas ni otras tareas.
- Solo se ha evaluado en SST-2; no hay evidencia de generalizacion a otros dominios o idiomas.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificaciones erroneas en textos fuera de distribucion (ironia, sarcasmo, dominio juridico o tecnico).
- Sesgos: al derivar de `bert-base-uncased` y entrenarse en SST-2 (resenas de cine), puede heredar sesgos del corpus y del profesor.
- La licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` mantiene su propia licencia Apache 2.0, que debe respetarse.
- Requiere `trust_remote_code=True` o la libreria `neuralops`, lo que implica ejecutar codigo remoto del autor; conviene auditar `modeling_neuralops_bert.py` antes de usarlo en produccion.
- El checkpoint no incluye los pesos base completos: depende de la descarga de `bert-base-uncased` en tiempo de carga, lo que anade una dependencia de red y de version.
- La model card no documenta la longitud de contexto efectiva del mecanismo de poda ni el comportamiento con secuencias largas.
- Proyecto con muy poca traccion (0 likes, 108 descargas en el momento de la consulta) y un unico autor; no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-progressive-token-pruning-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE: https://huggingface.co/datasets/glue
- Dataset SST-2: https://huggingface.co/datasets/sst2
