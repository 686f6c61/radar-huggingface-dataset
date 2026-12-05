# tahamajs/bert-hamming-attention-sst2

## Resumen

`tahamajs/bert-hamming-attention-sst2` es un checkpoint de BERT-Base (110 millones de parametros) en el que el autor, Taha Majlesi, ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por un mecanismo denominado `hamming_attention`, perteneciente a su libreria NeuralOps. El modelo resultante se ha destilado a partir del `bert-base-uncased` original y se ha afinado para clasificacion binaria de sentimiento en la tarea SST-2 del benchmark GLUE, alcanzando un 89,33 % de exactitud en el conjunto de validacion.

El interes del checkpoint no reside en su rendimiento absoluto, sino en su caracter demostrativo: sirve como prueba empirica de que es posible reemplazar la atencion cuadratica estandar por una variante subcuadratica (complejidad efectiva O(N) u O(N log N)) manteniendo una exactitud razonable tras un proceso de destilacion de conocimiento. El autor reporta una recuperacion de +5,50 puntos porcentuales respecto al estudiante sin destilar (83,83 % → 89,33 %), quedando a 2,3 puntos del profesor original (91,63 %).

El repositorio es deliberadamente minimo: solo se publican los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), mientras que los pesos congelados del BERT base se inicializan en tiempo de carga desde el modelo original. Esta decision reduce el footprint de descarga pero exige `trust_remote_code=True` y la libreria `neuralops` para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion `hamming_attention` subcuadratica en las 12 capas |
| Parametros totales | 110 millones (heredados de bert-base-uncased) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (BERT-Base estandar soporta 512 tokens, aunque la model card no lo explicita) |
| Tipos de cuantizacion | FP16 para los pesos de atencion publicados; cuantizacion adicional no documentada |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB) + inicializacion remota de `bert-base-uncased` |
| Libreria | `neuralops` (requiere `trust_remote_code=True` en Transformers) |
| Tarea | Clasificacion de texto (sentimiento binario, SST-2) |
| Tamano del repo | 0,9 GB |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura BERT-Base estandar (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion, 110 millones de parametros) y sustituye el mecanismo de multi-head attention con softmax cuadratica por `hamming_attention`, una variante subcuadratica que el autor situa en complejidad efectiva O(N) u O(N log N) frente a O(N²). Los pesos del cuerpo base permanecen congelados; solo se entrenan y serializan los parametros de atencion y la cabeza de clasificacion.

El entrenamiento sigue el protocolo "Cached Representation Distillation" de NeuralOps, en dos etapas: primero una alineacion de subespacio oculto y despues una combinacion de KL sobre logits y entropia cruzada de tarea. El profesor es `bert-base-uncased` afinado en SST-2 y sus representaciones se cachean offline, de modo que no ocupa VRAM durante el entrenamiento del estudiante. La ejecucion fisica se realizo en una unica NVIDIA RTX 3090 de 24 GB: 215 pasos de optimizacion, 49,4 segundos de duracion, throughput efectivo de 35.668 tokens/s y un pico de VRAM de 9.193 MB. No se especifica el volumen de datos de entrenamiento mas alla del split estandar de SST-2 (GLUE), ni se documenta el uso de RLHF o DPO.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles, entrenada especificamente sobre SST-2.
- Generacion de texto: no soportada; el modelo es exclusivamente un clasificador de secuencias.
- Razonamiento, codigo y matematicas: no soportados como tareas nativas.
- Tool calling / function calling: no soportado.
- Capacidades de agente o razonamiento multi-paso: no soportadas.
- Capacidades multilingues: limitadas al ingles.
- Capacidad especial: atencion subcuadratica con complejidad teorica reducida, orientada a escenarios de secuencias largas o eficiencia computacional.

## Casos de uso

- Clasificacion de resenas de producto o reseñas de cine en ingles: el modelo esta afinado directamente sobre SST-2, por lo que es adecuado para sentimiento binario en dominios de opinion similares, con la ventaja de un footprint de descarga de solo ~55 MB frente a los ~450 MB del BERT completo.
- Investigacion sobre atencion subcuadratica: sirve como checkpoint de referencia reproducible para comparar `hamming_attention` con softmax estandar en tareas de clasificacion, dado que el autor documenta el protocolo de destilacion y la telemetria de entrenamiento.
- Moderacion de contenido basica: puede emplearse como filtro de polaridad en pipelines de moderacion de comentarios en ingles, siempre que se combine con heuristicas adicionales por su limitada cobertura de dominios.
- Prototipado rapido de clasificadores con NeuralOps: la API `load_pretrained_bert(attention_type="hamming_attention", ...)` permite reconstruir el modelo sobre BERT base en una linea, util para experimentar con variantes de atencion en entornos de investigacion.
- Benchmarking de eficiencia en hardware de consumo: al entrenarse en una RTX 3090 y requerir ~9 GB de VRAM en entrenamiento, es un candidato realista para laboratorios con GPUs consumer que quieran reproducir experimentos de destilacion.
- Docencia y divulgacion sobre destilacion de conocimiento: el par profesor/estudiante con metricas de exactitud y entropia cruzada documentadas lo convierte en un ejemplo didactico de KD en dos etapas.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Estudiante post-KD | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 83,83 % | 89,33 % | +5,50 pp |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,3275 | convergida |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: no disponible de forma explicita; al tratarse de BERT-Base (110 M parametros) en FP16, la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- VRAM de entrenamiento reportada: 9.193 MB de pico en una RTX 3090 de 24 GB durante la destilacion.
- GPU recomendadas: RTX 3090 (validada por el autor), RTX 4090, A100, H100 para entrenamiento; cualquier GPU consumer moderna para inferencia.
- Cabe en GPU consumer: si, incluidas GTX 1660, RTX 3060 y superiores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API `neuralops.hub.load_surgeried_model` o `neuralops.hub.bert_zoo.load_pretrained_bert`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: throughput de entrenamiento de 35.668 tokens/s en RTX 3090; latencia de inferencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-hamming-attention-sst2` | 110 M | no disponible | 89,33 % | MIT | Hugging Face |
| `bert-base-uncased` afinado en SST-2 (profesor) | 110 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | ~91 % (referencia publica) | Apache 2.0 | Hugging Face |
| `roberta-base` afinado en SST-2 | 125 M | 512 tokens | ~94-95 % (referencia publica) | MIT | Hugging Face |

La comparativa con DistilBERT y RoBERTa se basa en cifras publicas de referencia para SST-2 y no en una evaluacion directa realizada por el autor de este checkpoint; deben tomarse como orientativas.

## Limitaciones y advertencias

- El modelo solo realiza clasificacion binaria de sentimiento en ingles; no genera texto ni soporta otras tareas.
- La exactitud (89,33 %) queda 2,3 puntos por debajo del profesor BERT-Base (91,63 %) y probablemente por debajo de clasificadores SST-2 mas modernos como RoBERTa.
- Requiere `trust_remote_code=True` y la libreria `neuralops`, lo que anade una dependencia externa y superficie de ejecucion de codigo remoto en produccion.
- Los pesos publicados son solo de atencion y cabeza de clasificacion (~55 MB); el cuerpo base se descarga desde `bert-base-uncased` en tiempo de carga, lo que introduce una dependencia de red y de version del modelo base.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera de SST-2; el riesgo de alucinacion no aplica en sentido estricto al ser un clasificador, pero si el riesgo de clasificaciones erroneas en dominios distintos al de resenas de cine.
- La licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` esta bajo Apache 2.0, cuyos terminos deben respetarse igualmente.
- El checkpoint tiene un caracter marcadamente experimental (139 descargas, 0 likes en el momento de la consulta) y no se ha validado de forma independiente.
- No se documenta soporte para cuantizacion GGUF, vLLM ni otros runtimes de produccion, lo que limita su despliegue a entornos Python con `transformers` y `neuralops`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-hamming-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
