# tahamajs/bert-nystrom-attention-sst2

## Resumen

`tahamajs/bert-nystrom-attention-sst2` es un checkpoint de clasificacion de secuencias derivado de `bert-base-uncased` en el que se han sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por un mecanismo de atencion Nystrom de complejidad subcuadratica (O(N) u O(N log N) efectivos frente a O(N^2)). Lo desarrolla Taha Majlesi dentro del proyecto NeuralOps, una libreria que agrupa variantes de atencion eficiente aplicadas a arquitecturas BERT preentrenadas.

El modelo esta ajustado y destilado sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles) mediante el protocolo Cached Representation Distillation de NeuralOps, que evita reservar VRAM para el modelo profesor almacenando las representaciones offline. El entrenamiento se ejecuto en una unica NVIDIA RTX 3090 de 24 GB en 49,6 segundos y 221 pasos de optimizacion.

Su relevancia es fundamentalmente metodologica: demuestra que es posible reemplazar la atencion cuadratica de un BERT-Base por una variante Nystrom y recuperar buena parte del rendimiento del profesor original (87,73 % de accuracy frente a 91,63 % del profesor) con un coste de entrenamiento minimo. El repositorio solo distribuye los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion Nystrom subcuadratica en las 12 capas |
| Parametros totales | ~110 M (heredados de bert-base-uncased; el repo solo almacena los pesos de atencion y la cabeza) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de bert-base-uncased) |
| Tipos de cuantizacion | FP16 (pesos de atencion serializados en `attention_weights.safetensors`); no se documentan otras |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (atencion en FP16) + carga del base BERT congelado desde `bert-base-uncased` |
| Libreria | neuralops (con `trust_remote_code=True` para Transformers) |
| Tarea | text-classification (SST-2, binaria) |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 768 dimensiones ocultas, 12 cabezas, ~110 M de parametros) y reemplaza la atencion multi-cabeza estandar por `nystrom_attention`, una aproximacion de bajo rango basada en landmarks que reduce la complejidad operativa de O(N^2) a O(N) u O(N log N). Los pesos base permanecen congelados y solo se entrenan los parametros de atencion y la cabeza de clasificacion, que se serializan por separado en `attention_weights.safetensors` en FP16.

El entrenamiento sigue el Cached Representation Distillation Protocol de NeuralOps en dos etapas: primero una alineacion de subespacio oculto y despues una combinacion de KL sobre logits y entropia cruzada de la tarea. Se ejecuto en una RTX 3090 (24 GB) durante 49,6 segundos, con 221 pasos de optimizacion, throughput efectivo de 36.507,5 tokens/s y un pico de VRAM de 7.854 MB. El profesor (BERT-Base original) no consume VRAM durante el entrenamiento porque sus representaciones se cachean offline.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre la tarea SST-2.
- Razonamiento de secuencia corta apoyado en representaciones BERT-Base congeladas.
- Atencion de complejidad subcuadratica, lo que reduce el coste computacional en secuencias largas frente a la atencion softmax estandar.
- Carga modular: el codigo remoto (`modeling_neuralops_bert.py`) inicializa los pesos base congelados y aplica los pesos de atencion destilados en tiempo de carga.
- No soporta tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles (el tokenizer y el preentrenamiento base son `uncased` en ingles).
- No es un modelo generativo: no produce texto libre, solo logits de clasificacion.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios: el modelo clasifica frases cortas en ingles con un 87,73 % de accuracy en SST-2, suficiente para filtrado y priorizacion de feedback a gran escala.
- Moderacion de contenido basica: como clasificador binario rapido para prefiltrar textos positivos/negativos antes de un revisor humano o de un modelo mayor.
- Enrutamiento de tickets de soporte: usar la polaridad del texto para dirigir quejas a colas prioritarias y comentarios neutros o positivos a colas estandar.
- Investigacion en atencion eficiente: sirve como referencia reproducible para comparar variantes de atencion subcuadratica (Nystrom, linear, etc.) sobre el mismo backbone y la misma tarea.
- Destilacion y experimentos de bajo coste: el protocolo Cached Representation Distillation permite reproducir el ajuste en una unica GPU consumer en menos de un minuto, util para iterar sobre variantes de atencion.
- Benchmarking de infraestructura: con 55 MB de pesos de atencion y carga modular sobre BERT-Base congelado, es un candidato ligero para pruebas de pipelines de despliegue o de carga remota con `trust_remote_code`.
- Docencia y divulgacion: ejemplo compacto de como sustituir un bloque de atencion en un transformer preentrenado sin reentrenar el modelo completo.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`nystrom_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 81,42 % | 87,73 % | +6,31 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,3874 | convergido |

Telemetria de entrenamiento (RTX 3090, 24 GB):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 49,6 s |
| Pasos de optimizacion | 221 |
| Throughput efectivo | 36.507,5 tokens/s |
| Pico de VRAM | 7.854 MB |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para el modelo completo (~110 M de parametros), ya que los pesos de atencion ocupan ~55 MB y el resto se carga desde `bert-base-uncased`.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una RTX 3090, pero la inferencia cabe en GPUs mucho menores.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API de NeuralOps (`load_pretrained_bert` o `load_surgeried_model`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado mediciones de inferencia; el throughput de 36.507,5 tokens/s corresponde al entrenamiento, no al serving.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-nystrom-attention-sst2` | ~110 M | 512 | 87,73 % | MIT | Hugging Face (repo propio) |
| `bert-base-uncased` (profesor) | ~110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| Variantes de atencion eficiente sobre BERT | ~110 M | 512 | no disponible | variable | variable |

La comparacion con otras variantes del Attention Zoo de NeuralOps no esta disponible en la informacion proporcionada. Frente al BERT-Base original, el modelo pierde 3,9 puntos de accuracy en SST-2 a cambio de una atencion de complejidad subcuadratica y un formato de pesos mucho mas ligero.

## Limitaciones y advertencias

- Solo clasifica sentimiento binario en ingles; no es un modelo generativo ni un asistente conversacional.
- Perdida de 3,9 puntos de accuracy respecto al profesor en SST-2 (87,73 % frente a 91,63 %), lo que puede ser relevante en produccion.
- Entropia cruzada de validacion superior a la del profesor (0,3874 frente a 0,2428), lo que indica menor calibracion de las probabilidades.
- Requiere `trust_remote_code=True` o la libreria NeuralOps para cargar el codigo remoto, lo que anade superficie de riesgo en despliegues.
- Los pesos distribuidos son solo de atencion y cabeza de clasificacion; el modelo completo depende de descargar `bert-base-uncased` por separado.
- No hay datos publicados sobre sesgos, robustez fuera de dominio ni comportamiento en textos largos (mas alla de 512 tokens).
- Aunque la licencia es MIT, el modelo base `bert-base-uncased` tiene su propia licencia (Apache 2.0) que conviene revisar antes de uso comercial.
- No se documentan cuantizaciones alternativas (GGUF, INT8, etc.) ni soporte en runtimes de serving estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-nystrom-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
