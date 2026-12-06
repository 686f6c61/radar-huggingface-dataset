# tahamajs/bert-svd-attention-sst2

## Resumen

`tahamajs/bert-svd-attention-sst2` es un checkpoint experimental publicado por Taha Majlesi dentro del proyecto NeuralOps, un "attention zoo" que sustituye el mecanismo de atencion cuadratica estandar de BERT por variantes subcuadraticas. En concreto, este modelo reemplaza los bloques de multi-head attention de las 12 capas de `bert-base-uncased` por el mecanismo `svd_attention`, con una complejidad operativa efectiva de O(N) u O(N log N) frente a O(N²). El modelo se distribuye como pesos de atencion y cabeza de clasificacion en FP16 (~55 MB), no como un checkpoint completo, y se reconstruye sobre la base congelada de BERT-Base (110 M de parametros) mediante codigo remoto.

El objetivo declarado es doble: por un lado, servir como banco de pruebas reproducible para mecanismos de atencion subcuadraticos sobre un transformer estandar; por otro, demostrar el protocolo de destilacion de NeuralOps (Cached Representation Distillation), que alinea representaciones offline sin mantener el profesor en VRAM. La tarea concreta es clasificacion binaria de sentimiento en SST-2 (subconjunto de GLUE), en ingles.

Es relevante ahora por su valor metodologico, no por su rendimiento: el modelo post-destilacion alcanza un 50,80 % de accuracy en SST-2, frente al 91,63 % del profesor BERT-Base y al 48,85 % del estudiante antes de la destilacion. Es decir, el checkpoint funciona como sonda de investigacion sobre el coste de sustituir la atencion, no como un clasificador listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base (12 capas) con atencion `svd_attention` subcuadratica en todas las capas |
| Parametros totales | 110 M (base BERT-Base) + cabeza de clasificacion; el repo solo almacena pesos de atencion y adaptador (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de BERT-Base, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | pesos publicados en FP16 (`attention_only_fp16`); no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`), solo atencion y cabeza; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

La arquitectura parte de `bert-base-uncased` (transformer encoder de 12 capas, 110 M de parametros) y sustituye en cada capa el bloque de multi-head attention cuadratica por `svd_attention`, un mecanismo de la libreria NeuralOps que reduce la complejidad efectiva a O(N) u O(N log N). El resto de la red (embeddings, feed-forward, normalizacion) permanece congelado y se inicializa desde el checkpoint original de BERT-Base en tiempo de carga mediante el shim `modeling_neuralops_bert.py`.

El entrenamiento se realizo con el protocolo Cached Representation Distillation de NeuralOps en dos etapas: primero una alineacion de subespacio oculto y despues una combinacion de KL sobre logits y entropia cruzada de tarea. El profesor (BERT-Base fine-tuneado para SST-2) se ejecuto offline para cachear representaciones, de modo que no ocupo VRAM durante el entrenamiento del estudiante. La ejecucion fisica se realizo en una NVIDIA GeForce RTX 3090 de 24 GB: 185 pasos de optimizacion, 51,3 segundos de entrenamiento, 29 559,2 tokens/s de throughput efectivo y un pico de 8 013 MB de VRAM. El dataset de evaluacion es el split de validacion de SST-2 (872 muestras binarias).

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles, con salida de logits de dos clases.
- Reconstruccion modular: los pesos de atencion destilados se aplican sobre la base BERT-Base congelada, lo que permite intercambiar el mecanismo de atencion sin reentrenar el resto de la red.
- Carga mediante `AutoModelForSequenceClassification` de Transformers con `trust_remote_code=True`, o mediante la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- No soporta tool calling ni function calling: es un clasificador, no un modelo generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: limitadas al ingles.
- No dispone de modo thinking, vision ni audio.
- Valor como sonda de investigacion: permite medir el impacto de un mecanismo de atencion subcuadratico sobre una tarea GLUE estandar.

## Casos de uso

- Investigacion sobre atencion subcuadratica: sirve como punto de partida reproducible para comparar `svd_attention` con otras variantes del attention zoo de NeuralOps sobre la misma tarea y el mismo split de validacion.
- Reproduccion de experimentos de destilacion: el protocolo Cached Representation Distillation y las metricas publicadas (185 pasos, 51,3 s, 8 GB de VRAM) permiten replicar el setup en una unica GPU consumer.
- Docencia y formacion: ejemplo didactico de sustitucion modular de atencion en BERT y de serializacion de pesos solo de atencion, con un footprint de 55 MB facil de inspeccionar.
- Pruebas de integracion de la libreria NeuralOps: valida el flujo `load_pretrained_bert(attention_type="svd_attention", task="sequence-classification")` y el shim de codigo remoto en pipelines propios.
- Benchmark interno de latencia y memoria: util para medir el ahorro teorico de un mecanismo O(N) frente a O(N²) en secuencias largas, aunque el modelo no este pensado para produccion.
- Prototipado de clasificadores de sentimiento de bajo coste: solo si se acepta una precision muy por debajo del estado del arte (50,80 % en SST-2), por ejemplo en demos o entornos de prueba.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el split de validacion de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`svd_attention`) | Modelo post-KD |
|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 48,85 % | 50,80 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,7065 |
| Delta de accuracy | referencia | -42,78 pp | -40,83 pp |

Telemetria de entrenamiento: 185 pasos, 51,3 s, 29 559,2 tokens/s, pico de 8 013 MB de VRAM en RTX 3090.

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP32 ocupa aproximadamente 450 MB (110 M de parametros); en FP16, unos 225 MB. La descarga del repo es de ~55 MB porque solo incluye pesos de atencion y cabeza.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento documentado se hizo en una RTX 3090 de 24 GB con un pico de 8 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un clasificador BERT no encaja en esos servidores de generacion.
- Latencia y throughput: no se publican cifras de inferencia; solo el throughput de entrenamiento (29 559,2 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-svd-attention-sst2` | 110 M (atencion ~55 MB) | no disponible | 50,80 % | MIT | Hugging Face, 86 descargas |
| `bert-base-uncased` fine-tuneado en SST-2 (profesor) | 110 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | ~91 % (referencia habitual) | Apache 2.0 | Hugging Face |

La comparativa se limita a la misma tarea y tamano; no se dispone de datos de otros modelos con atencion subcuadratica en la informacion proporcionada. La diferencia de accuracy frente a las alternativas es de mas de 40 puntos porcentuales, lo que confirma el caracter experimental del checkpoint.

## Limitaciones y advertencias

- Rendimiento muy bajo: 50,80 % de accuracy en SST-2 esta cerca del azar en una tarea binaria; no es apto para produccion.
- El estudiante pre-KD (48,85 %) esta por debajo del azar, lo que sugiere que la destilacion solo recupera parcialmente la capacidad del mecanismo original.
- Entropia cruzada de validacion elevada (0,7065) frente al profesor (0,2428): las probabilidades de salida no estan bien calibradas.
- Solo ingles; no se documenta soporte multilingue.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor (`modeling_neuralops_bert.py`) y descargar la base `bert-base-uncased` por separado en tiempo de carga.
- Dependencia de la libreria NeuralOps para la carga modular; la integracion con Transformers estandar esta soportada pero con codigo remoto.
- Licencia MIT permite uso comercial, pero el rendimiento hace inviable ese escenario sin un reentrenamiento profundo.
- No se documentan sesgos especificos; al heredar la base de BERT-Base, arrastra los sesgos del corpus original (BooksCorpus y Wikipedia en ingles).
- Riesgo de alucinacion no aplicable en sentido estricto (es un clasificador), pero si de predicciones erroneas con alta confianza por la mala calibracion.
- No se documenta la longitud de contexto efectiva del mecanismo `svd_attention`; conviene validarla antes de usarlo con secuencias largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-svd-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Dataset GLUE / SST-2: no disponible enlace directo en la informacion proporcionada
- Paper o blog adicional: no disponible
