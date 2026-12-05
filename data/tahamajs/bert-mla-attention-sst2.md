# tahamajs/bert-mla-attention-sst2

## Resumen

`bert-mla-attention-sst2` es un checkpoint de `bert-base-uncased` en el que las 12 capas de atencion softmax cuadratica originales han sido sustituidas por el mecanismo `mla_attention` (Multi-head Linear Attention) de la libreria NeuralOps, y posteriormente destilado sobre la tarea SST-2 del benchmark GLUE. Lo desarrolla Taha Majlesi (usuario `tahamajs`) como parte del proyecto "Subquadratic Attention Zoo", un catalogo de variantes de atencion subcuadratica aplicadas a arquitecturas BERT preentrenadas.

El modelo resuelve un problema concreto de investigacion: comparar de forma empirica el coste en calidad de sustituir atencion cuadratica O(N^2) por atencion lineal O(N) o O(N log N) en un transformer ya entrenado, manteniendo el resto de pesos congelados. El resultado reportado es una exactitud del 89,22 % en SST-2 tras destilacion, frente al 91,63 % del profesor `bert-base-uncased` y el 75,57 % del estudiante antes de destilar.

Es relevante como referencia reproducible de destilacion de representaciones con coste cero de VRAM del profesor (cacheado offline), aunque su alcance es acotado: clasificacion binaria de sentimiento en ingles, sin generacion de texto ni capacidades de razonamiento general. El repositorio pesa 0,4 GB porque solo serializa los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), inicializando el resto desde el BERT base congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base con atencion `mla_attention` (subcuadratica) en las 12 capas |
| Parametros totales | ~110 M (BERT-base); pesos serializados: atencion + cabeza de clasificacion (~55 MB FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT-base estandar: 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 en los pesos de atencion; no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`), solo atencion + cabeza; base BERT descargado aparte |

## Arquitectura y entrenamiento

Se parte de `google-bert/bert-base-uncased` (12 capas, 110 M parametros, encoder bidireccional). Las matrices de atencion softmax de cada capa se reemplazan por el modulo `mla_attention` de NeuralOps, que segun la model card ofrece complejidad operativa efectiva O(N) u O(N log N) frente a O(N^2) de la MHA estandar. El resto de la red (embeddings, FFN, normalizaciones) permanece congelado y se inicializa dinamicamente desde el checkpoint original mediante el shim `modeling_neuralops_bert.py`, por lo que el repositorio solo almacena los pesos modificados.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol" en dos etapas: primero alineacion de representaciones ocultas en subespacio, despues KL sobre logits combinada con entropia cruzada de la tarea. El profesor se cachea offline, de modo que no ocupa VRAM durante el entrenamiento del estudiante. La ejecucion fisica se realizo en una NVIDIA GeForce RTX 3090 (24 GB, Ampere), con 271 pasos de optimizacion, 48,8 segundos de duracion total, throughput de 45 463,2 tokens/s y un pico de VRAM de 23 021 MB. El dataset es la particion de entrenamiento de SST-2 (GLUE) y la evaluacion se hace sobre las 872 muestras de validacion.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles, tarea SST-2.
- Clasificacion de secuencias cortas en general dentro del formato de entrada BERT (par de secuencias con token `[SEP]`).
- Atencion subcuadratica: el coste por capa crece de forma lineal o casi lineal con la longitud de secuencia, lo que en teoria permite procesar secuencias largas con menos memoria que la MHA cuadratica.
- No soporta generacion de texto: es un encoder con cabeza de clasificacion, no un modelo causal.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No soporta agentes ni modos de razonamiento explicito (no hay etiquetas think).
- Capacidades multilingues: no disponibles; solo ingles.
- No tiene vision, audio ni otras modalidades.

## Casos de uso

- Analisis de sentimiento en resenas de producto o reseñas de aplicaciones: el modelo devuelve una etiqueta binaria por secuencia con una exactitud medida del 89,22 % en SST-2, suficiente para paneles de monitorizacion de opinion a gran escala donde el coste por inferencia importa mas que la precision absoluta.
- Filtrado de comentarios en moderacion de comunidades: se puede usar como primera etapa barata que descarte contenido claramente positivo o negativo antes de pasar el resto a un modelo mayor, aprovechando el bajo coste de los pesos de atencion lineal.
- Investigacion sobre atencion subcuadratica: sirve como checkpoint de referencia reproducible para comparar `mla_attention` con otras variantes del Attention Zoo sobre la misma base y el mismo protocolo de destilacion.
- Destilacion de representaciones con VRAM limitada: el protocolo de cacheado offline del profesor permite reproducir el entrenamiento en una unica RTX 3090, util para laboratorios sin acceso a clusters grandes.
- Clasificacion de pares de frases en tareas tipo NLI o similaridad semantica: aunque solo se ha evaluado en SST-2, la cabeza de clasificacion y el formato de entrada de BERT permiten un fine-tuning rapido sobre otros datasets de GLUE.
- Benchmark interno de latencia y memoria: al sustituir solo la atencion, se puede medir el ahorro de memoria y tiempo por capa frente a `bert-base-uncased` manteniendo el resto de la red identica, lo que facilita atribuir diferencias al mecanismo de atencion.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-destilacion (`mla_attention`) | Modelo destilado |
|---|---:|---:|---:|
| Exactitud SST-2 | 91,63 % | 75,57 % | 89,22 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,3183 |
| Delta de exactitud frente al profesor | — | -16,06 pp | -2,41 pp |

Telemetria de entrenamiento reportada por el autor: 271 pasos, 48,8 s, 45 463,2 tokens/s, pico de 23 021 MB de VRAM en una RTX 3090. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el modelo completo en FP32 ocupa aproximadamente 440 MB (110 M parametros); en FP16, unos 220 MB. Cabe holgadamente en cualquier GPU consumer.
- Los pesos descargados del repositorio son solo ~55 MB (atencion y cabeza en FP16); el resto se carga desde `bert-base-uncased` en tiempo de ejecucion.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, T4, A10 o superior es mas que suficiente. Para lotes grandes, una A100 o H100 aporta margen pero no es necesaria.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050 y similares.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (via `AutoModelForSequenceClassification`), la API de alto nivel `neuralops.hub.bert_zoo.load_pretrained_bert` o `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo no encaja en esos servidores.
- Latencia y throughput: el autor reporta 45 463,2 tokens/s durante el entrenamiento en una RTX 3090, pero no se publican cifras de latencia de inferencia en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (exactitud) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `tahamajs/bert-mla-attention-sst2` | ~110 M | no disponible (BERT estandar: 512) | 89,22 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (fine-tuned SST-2) | ~110 M | 512 | 91,63 % (profesor reportado) | Apache 2.0 | Hugging Face, `transformers` estandar |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 | ~91 % (referencia publica habitual) | Apache 2.0 | Hugging Face, `transformers` estandar |
| `roberta-base` fine-tuned SST-2 | ~125 M | 512 | ~94-95 % (referencia publica habitual) | MIT | Hugging Face, `transformers` estandar |

La comparativa con DistilBERT y RoBERTa se basa en cifras publicas ampliamente citadas, no en una evaluacion directa del autor; conviene tratarlas como orientativas. La ventaja diferencial de este checkpoint no es la exactitud sino la mecanica de atencion subcuadratica y el formato de pesos modular.

## Limitaciones y advertencias

- Solo ingles: cualquier uso en castellano u otros idiomas carece de garantias y probablemente degrade mucho la exactitud.
- Tarea unica: entrenado y evaluado exclusivamente en SST-2 (clasificacion binaria de sentimiento); no es un modelo de proposito general ni genera texto.
- Exactitud inferior al profesor en 2,41 puntos porcentuales; para aplicaciones donde la precision sea critica, conviene usar el BERT base original o un modelo mayor.
- Requiere `trust_remote_code=True` y ejecuta codigo remoto (`modeling_neuralops_bert.py`); hay que auditar ese codigo antes de desplegarlo en produccion.
- Dependencia de la libreria `neuralops` y de la descarga separada de `bert-base-uncased`; no es un checkpoint autocontenido al uso.
- Riesgo de alucinacion: bajo en el sentido generativo (no genera texto), pero puede producir clasificaciones erroneas con alta confianza en dominios alejados de SST-2 (resenas de pelicula).
- Sesgos: heredados del corpus de BERT base y de SST-2; no se documenta ninguna evaluacion de sesgo en la model card.
- La model card no documenta el comportamiento con secuencias largas pese a la motivacion subcuadratica; no hay evidencia publicada de que el ahorro de complejidad se traduzca en mejor calidad a contextos largos.
- Licencia MIT: permite uso comercial, pero el modelo base `bert-base-uncased` esta bajo Apache 2.0, cuyos terminos tambien aplican.
- Repositorio con 0 likes y 124 descargas en el momento de la consulta: ecosistema muy pequeno, sin validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-mla-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del repositorio NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE / SST-2: https://huggingface.co/datasets/glue
