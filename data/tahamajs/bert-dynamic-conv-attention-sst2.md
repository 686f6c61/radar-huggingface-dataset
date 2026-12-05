# tahamajs/bert-dynamic-conv-attention-sst2

## Resumen

`tahamajs/bert-dynamic-conv-attention-sst2` es un checkpoint derivado de `bert-base-uncased` en el que las doce capas de atencion softmax cuadratica originales han sido sustituidas por el mecanismo `dynamic_conv_attention` de la libreria NeuralOps, desarrollada por Taha Majlesi. El objetivo del experimento es demostrar que es posible reemplazar la atencion MHA estandar por una atencion subcuadratica (complejidad efectiva O(N) u O(N log N)) manteniendo el resto de la arquitectura BERT intacta, y serializar unicamente los pesos de atencion entrenados en FP16 (unos 55 MB) sobre los pesos base congelados.

El modelo se ha entrenado y evaluado sobre la tarea SST-2 del benchmark GLUE mediante el protocolo de destilacion por representaciones en cache de NeuralOps, ejecutado en una unica NVIDIA RTX 3090 de 24 GB. La relevancia practica es limitada: se trata de una sonda de investigacion sobre eficiencia de atencion, no de un clasificador de sentimiento listo para produccion. La accuracy reportada en validacion es del 50,92 %, identica a la del estudiante antes de la destilacion y muy por debajo del 91,63 % del profesor BERT-base, lo que indica que la destilacion no ha recuperado la calidad del modelo original.

El modelo base es BERT-base (110 M de parametros, encoder transformer de 12 capas), con contexto estandar de 512 tokens y vocabulario WordPiece en ingles. La licencia es MIT y el repositorio ocupa 0,4 GB, de los cuales solo ~55 MB corresponden a los pesos de atencion efectivamente entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas) con atencion `dynamic_conv_attention` subcuadratica en lugar de MHA |
| Parametros totales | 110 M (base BERT-base congelado) + adaptadores de atencion y cabeza de clasificacion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de bert-base-uncased) |
| Tipos de cuantizacion | FP16 en los pesos de atencion serializados; el resto de cuantizaciones no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB) + pesos base descargados de `bert-base-uncased` |
| Libreria | neuralops (requiere `trust_remote_code=True`) |
| Tarea | clasificacion de texto binaria (SST-2: negativo / positivo) |
| Dataset de evaluacion | GLUE SST-2 (split de validacion, 872 muestras) |
| Hardware de entrenamiento | NVIDIA GeForce RTX 3090 24 GB |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y sustituye en las doce capas el bloque de multi-head attention por `dynamic_conv_attention`, un mecanismo de atencion con complejidad efectiva subcuadratica (O(N) u O(N log N) segun la model card) que combina convoluciones dinamicas con atencion. El resto de la arquitectura (embeddings, feed-forward, normalizacion, cabeza de clasificacion) se mantiene igual que en BERT-base. Los pesos base permanecen congelados; solo se entrenan los parametros de atencion y la cabeza de tarea, que se serializan en FP16.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol en dos etapas: primero una alineacion de subespacio oculto (Stage 1) y despues una combinacion de KL sobre logits y entropia cruzada de tarea (Stage 2). El profesor es `bert-base-uncased` afinado en SST-2. La destilacion se ejecuto en 186 pasos de optimizacion, 48,4 segundos en total, con un throughput efectivo de 31.500,2 tokens/s y un pico de VRAM de 13.512 MB, sin asignar VRAM al profesor gracias al cacheado offline de representaciones. No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (SST-2): etiquetas 0 (negativo) y 1 (positivo).
- Inferencia sobre secuencias de hasta 512 tokens.
- Carga modular: los pesos de atencion se aplican sobre el BERT-base congelado mediante un shim de codigo remoto (`modeling_neuralops_bert.py`).
- Compatible con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`.
- Integracion con la API de alto nivel `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso: es exclusivamente un clasificador.
- Capacidad multilingue: no, solo ingles.

## Casos de uso

- Investigacion sobre atencion subcuadratica: sirve como referencia reproducible para medir el impacto de sustituir MHA por `dynamic_conv_attention` en un encoder BERT estandar sobre una tarea GLUE concreta.
- Benchmarking de protocolos de destilacion: el checkpoint permite comparar el protocolo de representaciones en cache de NeuralOps frente a destilacion clasica en terminos de coste computacional (48,4 s, 186 pasos) y calidad final.
- Pruebas de integracion de la libreria NeuralOps: util para validar el flujo de carga modular (`load_pretrained_bert`, `load_surgeried_model`) y el shim de codigo remoto en pipelines propios.
- Experimentos de eficiencia de memoria: al serializar solo ~55 MB de pesos de atencion, es util para estudiar tecnicas de parameter-efficient serialization y reconstruccion sobre pesos base congelados.
- Docencia y divulgacion: ejemplo minimo y autocontenido de como se sustituye un bloque de atencion en un transformer preentrenado y se evalua en una tarea de clasificacion.
- Baseline negativo controlado: dado que su accuracy (50,92 %) equivale a azar en una tarea binaria, puede usarse como referencia de "estudiante no convergido" en estudios de destilacion.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado |
|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 50,92 % | 50,92 % |
| Cross-entropy de validacion | 0,2428 | no calibrada | 0,7108 |

Telemetria de entrenamiento (RTX 3090 24 GB):

| Metrica | Valor |
|---|---|
| Duracion total | 48,4 s |
| Pasos de optimizacion | 186 |
| Throughput efectivo | 31.500,2 tokens/s |
| Pico de VRAM | 13.512 MB |

No se han publicado resultados en otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para el conjunto BERT-base (110 M de parametros) mas los ~55 MB de pesos de atencion; en FP32 en torno a 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. El entrenamiento se realizo en una RTX 3090 de 24 GB, pero la inferencia cabe holgadamente en GPUs consumer modestas (GTX 1650, RTX 3050, etc.).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch + Transformers con `trust_remote_code=True`; la libreria NeuralOps para carga modular. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo depende de codigo remoto personalizado, lo que complica estos runners).
- Latencia y throughput: no disponible para inferencia; solo se reporta throughput de entrenamiento (31.500,2 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-dynamic-conv-attention-sst2` | 110 M (base) + adaptadores | 512 | 50,92 % | MIT | Hugging Face (requiere `trust_remote_code`) |
| `google-bert/bert-base-uncased` (afinado SST-2) | 110 M | 512 | 91,63 % (profesor reportado) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % (referencia publica) | Apache 2.0 | Hugging Face |
| `roberta-base` afinado SST-2 | 125 M | 512 | ~94-95 % (referencia publica) | MIT | Hugging Face |

Las cifras de DistilBERT y RoBERTa son referencias publicas habituales, no medidas en esta ficha; el unico dato verificado aqui es el del modelo descrito y el del profesor reportado en su model card.

## Limitaciones y advertencias

- Rendimiento muy bajo: 50,92 % de accuracy en una tarea binaria equivale a clasificacion aleatoria; el modelo no es util para producir predicciones fiables de sentimiento.
- La destilacion no mejora al estudiante (delta +0,00 %), lo que sugiere que el protocolo o el checkpoint no han convergido a un estado funcional.
- Solo ingles y solo clasificacion binaria de sentimiento; no generaliza a otras tareas ni idiomas.
- Requiere `trust_remote_code=True` y la libreria NeuralOps, lo que implica ejecutar codigo de terceros y limita la portabilidad a runners estandar.
- Dependencia de los pesos base de `bert-base-uncased`: el repositorio no es autocontenido y necesita descargar el modelo base en tiempo de carga.
- Riesgo de sesgos heredados de BERT-base y de SST-2 (dominio de resenas de cine, posible sesgo de dominio y de anotacion).
- Aunque la licencia es MIT, conviene verificar la licencia del modelo base (Apache 2.0) y de los datos de entrenamiento antes de uso comercial.
- No apto para produccion: sin calibracion, sin evaluacion fuera de SST-2 y sin garantias de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-dynamic-conv-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
