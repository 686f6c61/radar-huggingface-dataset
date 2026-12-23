# tahamajs/bert-eat-sst2

## Resumen

`tahamajs/bert-eat-sst2` es un checkpoint de clasificacion binaria de sentimiento derivado de `bert-base-uncased` (110 millones de parametros) en el que el autor ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `eat`, una atencion subcuadratica con complejidad efectiva O(N) u O(N log N) procedente de la libreria NeuralOps. El modelo se ha entrenado y evaluado sobre la tarea SST-2 del benchmark GLUE mediante un protocolo de destilacion por representaciones en cache (alineamiento de subespacio oculto y KL de logits) ejecutado en una unica RTX 3090 de 24 GB.

Su relevancia practica no esta en el rendimiento bruto —iguala practicamente al profesor, con un 91,40 % de accuracy frente al 91,63 % de `bert-base-uncased`— sino en el formato de serializacion: el repositorio solo publica los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), mientras que los pesos base congelados se reconstruyen al vuelo desde `bert-base-uncased` mediante codigo remoto (`trust_remote_code=True`). Es, por tanto, una pieza de investigacion sobre atencion subcuadratica y destilacion modular, no un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion subcuadratica `eat` en las 12 capas |
| Parametros totales | 110 M (base BERT-Base) mas cabeza de clasificacion; checkpoint publicado ~55 MB en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, 512 tokens, no confirmada en la model card) |
| Tipos de cuantizacion | FP16 en el checkpoint publicado; no se documentan otras |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`), serializacion `attention_only_fp16` |
| Libreria | `neuralops` (con shim de codigo remoto `modeling_neuralops_bert.py`) |
| Tarea / pipeline | `text-classification` (clasificacion binaria de sentimiento, SST-2) |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atencion multi-cabeza estandar (O(N²)) por el mecanismo `eat` de NeuralOps, con escalado subcuadratico declarado O(N) u O(N log N). El resto de la pila —embeddings, capas feed-forward, normalizacion— permanece congelado y se inicializa desde el checkpoint original de BERT en tiempo de carga, de modo que el repositorio solo almacena los parametros de atencion entrenados y la cabeza de clasificacion en FP16.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": una primera etapa de alineamiento de subespacio en el espacio oculto y una segunda etapa con perdida KL sobre logits mas entropia cruzada de la tarea. El profesor es `bert-base-uncased` afinado en SST-2 y se usa sin asignar VRAM adicional, ya que las representaciones se cachean offline. La ejecucion fisica se realizo en una NVIDIA GeForce RTX 3090 de 24 GB (Ampere, Tensor Cores activos) durante 48 segundos, con 208 pasos de optimizacion, un throughput efectivo de 35 525,4 tokens/s y un pico de VRAM de 13 512 MB.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2.
- Inferencia con la API estandar de Hugging Face (`AutoModelForSequenceClassification` con `trust_remote_code=True`) y tokenizador de `bert-base-uncased`.
- Carga modular mediante la API de alto nivel de NeuralOps (`load_pretrained_bert` con `attention_type="eat"`, `task="sequence-classification"`, `hf_org="tahamajs"`) y `load_surgeried_model`.
- Mecanismo de atencion subcuadratico que reduce el coste asintotico frente a la atencion cuadratica de BERT estandar.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, modo thinking ni multilingue.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una etiqueta binaria por secuencia y puede servir como linea base para comparar mecanismos de atencion subcuadratica frente a BERT estandar en un mismo corpus.
- Investigacion sobre atencion subcuadratica: permite evaluar el impacto de sustituir MHA por `eat` en un modelo de referencia bien conocido, con un delta de accuracy medido de solo -0,23 puntos frente al profesor.
- Destilacion con presupuesto reducido de VRAM: el protocolo de representaciones en cache evita mantener el profesor en GPU, de modo que el entrenamiento cabe en una unica tarjeta de 24 GB; es replicable como receta para otros conjuntos de datos.
- Despliegue ligero de clasificacion en entornos con almacenamiento limitado: el repositorio publica 55 MB de pesos especializados en lugar de los ~450 MB del BERT completo, y reconstruye la base al cargar.
- Filtrado de toxicidad o moderacion binaria previa a un pipeline mayor: al ser un clasificador de secuencia corto y barato en inferencia, encaja como primera etapa de descarte en flujos de ingesta de texto en ingles.
- Docencia y reproduccion de experimentos: los hiperparametros y la telemetria de hardware estan documentados (208 pasos, 48 s, 35 525 tokens/s), lo que facilita reproducir el experimento en un cluster con una sola GPU.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante `eat` pre-KD | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63 % | 91,63 % | 91,40 % | -0,23 % |
| Entropia cruzada de validacion | 0,2428 | Sin calibrar | 0,3091 | Convergido |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint publicado ocupa unos 55 MB en FP16, pero al cargar se instancia el BERT-Base completo (110 M de parametros), por lo que el consumo real ronda los 450 MB en FP16 mas activaciones; con lotes pequenos cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia; el entrenamiento documentado se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 13 512 MB.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3060, RTX 4060 y superiores, siempre que se instale la libreria `neuralops` y se permita `trust_remote_code=True`.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`; API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `attention_only_fp16` con reconstruccion en tiempo de carga complica su exportacion a GGUF.
- Latencia y throughput: en entrenamiento se reportan 35 525,4 tokens/s y 48 s para 208 pasos en una RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-eat-sst2` | 110 M (checkpoint de 55 MB) | No disponible (base BERT: 512) | 91,40 % | MIT | Hugging Face, requiere `neuralops` |
| `bert-base-uncased` afinado en SST-2 (profesor) | 110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face, `transformers` estandar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` estandar |
| `roberta-base` afinado en SST-2 | 125 M | 512 | No disponible en la informacion proporcionada | MIT | Hugging Face, `transformers` estandar |

La comparativa se limita a arquitecturas BERT de tamano similar; los datos de los modelos alternativos no aparecen en la informacion proporcionada y se marcan como no disponibles.

## Limitaciones y advertencias

- Solo soporta ingles y una unica tarea (clasificacion binaria de sentimiento); no es un modelo de proposito general.
- El modelo requiere `trust_remote_code=True` y la libreria `neuralops` para cargarse; el shim `modeling_neuralops_bert.py` se ejecuta en local, lo que implica revisar el codigo antes de usarlo en produccion.
- El checkpoint no contiene los pesos base de BERT: depende de la descarga de `bert-base-uncased` en tiempo de carga, por lo que no es autocontenido y hereda la licencia Apache 2.0 de la base ademas de la MIT declarada.
- La entropia cruzada de validacion empeora respecto al profesor (0,3091 frente a 0,2428) aunque la accuracy apenas cambie; las probabilidades del estudiante estan peor calibradas, algo relevante si se usan umbrales.
- El modelo tiene 39 descargas y 0 likes en el momento de la consulta y no se ha validado de forma independiente; el autor lo presenta como pieza de investigacion, no como modelo listo para produccion.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de robustez; al ser un clasificador binario, el riesgo principal es la clasificacion erronea en dominios distintos de resenas.
- La licencia MIT del repositorio no exime de cumplir las condiciones de la licencia del modelo base (`bert-base-uncased`, Apache 2.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-eat-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
