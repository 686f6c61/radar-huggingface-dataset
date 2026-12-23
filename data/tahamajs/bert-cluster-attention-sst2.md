# tahamajs/bert-cluster-attention-sst2

## Resumen

`tahamajs/bert-cluster-attention-sst2` es un checkpoint de clasificacion de secuencias derivado de `bert-base-uncased` (110 millones de parametros, 12 capas de transformer) en el que los bloques de atencion softmax cuadratica se han sustituido por el mecanismo `cluster_attention` de la libreria NeuralOps, de complejidad efectiva subcuadratica (O(N) o O(N log N) frente a O(N^2)). El modelo se ha entrenado y evaluado sobre la tarea SST-2 del benchmark GLUE (analisis de sentimiento binario en ingles) mediante un protocolo de destilacion de representaciones en cache, sin asignar VRAM al modelo profesor.

El checkpoint se distribuye de forma modular: solo se publican los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), y el codigo remoto reconstruye los pesos congelados del BERT base al cargar. La relevancia practica es doble: por un lado, sirve como referencia reproducible de que una atencion subcuadratica puede igualar la precision del profesor en una tarea concreta (91,74 % frente a 91,63 %); por otro, demuestra un formato de serializacion que reduce el peso de descarga de unos 450 MB a 55 MB.

El modelo esta pensado exclusivamente para clasificacion de texto en ingles y no es un modelo generativo: no dispone de chat, tool calling ni capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas) con atencion `cluster_attention` subcuadratica en lugar de MHA cuadratica |
| Parametros totales | 110 M (base BERT); los pesos publicados en el repo corresponden solo a atencion y cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de `bert-base-uncased`, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16); requiere `trust_remote_code=True` y el shim `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y sustituye en las 12 capas el bloque de multi-head attention estandar por `cluster_attention`, un mecanismo de atencion agrupada con coste operativo subcuadratico. La serializacion es modular: el repositorio almacena unicamente los parametros de atencion destilados y la cabeza de clasificacion, y el codigo remoto inicializa los pesos congelados del BERT base desde el Hub y aplica los pesos destilados en tiempo de carga.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation, con alineamiento de representaciones offline (sin reservar VRAM para el profesor) en dos fases: alineamiento de subespacio oculto (stage 1) y ajuste con KL de logits mas entropia cruzada de la tarea (stage 2). Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB con 194 pasos de optimizacion, 47,7 s de duracion, un throughput efectivo de 33 306,8 tokens/s y un pico de VRAM de 8487 MB. No se detalla el numero total de tokens de entrenamiento ni la composicion completa del dataset, mas alla de la tarea SST-2 de GLUE.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles, con salida de logits de dos clases.
- Clasificacion de secuencias cortas y medias propia de BERT (hasta 512 tokens, no confirmado en la documentacion).
- Inferencia con coste de atencion subcuadratico, lo que reduce el coste computacional frente a MHA en secuencias largas dentro de la ventana soportada.
- Carga modular: reconstruccion de pesos base desde `bert-base-uncased` con `trust_remote_code=True`.
- API de carga de alto nivel mediante `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`.
- No soporta generacion de texto, razonamiento multi-paso, tool calling, agentes, vision, audio ni modo de pensamiento. No es multilingue: solo ingles.

## Casos de uso

- Analisis de sentimiento en resenas de producto o encuestas: el modelo devuelve logits de dos clases sobre texto en ingles y puede integrarse en un pipeline de `AutoModelForSequenceClassification` para etiquetar lotes de resenas en batch.
- Moderacion de comentarios en foros y redes: clasificacion rapida de polaridad negativa como primera senal para enrutar contenido a revision humana, con un coste de inferencia bajo al usar pesos de atencion FP16 de 55 MB.
- Monitorizacion de reputacion de marca: procesamiento periodico de menciones en ingles y agregacion de la proporcion de sentimiento positivo por fuente o periodo.
- Clasificacion de tickets de soporte por tono: separar tickets con tono negativo o critico para priorizarlos en la cola de atencion, aprovechando la ventana de 512 tokens para incluir el hilo inicial.
- Investigacion sobre atencion subcuadratica: uso como linea base reproducible para comparar `cluster_attention` frente a MHA estandar en GLUE SST-2, con la ventaja de cargar solo 55 MB de pesos especializados.
- Evaluacion de tecnicas de destilacion sin VRAM del profesor: el checkpoint sirve de ejemplo practico del protocolo de representaciones en cache para replicar el experimento en una unica GPU de consumo.
- Filtrado previo en pipelines de datos: etiquetado de grandes volumenes de texto en ingles para construir subconjuntos positivos o negativos antes de un entrenamiento posterior.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`cluster_attention`) | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Precision GLUE SST-2 | 91,63 % | 91,74 % | 91,74 % | +0,00 % |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,2575 | convergido |

Telemetria de entrenamiento: RTX 3090 24 GB, 194 pasos, 47,7 s, 33 306,8 tokens/s, pico de VRAM 8487 MB. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint publicado ocupa unos 55 MB en FP16, pero al cargarse se reconstruye el BERT base de 110 M de parametros, por lo que el consumo real ronda los 450-500 MB en FP16 mas el overhead de activaciones (aproximadamente 1-2 GB para lotes pequenos).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado se ejecuto en una RTX 3090 de 24 GB con un pico de 8487 MB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida; tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`; API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documentan exportaciones a vLLM, TGI, llama.cpp ni Ollama, y el formato modular con codigo remoto complica su uso en servidores de inferencia estandar.
- Latencia y throughput: no se publican cifras de inferencia; el unico dato de throughput es de entrenamiento (33 306,8 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (acc.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-cluster-attention-sst2` | 110 M (55 MB publicados) | no disponible (base 512) | 91,74 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (segun la model card) | Apache 2.0 | Hugging Face, `transformers` nativo |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` nativo |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` nativo |

La comparativa se limita a modelos BERT de la misma familia y tarea; no se dispone de datos de benchmarks de las alternativas en la informacion proporcionada, salvo la linea base del profesor que reporta el propio autor.

## Limitaciones y advertencias

- Entrenado unicamente en SST-2 (ingles, clasificacion binaria de sentimiento); no generaliza a otras tareas sin reentrenamiento de la cabeza.
- Riesgo de alucinacion no aplicable al no ser generativo, pero si de sobreconfianza en dominios fuera de resenas: los logits no estan calibrados de forma explicita (entropia cruzada de validacion 0,2575 frente a 0,2428 del profesor).
- Sesgos heredados de `bert-base-uncased` y del corpus SST-2, que procede de resenas de peliculas y no representa otros dominios ni variedades del ingles.
- Solo ingles; no hay soporte multilingue.
- La licencia MIT del checkpoint no exime de las condiciones de la licencia del modelo base (`bert-base-uncased`, Apache 2.0) al reconstruir sus pesos.
- Requiere `trust_remote_code=True` y ejecuta codigo remoto (`modeling_neuralops_bert.py`) al cargar: es un riesgo de seguridad y de reproducibilidad en entornos de produccion.
- El repositorio pesa 0,5 GB aunque el archivo de pesos sea de 55 MB, porque la reconstruccion depende de descargar el BERT base; el ahorro real de almacenamiento solo se materializa si el modelo base ya esta en cache.
- La longitud de contexto efectiva con `cluster_attention` no esta documentada; no se garantiza el comportamiento a 512 tokens.
- El proyecto tiene 39 descargas y 0 likes, sin validacion independiente de la comunidad; la evaluacion procede unicamente del autor.
- No se documentan cuantizaciones ni soporte en motores de inferencia estandar, lo que limita su despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-cluster-attention-sst2
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com
