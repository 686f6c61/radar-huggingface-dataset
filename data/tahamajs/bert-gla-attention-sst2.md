# tahamajs/bert-gla-attention-sst2

## Resumen

`tahamajs/bert-gla-attention-sst2` es un checkpoint experimental de `bert-base-uncased` en el que el autor (Taha Majlesi) ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `gla_attention` de la libreria NeuralOps, con el objetivo de demostrar que es posible aproximar el comportamiento de un transformer estandar mediante atencion subcuadratica. El modelo se ha afinado y evaluado sobre la tarea SST-2 del benchmark GLUE, que consiste en clasificacion binaria de sentimiento en resenas en ingles.

La relevancia del modelo no reside en su rendimiento predictivo, sino en su valor como prueba de concepto metodologica: el autor documenta un protocolo de destilacion de representaciones en cache ("Cached Representation Distillation Protocol") que permite alinear las representaciones del alumno con las del profesor sin mantener el profesor en VRAM, ejecutado en una unica RTX 3090 de 24 GB. El repositorio distribuye exclusivamente los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), no el modelo completo.

El resultado empirico es muy limitado: la precision en SST-2 tras la destilacion es del 49,89 %, practicamente equivalente a la aleatoriedad en una tarea binaria, frente al 91,63 % del profesor original. Se trata, por tanto, de un artefacto de investigacion sobre eficiencia arquitectonica, no de un clasificador de sentimiento utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atencion `gla_attention` subcuadratica en las 12 capas |
| Parametros totales | 110 M (base BERT-base); pesos distribuidos: solo atencion + cabeza de clasificacion (~55 MB FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de bert-base-uncased, tipicamente 512 tokens) |
| Tipos de cuantizacion | FP16 en los pesos de atencion distribuidos; no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) con codigo remoto (`modeling_neuralops_bert.py`) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parametros) y reemplaza la atencion multi-cabeza estandar de complejidad O(N^2) por el mecanismo `gla_attention`, que el autor describe con complejidad efectiva O(N) u O(N log N). Los pesos base de BERT permanecen congelados y se inicializan dinamicamente desde `bert-base-uncased` mediante un shim de codigo remoto, mientras que el repositorio solo almacena los parametros de atencion especializados y la cabeza de clasificacion.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": una primera etapa de alineamiento de subespacio oculto y una segunda etapa con perdida KL sobre logits mas entropia cruzada de tarea. Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB, con una duracion de 92,9 segundos, 21 pasos de optimizacion, un throughput de 1851,6 tokens/s y un pico de VRAM de 23 021 MB. El dataset de evaluacion es SST-2 (872 muestras de validacion). No se detalla el volumen de tokens de entrenamiento ni la composicion completa del dataset mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles, unica tarea para la que fue entrenado.
- Inferencia mediante `AutoModelForSequenceClassification` de Transformers con `trust_remote_code=True`.
- Carga modular a traves de la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling ni de agentes.
- Capacidad multilingue: no, solo ingles.
- No dispone de modo thinking ni de capacidades especiales adicionales.

## Casos de uso

- Investigacion sobre atencion subcuadratica: sirve como referencia reproducible para comparar `gla_attention` con atencion softmax estandar en una tarea controlada como SST-2.
- Estudio de protocolos de destilacion sin profesor en VRAM: el codigo y la telemetria permiten replicar el esquema de cache de representaciones en una unica GPU de consumo.
- Docencia sobre eficiencia en transformers: ejemplo didactico de sustitucion de bloques de atencion y de serializacion modular de pesos.
- Pruebas de integracion de la libreria NeuralOps: util para validar el flujo de carga remota y el shim de inicializacion de pesos base.
- Benchmark de infraestructura: el modelo permite medir latencia y throughput de atencion subcuadratica frente a MHA en hardware consumer.
- Prototipado de pipelines de clasificacion: solo como prueba tecnica de extremo a extremo, nunca como clasificador fiable de sentimiento dado su 49,89 % de precision.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Alumno pre-KD | Modelo destilado |
|---|---|---|---|
| Precision SST-2 | 91,63 % | 47,48 % | 49,89 % |
| Entropia cruzada de validacion | 0,2428 | no calibrado | 0,7052 |

La mejora de la destilacion es de +2,41 puntos porcentuales sobre el alumno pre-KD, pero el resultado final queda muy por debajo del profesor y cerca del azar en una tarea binaria.

## Requisitos de hardware

- VRAM de inferencia: reducida, ya que solo se cargan ~55 MB de pesos de atencion mas el BERT base congelado (~440 MB en FP32); en la practica, menos de 2 GB en FP16 con overhead de runtime.
- GPU recomendadas: cualquier GPU consumer moderna; el entrenamiento documentado se realizo en una RTX 3090 de 24 GB.
- Cabe en GPU consumer: si, en GTX 1660, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, API de NeuralOps; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se registro un throughput de 1851,6 tokens/s en RTX 3090; no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-gla-attention-sst2` | 110 M (atencion ~55 MB) | no disponible | 49,89 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Precision de 49,89 % en SST-2: el modelo no supera de forma significativa el azar en clasificacion binaria; no es apto para uso real.
- Entropia cruzada de 0,7052, indicando una calibracion deficiente de las probabilidades.
- Entrenamiento muy corto (21 pasos, 92,9 s), insuficiente para converger a un rendimiento competitivo.
- Solo ingles; sin capacidades multilingues.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del autor; auditar `modeling_neuralops_bert.py` antes de usarlo.
- Dependencia de la libreria NeuralOps y del shim de inicializacion de pesos base; puede romperse con cambios en `bert-base-uncased` o en Transformers.
- Licencia MIT permite uso comercial, pero el rendimiento hace inviable cualquier despliegue productivo.
- Riesgo elevado de predicciones erroneas y de comportamiento no documentado fuera de la distribucion de SST-2.
- No se han publicado evaluaciones fuera de SST-2 ni estudios de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-gla-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
