# tahamajs/bert-residual-svd-attention-sst2

## Resumen

`tahamajs/bert-residual-svd-attention-sst2` es un checkpoint de clasificación de sentimiento derivado de `google-bert/bert-base-uncased` en el que las doce capas de atención softmax cuadrática del transformer original han sido sustituidas por un mecanismo denominado `residual_svd_attention`, perteneciente a la librería NeuralOps. El autor es Taha Majlesi (usuario `tahamajs`) y el modelo se distribuye bajo licencia MIT. No se trata de un modelo de propósito general, sino de una pieza de investigación sobre eficiencia atencional: el objetivo es demostrar que una atención subcuadrática puede destilarse hasta recuperar buena parte de la precisión del profesor cuadrático en una tarea concreta.

El modelo resuelve un problema acotado: clasificación binaria de secuencias (positivo/negativo) sobre la tarea SST-2 del benchmark GLUE, en inglés. Su relevancia no está en el rendimiento absoluto —queda muy por debajo del BERT-base original— sino en el método: un protocolo de destilación con caché offline de representaciones que evita mantener el profesor en VRAM, ejecutado en una única RTX 3090 en 76 segundos y 164 pasos de optimización.

Arquitectura transformer encoder tipo BERT-base (110M parámetros), con contexto estándar de 512 tokens y atención reemplazada por `residual_svd_attention` de complejidad efectiva O(N) u O(N log N). El repositorio solo aloja los pesos de atención y la cabeza de clasificación en FP16 (~55 MB); el resto de pesos base se reconstruye en tiempo de carga desde `bert-base-uncased`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base) con atencion `residual_svd_attention` subcuadratica en las 12 capas |
| Parametros totales | 110M (heredados de BERT-base; el repo solo distribuye los pesos de atencion y la cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite estandar de BERT-base; no se especifica otro en la model card) |
| Tipos de cuantizacion | FP16 en los pesos distribuidos; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB) con codigo remoto (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` congelado y sustituye el bloque de multi-head attention por `residual_svd_attention`, un mecanismo que el autor describe como de complejidad efectiva subcuadratica (O(N) u O(N log N) frente a O(N^2) de la MHA estandar). Los pesos base permanecen congelados; solo se entrenan los parametros de atencion y la cabeza de clasificacion, serializados de forma modular. La reconstruccion completa del modelo se hace en carga mediante un shim de codigo remoto (`modeling_neuralops_bert.py`) que inicializa los pesos congelados desde `bert-base-uncased` y aplica encima los pesos destilados.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation, en dos etapas: primero una alineacion de subespacio oculto y despues una combinacion de KL sobre logits y entropia cruzada de la tarea. La destilacion se ejecuto en una NVIDIA GeForce RTX 3090 (24 GB) con 164 pasos de optimizacion, 76 segundos de duracion, throughput efectivo de 17.675,9 tokens/s y un pico de VRAM de 6.972 MB, sin asignacion de VRAM para el profesor gracias al cacheado offline de representaciones. No se detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles.
- Inferencia sobre secuencias de hasta 512 tokens.
- Carga modular: solo se descargan los pesos de atencion y la cabeza, reconstruyendo el resto desde BERT-base.
- Compatible con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`.
- Integracion con la API de alto nivel de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue: limitada al ingles.

## Casos de uso

- Clasificacion de resenas de producto o peliculas en ingles: el modelo devuelve una etiqueta binaria de sentimiento sobre textos de hasta 512 tokens, adecuado para pipelines de analisis de opinion a pequena escala.
- Filtrado de comentarios en foros o redes: uso como clasificador ligero de polaridad para moderacion o priorizacion de contenido.
- Prototipado de investigacion en atencion subcuadratica: sirve como referencia reproducible para comparar mecanismos de atencion eficiente sobre una tarea estandar de GLUE.
- Docencia y experimentacion con destilacion: el protocolo de cacheado offline del profesor y el bajo coste (76 s en una RTX 3090) lo hacen util para demostrar tecnicas de knowledge distillation.
- Evaluacion de infraestructura: al ocupar ~55 MB de pesos descargables y reconstruir el resto en carga, es util para probar flujos de serializacion modular y codigo remoto en Hugging Face.
- Baseline interno para experimentos de eficiencia: punto de comparacion frente a BERT-base completo en tareas de clasificacion cuando el objetivo es medir el coste de sustituir la atencion cuadratica.
- Analisis de sentimiento en lotes pequenos o entornos con VRAM limitada: el checkpoint destilado permite inferencia en GPUs de consumo sin cargar un modelo de gran tamano.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Precision GLUE SST-2 | 91,63% | 54,59% | 78,67% | +24,08% |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,5393 | — |

Datos de entrenamiento reportados por el autor: 164 pasos, 76,0 s, 17.675,9 tokens/s, pico de VRAM 6.972 MB en RTX 3090. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP32 ronda los 440 MB; en FP16, en torno a 220 MB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor valido el entrenamiento en una RTX 3090 (24 GB), pero la inferencia no requiere esa capacidad.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API de NeuralOps (`neuralops.hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras de inferencia; solo se reporta throughput de entrenamiento (17.675,9 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-residual-svd-attention-sst2` | 110M (solo atencion distribuida) | 512 | 78,67% | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 110M | 512 | 91,63% | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` (referencia de la tarea) | 110M | 512 | no disponible en la informacion | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 | no disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; los valores de SST-2 de los modelos de referencia no se han incluido para no inventar cifras.

## Limitaciones y advertencias

- Rendimiento muy inferior al profesor: 78,67% frente a 91,63% en SST-2, una diferencia de 13 puntos porcentuales que lo descarta para produccion sensible a la precision.
- Entropia cruzada de validacion alta (0,5393 frente a 0,2428 del profesor), lo que indica menor calibracion de las probabilidades.
- Solo ingles: no hay soporte multilingue ni evaluacion en otros idiomas.
- Solo clasificacion binaria de sentimiento: no es un modelo generativo ni de proposito general.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar `modeling_neuralops_bert.py` antes de usarlo en produccion.
- Dependencia de la libreria NeuralOps y del repositorio base `bert-base-uncased` para reconstruir el modelo completo; el repositorio no es autocontenido.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si de predicciones erroneas por la brecha de precision frente al profesor.
- Licencia MIT permite uso comercial, pero el modelo base BERT-base-uncased esta bajo Apache 2.0; conviene revisar ambas.
- Sin likes ni adopcion relevante (0 likes, 114 descargas) y sin validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-residual-svd-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del repositorio NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
