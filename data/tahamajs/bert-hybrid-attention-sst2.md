# tahamajs/bert-hybrid-attention-sst2

## Resumen

`tahamajs/bert-hybrid-attention-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` (110 millones de parametros) en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `hybrid_attention` de la libreria NeuralOps, con complejidad efectiva subcuadratica O(N) u O(N log N). El modelo se ha ajustado para clasificacion binaria de sentimiento en la tarea SST-2 del benchmark GLUE y se distribuye como pesos modulares solo de atencion y cabeza de clasificacion en FP16 (aproximadamente 55 MB), que se reconstruyen sobre los pesos congelados de BERT-Base.

El autor es Taha Majlesi (proyecto NeuralOps / Hoosha AI) y la licencia es MIT. El interes practico es experimental: sirve como sonda de investigacion sobre si un mecanismo de atencion subcuadratico puede aproximarse al rendimiento de la atencion cuadratica estandar mediante destilacion de representaciones en cache, sin necesidad de mantener el modelo profesor en VRAM.

Los resultados publicados son muy limitados: la precision en SST-2 es del 50,92%, frente al 91,63% del profesor `bert-base-uncased`. Es decir, el modelo no es util para clasificacion de sentimiento en produccion, pero si como referencia reproducible de un protocolo de destilacion y de una arquitectura de atencion alternativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion `hybrid_attention` subcuadratica en las 12 capas |
| Parametros totales | 110 millones (heredados de `bert-base-uncased`); los pesos publicados cubren solo atencion y cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (BERT-Base estandar admite 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 (`attention_weights.safetensors`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (FP16, solo atencion y cabeza); requiere codigo remoto (`modeling_neuralops_bert.py`) y los pesos base de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`: un transformer encoder de 12 capas, 768 dimensiones ocultas y 110 millones de parametros. En cada capa se reemplaza la atencion multi-cabeza softmax cuadratica O(N^2) por `hybrid_attention`, un mecanismo de la Attention Zoo de NeuralOps con escalado subcuadratico declarado O(N) u O(N log N). Los pesos base de BERT permanecen congelados; solo se entrenan los parametros de atencion y la cabeza de clasificacion, que se cargan dinamicamente mediante un shim de codigo remoto.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol, con dos etapas: alineacion de subespacio oculto y posterior destilacion por KL sobre logits mas entropia cruzada de la tarea. La destilacion se hizo con representaciones del profesor cacheadas offline, de modo que no se reservo VRAM para el profesor. Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB durante 49,7 segundos, con 202 pasos de optimizacion, un throughput efectivo de 33.298,2 tokens/s y un pico de VRAM de 12.029 MB.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (tarea SST-2 de GLUE), con salida de dos clases: 0 negativo, 1 positivo.
- Inferencia mediante `AutoModelForSequenceClassification` de Transformers con `trust_remote_code=True`, o mediante la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- Carga modular: reconstruye el modelo completo a partir de los pesos congelados de `bert-base-uncased` y los pesos de atencion destilados.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso: es un clasificador de secuencias.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Investigacion sobre atencion subcuadratica: sirve como punto de partida reproducible para medir el coste de precision de sustituir atencion cuadratica por `hybrid_attention` en BERT-Base, comparando directamente con el profesor en SST-2.
- Banco de pruebas de protocolos de destilacion: el protocolo de representaciones cacheadas offline permite reproducir experimentos de destilacion sin GPU de gran memoria, util para validar tecnicas de alineacion de subespacios.
- Evaluacion de serializacion modular de pesos: el formato de 55 MB con reconstruccion sobre pesos base congelados es un caso de estudio para pipelines de distribucion eficiente de checkpoints.
- Analisis de calibracion: la entropia cruzada de validacion publicada (0,7200) permite estudiar el comportamiento de las probabilidades de un modelo destilado con precision cercana al azar.
- Docencia y formacion: ejemplo compacto de como integrar un mecanismo de atencion personalizado en BERT mediante codigo remoto y la libreria NeuralOps.
- Pruebas de integracion de la libreria NeuralOps: verifica el flujo de carga `load_surgeried_model` y la compatibilidad con el ecosistema de Hugging Face Hub en entornos de desarrollo.

## Benchmarks y rendimiento

Evaluacion en el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`hybrid_attention`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Precision SST-2 | 91,63% | 49,08% | 50,92% | +1,83% |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,7200 | No disponible |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ronda los 220-250 MB (110 M de parametros); con los pesos base de BERT-Base cargados en FP32, alrededor de 450 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento se realizo en una RTX 3090 de 24 GB con un pico de 12.029 MB.
- Cabe en GPU consumer: si, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: Transformers con `trust_remote_code=True` o la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se registro un throughput efectivo de 33.298,2 tokens/s en una RTX 3090; no hay datos de latencia de inferencia publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-hybrid-attention-sst2` | 110 M (atencion + cabeza publicadas) | No disponible | 50,92% | MIT | Hugging Face, requiere codigo remoto |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63% (referencia en la model card) | Apache 2.0 | Hugging Face |
| BERT-Base ajustado en SST-2 (referencia habitual) | 110 M | 512 tokens | En torno al 91-93% segun la model card del profesor | Apache 2.0 | Hugging Face |

La comparativa muestra que el modelo destilado con atencion hibrida queda muy por debajo del profesor en precision, por lo que no es un sustituto funcional de BERT-Base para clasificacion de sentimiento.

## Limitaciones y advertencias

- Precision del 50,92% en SST-2: practicamente equivalente a una clasificacion aleatoria en una tarea binaria; no debe usarse en produccion para analisis de sentimiento.
- La entropia cruzada de validacion (0,7200) indica probabilidades mal calibradas.
- Requiere `trust_remote_code=True` y ejecucion de codigo remoto (`modeling_neuralops_bert.py`), lo que implica revisar el codigo antes de desplegarlo en entornos sensibles.
- Depende de descargar los pesos congelados de `bert-base-uncased` en tiempo de carga; el repositorio no es autocontenido.
- Solo ingles y solo clasificacion binaria de sentimiento; no admite otras tareas sin reentrenamiento.
- La model card no documenta sesgos, datos de preentrenamiento ni evaluaciones de robustez; el riesgo de sesgos heredados de BERT-Base no esta analizado.
- La licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` tiene su propia licencia (Apache 2.0) que debe respetarse.
- El proyecto es experimental y con muy poca adopcion (37 descargas, 0 likes en el momento de la consulta); no hay garantia de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-hybrid-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
