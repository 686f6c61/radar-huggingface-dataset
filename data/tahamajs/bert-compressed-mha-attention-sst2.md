# tahamajs/bert-compressed-mha-attention-sst2

## Resumen

`tahamajs/bert-compressed-mha-attention-sst2` es un checkpoint de BERT-Base (`bert-base-uncased`, 110 millones de parametros) en el que el autor, Taha Majlesi, ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `compressed_mha_attention` de su libreria NeuralOps. El objetivo es demostrar una atencion subcuadratica (complejidad efectiva O(N) u O(N log N)) frente a la O(N^2) del MHA estandar, manteniendo el resto de la arquitectura BERT congelada.

El modelo esta afinado y destilado para la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles) mediante el protocolo "Cached Representation Distillation" de NeuralOps, que evita asignar VRAM al modelo profesor cacheando representaciones offline. El entrenamiento se ejecuto en una unica NVIDIA RTX 3090 de 24 GB durante 51,8 segundos y 157 pasos de optimizacion.

Es relevante como pieza de investigacion sobre eficiencia de atencion, pero no como modelo de produccion: su precision en SST-2 es del 50,92%, practicamente equivalente a la aleatoria en una tarea binaria, frente al 91,63% del BERT-Base profesor. El repositorio solo contiene los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion `compressed_mha_attention` subcuadratica en las 12 capas |
| Parametros totales | 110 M (BERT-Base); pesos publicados: solo atencion + cabeza de clasificacion (~55 MB FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de bert-base-uncased, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 en los pesos publicados; no se documentan otras |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) con codigo remoto (`modeling_neuralops_bert.py`) |

## Arquitectura y entrenamiento

La arquitectura parte de BERT-Base (12 capas, 110 M de parametros, encoder bidireccional) y reemplaza el multi-head attention softmax por `compressed_mha_attention`, que segun el autor reduce la complejidad operativa de O(N^2) a O(N) u O(N log N). El resto de pesos del modelo base permanece congelado y se inicializa dinamicamente desde `bert-base-uncased` al cargar, aplicando encima los parametros de atencion destilados.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol" en dos etapas: primero alineamiento de subespacio oculto y despues KL sobre logits mas entropia cruzada de la tarea. Se ejecuto sobre la particion de validacion de SST-2 (872 muestras binarias) en una RTX 3090, con 157 pasos, 51,8 s de duracion, throughput de 24 843 tokens/s y un pico de VRAM de 8487 MB. No se documentan el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles sobre texto corto, limitada a la tarea SST-2.
- Razonamiento, generacion de texto, codigo y matematicas: no soportadas; es un modelo exclusivamente de clasificacion.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: no; solo ingles.
- Capacidades especiales: atencion subcuadratica como prueba de concepto de eficiencia; sin modo thinking, vision ni audio.
- Carga modular via API `neuralops.hub` (`load_pretrained_bert`, `load_surgeried_model`) ademas de `transformers` con `trust_remote_code=True`.

## Casos de uso

- Investigacion sobre eficiencia de atencion: banco de pruebas para medir el coste y la calidad de `compressed_mha_attention` frente a MHA estandar en tareas de clasificacion corta.
- Reproduccion de experimentos de destilacion: sirve para validar el protocolo de destilacion con cache offline de representaciones en una sola GPU consumer.
- Baseline negativo en estudios de compresion: util como referencia de lo que ocurre cuando la sustitucion de atencion degrada la tarea hasta casi el azar.
- Analisis de escalado subcuadratico: medir curvas de latencia y memoria con secuencias largas para contrastar la complejidad teorica O(N) u O(N log N) declarada.
- Docencia y divulgacion: ejemplo didactico de sustitucion modular de bloques de atencion y de serializacion de pesos solo de atencion.
- Pruebas de integracion de la libreria NeuralOps: verificar la carga modular (`load_pretrained_bert`, `load_surgeried_model`) y el shim de codigo remoto en pipelines de CI.
- No recomendado para atencion al cliente, moderacion de contenido ni ningun pipeline de produccion de sentimiento, dada su precision del 50,92%.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 muestras binarias), segun la model card:

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Precision SST-2 | 91,63% | 48,62% | 50,92% | +2,29% |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,6954 | convergido |

Telemetria de entrenamiento: RTX 3090 24 GB, 51,8 s, 157 pasos, 24 843,2 tokens/s, pico de VRAM 8487 MB. No se publican resultados en otros benchmarks (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos publicados son ~55 MB, pero requieren cargar el BERT-Base congelado (~450 MB en FP32, ~220 MB en FP16) para reconstruir el modelo.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM; el autor uso una RTX 3090 para el entrenamiento, no para inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere el shim `modeling_neuralops_bert.py`) o la API `neuralops.hub`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo el throughput de entrenamiento (24 843,2 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-compressed-mha-attention-sst2` | 110 M (atencion ~55 MB) | no disponible | 50,92% | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63% (segun la model card) | Apache 2.0 | Hugging Face, `transformers` nativo |
| `distilbert-base-uncased` | 66 M | 512 | ~91% en SST-2 (referencia habitual) | Apache 2.0 | Hugging Face, `transformers` nativo |

No se dispone de datos publicados de otros modelos del "Subquadratic Attention Zoo" de NeuralOps en la informacion proporcionada.

## Limitaciones y advertencias

- Precision del 50,92% en SST-2: en una tarea binaria esto equivale practicamente a clasificacion aleatoria; el modelo no es util para sentimiento real.
- La destilacion solo mejoro +2,29 puntos sobre el estudiante pre-KD (48,62%), lo que sugiere que la sustitucion de atencion no converge a un rendimiento util con el protocolo empleado.
- Solo ingles y solo clasificacion binaria de sentimiento; sin generacion, razonamiento ni tool calling.
- Requiere `trust_remote_code=True` y ejecuta codigo remoto (`modeling_neuralops_bert.py`); auditar antes de usar en entornos no confiables.
- Dependencia de la libreria NeuralOps y de la inicializacion dinamica desde `bert-base-uncased`; si el repositorio base cambia o no esta disponible, la carga falla.
- La model card declara complejidad O(N) u O(N log N) pero no aporta mediciones empiricas de escalado que lo respalden.
- Licencia MIT permite uso comercial, pero el rendimiento hace inviable su uso en produccion; el riesgo de alucinacion no aplica (no genera texto), pero si el de predicciones sin valor predictivo.
- No se documentan sesgos especificos; hereda los de `bert-base-uncased` en el encoder congelado, aunque la cabeza de clasificacion practicamente aleatoria los hace secundarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-compressed-mha-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
