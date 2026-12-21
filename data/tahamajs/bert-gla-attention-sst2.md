# tahamajs/bert-gla-attention-sst2

## Resumen

`tahamajs/bert-gla-attention-sst2` es un checkpoint experimental de clasificación de sentimiento binario (tarea SST-2 del benchmark GLUE) derivado de `bert-base-uncased`, en el que el autor ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por un mecanismo denominado `gla_attention`, implementado en su libreria NeuralOps. El modelo se distribuye como adaptador modular de solo atencion y cabeza de clasificacion (unos 55 MB en FP16), no como pesos completos de BERT.

El interes del checkpoint es metodologico mas que de rendimiento: documenta un protocolo de destilacion de representaciones en cache (sin asignar VRAM al profesor) ejecutado en una RTX 3090 de 24 GB durante 92,9 segundos y 21 pasos de optimizacion. El resultado en la particion de validacion de SST-2 es de 49,89 % de exactitud, frente al 91,63 % del profesor `bert-base-uncased`, lo que indica que la sustitucion de atencion no ha convergido a un clasificador utilizable en produccion.

Se trata, por tanto, de una pieza de investigacion reproducible sobre atencion subcuadratica en BERT, no de un modelo listo para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (12 capas transformer) con atencion `gla_attention` subcuadratica en lugar de softmax cuadratica |
| Parametros totales | 110 M (base `bert-base-uncased`); pesos entrenados serializados: solo atencion y cabeza, ~55 MB en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-base, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16) con codigo remoto (`modeling_neuralops_bert.py`, `trust_remote_code=True`) |
| Libreria | `neuralops` (tambien compatible con `transformers` via codigo remoto) |
| Tamano del repositorio | 0,5 GB |
| Tarea | Clasificacion de texto (sentimiento binario, SST-2) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atencion multi-cabeza estandar por `gla_attention`, un mecanismo que el autor describe con complejidad operativa efectiva O(N) u O(N log N) frente a O(N^2). Los pesos base de BERT permanecen congelados y se inicializan en tiempo de carga desde el repositorio original; el repositorio solo almacena los parametros de atencion destilados y la cabeza de clasificacion, segun la especificacion de serializacion "attention-only" de NeuralOps.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": alineacion de subespacio oculto en una primera etapa y KL sobre logits mas entropia cruzada de la tarea en la segunda, con las representaciones del profesor cacheadas en disco para no consumir VRAM adicional. Se ejecuto en una NVIDIA GeForce RTX 3090 (24 GB) durante 92,9 segundos, 21 pasos de optimizacion, con un throughput efectivo de 1851,6 tokens/s y un pico de VRAM de 23 021 MB. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2.
- Inferencia estandar mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`, o mediante la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- Carga modular: reconstruye el modelo completo aplicando los pesos de atencion destilados sobre el BERT base congelado.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo thinking.
- Capacidad multilingue: no disponible; solo ingles.
- No se documentan capacidades adicionales mas alla de la clasificacion de secuencias.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir softmax por `gla_attention` en un transformer preentrenado, comparando exactitud y coste computacional frente al profesor.
- Reproduccion de protocolos de destilacion con cache de representaciones: util para validar tecnicas de destilacion que evitan mantener el profesor en GPU, relevante en entornos con VRAM limitada.
- Experimentos academicos de comparacion de mecanismos de atencion: linea base para futuros checkpoints del "attention zoo" de NeuralOps sobre otras tareas GLUE.
- Pruebas de integracion de la libreria NeuralOps: validar la carga modular de pesos de solo atencion y el shim de codigo remoto en pipelines de evaluacion.
- Docencia y formacion: ejemplo practico de sustitucion de bloques de atencion y de serializacion eficiente de checkpoints.
- Evaluacion de riesgos de modelos destilados: caso de estudio de un modelo con exactitud cercana al azar (49,89 % en una tarea binaria) que ilustra la necesidad de validar checkpoints antes de desplegarlos.
- No es adecuado para analisis de sentimiento en produccion: su rendimiento esta muy por debajo del profesor y de un clasificador BERT fine-tuned estandar.

## Benchmarks y rendimiento

Evaluacion en la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`gla_attention`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 47,48 % | 49,89 % | +2,41 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,7052 | Convergida |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador de atencion ocupa ~55 MB en FP16; el modelo completo requiere cargar `bert-base-uncased` (110 M de parametros, ~440 MB en FP32 o ~220 MB en FP16) mas activaciones, por lo que el consumo total es de aproximadamente 1-2 GB en FP32 para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el entrenamiento documentado se realizo en una RTX 3090 de 24 GB con un pico de 23 021 MB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se registraron 1851,6 tokens/s en una RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (exactitud) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-gla-attention-sst2` | 110 M (base) + adaptador de atencion | No disponible | 49,89 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `bert-base-uncased` (profesor, fine-tuned en SST-2) | 110 M | 512 tokens (estandar BERT) | 91,63 % (segun la propia model card) | Apache 2.0 | Hugging Face, `transformers` nativo |
| Clasificadores BERT fine-tuned en SST-2 de la comunidad | ~110 M | 512 tokens | Habitualmente >90 % | Variable | Hugging Face |

No se dispone de datos comparativos con otros modelos de atencion subcuadratica en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo: 49,89 % de exactitud en una tarea binaria equivale practicamente a clasificacion aleatoria; el modelo no es utilizable para analisis de sentimiento real.
- El propio autor etiqueta el resultado como "Subquadratic Probe", lo que sugiere un experimento preliminar y no un checkpoint final.
- Entropia cruzada de validacion elevada (0,7052) frente al profesor (0,2428), indicando logits mal calibrados.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero si de predicciones sin fiabilidad.
- Solo ingles; sin soporte multilingue.
- Requiere `trust_remote_code=True` y ejecucion de codigo remoto (`modeling_neuralops_bert.py`), lo que implica revisar el codigo antes de usarlo en entornos de produccion.
- Dependencia de la libreria NeuralOps y de la descarga del BERT base congelado; el repositorio no es autocontenido.
- Licencia MIT permisiva para uso comercial, pero el bajo rendimiento desaconseja cualquier uso productivo.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al derivar de `bert-base-uncased` heredaria los sesgos del corpus original, aunque no se han medido.
- Fecha de creacion y actualizacion (2026) y autor unico; sin revision por pares ni validacion independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-gla-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de benchmark (referencia incompleta en la model card): https://huggingface.co/Hooshaai/neuralop
