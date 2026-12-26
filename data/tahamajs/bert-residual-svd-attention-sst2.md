# tahamajs/bert-residual-svd-attention-sst2

## Resumen

`tahamajs/bert-residual-svd-attention-sst2` es un checkpoint de clasificación de sentimientos en inglés derivado de `bert-base-uncased` (110M parámetros) en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `residual_svd_attention` de la librería NeuralOps. Lo desarrolla Taha Majlesi (Hoosha AI) como parte de un "zoo" de atenciones subcuadráticas evaluadas sobre GLUE, concretamente la tarea SST-2 (clasificación binaria de sentimiento). El modelo se ha destilado desde el profesor `bert-base-uncased` mediante el protocolo de destilación con caché de representaciones offline de NeuralOps.

El interés del checkpoint es doble: por un lado, demuestra que una atención con complejidad efectiva O(N) u O(N log N) puede recuperar parte del rendimiento del profesor tras destilación (pasa de 54,59 % a 78,67 % de accuracy en SST-2, frente al 91,63 % del profesor); por otro, introduce un formato de serialización modular "attention-only" en FP16 de unos 55 MB que evita redistribuir los 450 MB de pesos base congelados. El entrenamiento se ejecutó íntegramente en una RTX 3090 de 24 GB en 76 segundos y 164 pasos.

Es relevante ahora como referencia reproducible y ligera para quienes investigan mecanismos de atención alternativos, aunque su rendimiento dista mucho del de un BERT-Base estándar fine-tuneado en SST-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas) con atención sustituida por `residual_svd_attention` (subcuadrática, O(N) u O(N log N)) |
| Parametros totales | 110M (base `bert-base-uncased`); el repo solo almacena pesos de atención y cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, no se indica explícitamente en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, formato propietario de serialización modular de NeuralOps; requiere carga de los pesos base de `bert-base-uncased`) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza el Multi-Head Attention estándar (O(N²)) de las 12 capas por `residual_svd_attention`, un mecanismo de atención lineal/subcuadrática basado en una descomposición SVD residual de las proyecciones de atención. Los pesos base de BERT se mantienen congelados y se cargan dinámicamente desde el Hub mediante el shim de código remoto (`modeling_neuralops_bert.py`), de modo que el repositorio solo contiene los parámetros de atención destilados y la cabeza de clasificación de secuencia.

El entrenamiento emplea el "NeuralOps Cached Representation Distillation Protocol", que alinea representaciones del profesor `bert-base-uncased` cacheadas offline (sin asignar VRAM al profesor en la GPU de destilación). El proceso tiene dos etapas: (1) alineación de subespacios ocultos y (2) KL de logits más entropía cruzada de la tarea. Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB durante 76,0 s, con 164 pasos de optimización, un throughput efectivo de 17 675,9 tokens/s y un pico de VRAM de 6 972 MB. El dataset utilizado es GLUE/SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo).
- Clasificación de secuencias cortas a medias con la cabeza ajustada por la tarea (sequence classification).
- Atención subcuadrática pensada para escenarios de secuencias largas, aunque no se documenta la longitud de contexto efectiva.
- Compatible con `AutoModelForSequenceClassification` de Hugging Face Transformers usando `trust_remote_code=True`.
- Integración con la API de alto nivel de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Análisis de opiniones en inglés para productos o reseñas: dado que el modelo solo devuelve una etiqueta binaria, se integraría en pipelines de NLP donde se clasifique cada opinión como positiva o negativa antes de agregar métricas por producto o canal.
- Filtrado rápido de comentarios en foros o redes sociales: al ser un checkpoint de 55 MB sobre el que se carga BERT base, el coste de almacenamiento y transferencia es muy bajo y resulta adecuado para servidores modestos.
- Investigación en mecanismos de atención alternativos: sirve como línea base reproducida y comparada con BERT-Base estándar para estudiar cuánto rendimiento se pierde al sustituir softmax por una atención subcuadrática.
- Experimentación en destilación: el protocolo de caché offline y los hiperparámetros reportados (164 pasos, 76 s, 6 972 MB) permiten replicar la receta en una sola GPU consumer.
- Pruebas de integración con la librería NeuralOps: útil para desarrolladores que quieran validar el formato `attention_weights.safetensors` y el cargador `load_pretrained_bert` antes de adoptarlo en otros modelos.
- Benchmark de eficiencia memoria/complejidad: para medir throughput y VRAM frente a la implementación cuadrática en GPUs con poca memoria, aunque el modelo final se evalúa solo en SST-2.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la validación de GLUE SST-2 (872 muestras):

| Métrica | Profesor BERT-Base | Estudiante sin KD | Estudiante destilado | Delta |
|---|---:|---:|---:|---:|
| Accuracy | 91,63 % | 54,59 % | 78,67 % | +24,08 % |
| Cross-entropy de validación | 0,2428 | no calibrado | 0,5393 | — |

No se han publicado resultados de benchmarks en la informacion disponible más allá de los anteriores.

## Requisitos de hardware

- VRAM para inferencia: no disponible; se debe cargar `bert-base-uncased` (~110M parámetros) más los ~55 MB de atención destilada en FP16. En FP32 rondaría los ~0,5 GB y en FP16 los ~0,3 GB, pero no se reporta de forma oficial.
- GPU de entrenamiento reportada: NVIDIA GeForce RTX 3090 de 24 GB, con pico de 6 972 MB y 76 s para 164 pasos.
- Cabe en GPUs consumer: sí, cualquier GPU con ≥8 GB puede ejecutar la inferencia; la carga combinada de BERT-Base más los pesos de atención es pequeña en FP16.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`; API de NeuralOps (`neuralops.hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el único dato disponible es el throughput de entrenamiento de 17 675,9 tokens/s en RTX 3090; no se reportan latencias de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 Acc. | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `tahamajs/bert-residual-svd-attention-sst2` | 110M base + 55 MB adaptadores | no disponible | 78,67 % | MIT | Hugging Face + NeuralOps |
| `google-bert/bert-base-uncased` fine-tuneado en SST-2 (referencia del profesor) | 110M | 512 tokens (BERT-Base estándar) | 91,63 % | Apache 2.0 (BERT) | Hugging Face |
| Otros modelos subcuadráticos del zoo NeuralOps | no disponible | no disponible | no disponible | MIT | Hugging Face (no listados) |

La comparación directa disponible es frente al propio profesor, que supera al estudiante en 12,96 puntos de accuracy. No hay cifras de otros mecanismos subcuadráticos publicadas en la model card.

## Limitaciones y advertencias

- Rendimiento muy inferior al del profesor BERT-Base: 78,67 % frente a 91,63 % en SST-2, una diferencia de casi 13 puntos.
- Solo inglés y solo clasificación binaria de sentimiento; no sirve para otras tareas sin reentrenamiento.
- Requiere ejecución de código remoto (`trust_remote_code=True`) para el shim de `modeling_neuralops_bert.py`, lo que implica revisar la implementación antes de usarlo en producción.
- Depende de descargar y combinar los pesos de `bert-base-uncased` en tiempo de carga, de modo que el repositorio por sí solo no es autosuficiente.
- La atención subcuadrática aplicada a secuencias estándar de SST-2 no reporta métricas de longitud de contexto efectiva ni de escalado; su ventaja en secuencias largas no está cuantificada en la model card.
- El modelo se ha entrenado en 164 pasos y 76 segundos; es posible un subajuste y no se documentan curvas de convergencia ni evaluación en test de los splits oficiales.
- Licencia MIT para el checkpoint, pero los pesos base `bert-base-uncased` conservan su propia licencia (Apache 2.0); revisar ambos marcos antes de uso comercial.
- Riesgo de sesgos heredados del corpus de entrenamiento de BERT y del dataset GLUE/SST-2, que está basado en reseñas de películas.

## Enlaces

- Hugging Face: [tahamajs/bert-residual-svd-attention-sst2](https://huggingface.co/tahamajs/bert-residual-svd-attention-sst2)
- Repositorio de NeuralOps: [github.com/tahamajs/NeuralOps](https://github.com/tahamajs/NeuralOps)
- Organización Hoosha AI en Hugging Face: [huggingface.co/Hooshaai](https://huggingface.co/Hooshaai)
- GitHub de Hoosha AI: [github.com/Hooshaai](https://github.com/Hooshaai)
- Modelo base: [bert-base-uncased](https://huggingface.co/bert-base-uncased)
- Dataset GLUE/SST-2: no se incluye enlace directo en la información disponible.
