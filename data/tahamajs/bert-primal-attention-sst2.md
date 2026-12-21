# tahamajs/bert-primal-attention-sst2

## Resumen

`tahamajs/bert-primal-attention-sst2` es un checkpoint de clasificacion de secuencias derivado de `google-bert/bert-base-uncased` (110 M de parametros) en el que los bloques de atencion softmax cuadratica de sus 12 capas transformer se han sustituido por el mecanismo `primal_attention` de la libreria NeuralOps. El objetivo es reducir la complejidad computacional de la atencion de O(N²) a un regimen subcuadratico (O(N) u O(N log N)) manteniendo la calidad de clasificacion en tareas de comprension del lenguaje.

El modelo se ha ajustado y evaluado sobre la tarea SST-2 del benchmark GLUE (analisis de sentimiento binario en ingles) mediante un protocolo de destilacion por representaciones en cache, con alineamiento de subespacios ocultos y KL sobre logits. En la particion de validacion de SST-2 (872 ejemplos) alcanza un 91,86 % de exactitud, frente al 91,63 % del profesor `bert-base-uncased`, con una perdida de 0,23 puntos porcentuales.

Su relevancia practica esta en el formato de serializacion: el repositorio solo publica los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, ~55 MB), y reconstruye el resto del modelo base en tiempo de carga mediante codigo remoto. Es un caso de estudio de atencion subcuadratica aplicada a un encoder pequeno, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion `primal_attention` subcuadratica en las 12 capas |
| Parametros totales | 110 M (heredados de `bert-base-uncased`); pesos publicados en el repo: solo atencion + cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; hereda la de `bert-base-uncased` (512 tokens) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en FP16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (FP16, `attention_weights.safetensors`), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parametros) y reemplaza la atencion multi-cabeza estandar por `primal_attention`, un mecanismo de atencion subcuadratica con coste efectivo O(N) u O(N log N). El resto de la arquitectura (embeddings, capas feed-forward, normalizacion) se mantiene congelado y se inicializa desde el modelo base en el momento de la carga, de modo que el repositorio solo almacena los tensores de atencion y la cabeza de clasificacion.

El ajuste se realizo con el protocolo NeuralOps Cached Representation Distillation: una primera etapa de alineamiento de subespacios ocultos y una segunda etapa con perdida KL sobre logits mas entropia cruzada de la tarea. El entrenamiento se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB durante 283,0 s, con 4 pasos de optimizacion, un throughput efectivo de 115,8 tokens/s y un pico de VRAM de 8107 MB; el cacheo offline de representaciones del profesor elimina la necesidad de mantener el profesor en memoria GPU. Los datos de entrenamiento son el split de entrenamiento de SST-2 (GLUE).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (0 = negativo, 1 = positivo) sobre secuencias de texto.
- Clasificacion de secuencias cortas y medias, con la ventana de 512 tokens heredada de BERT-Base.
- Inferencia con `AutoModelForSequenceClassification` de Transformers mediante `trust_remote_code=True`, o con la API `neuralops.hub`.
- Carga modular: reconstruye los pesos congelados del modelo base y aplica los pesos de atencion destilados en tiempo de ejecucion.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, agentes, vision ni audio.
- Capacidad multilingue: no disponible (solo ingles).

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una etiqueta binaria por secuencia con un coste de inferencia reducido gracias a la atencion subcuadratica, adecuado para lotes grandes de textos cortos.
- Moderacion de contenido en pipelines de ingestion: clasificacion rapida de mensajes o titulares como positivos/negativos para priorizar revisiones humanas, con un footprint de pesos de ~55 MB mas el modelo base.
- Filtrado de feedback en encuestas NPS: procesamiento por lotes de respuestas abiertas en ingles para separar senales positivas y negativas antes de un analisis mas profundo.
- Investigacion sobre atencion subcuadratica: banco de pruebas reproducible para comparar `primal_attention` frente a atencion softmax cuadratica en un encoder estandar con una metrica publica (SST-2) y un protocolo de destilacion documentado.
- Evaluacion de tecnicas de destilacion con cache de representaciones: el checkpoint sirve como referencia para validar el protocolo NeuralOps Cached Representation Distillation con bajo consumo de VRAM (8107 MB de pico en una RTX 3090).
- Prototipado de clasificadores de texto con requisitos de memoria ajustados: al no requerir re-subir los 450 MB del modelo base, la distribucion y el versionado del artefacto son mas ligeros en entornos de CI o despliegues contenerizados.
- Baseline en experimentos de eficiencia: punto de comparacion para medir latencia y throughput de mecanismos de atencion alternativos sobre BERT-Base en tareas GLUE.

## Benchmarks y rendimiento

Evaluacion sobre la particion de validacion de GLUE SST-2 (872 ejemplos de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`primal_attention`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 92,09 % | 91,86 % | -0,23 pp |
| Entropia cruzada de validacion | 0,2428 | No calibrado | 0,2649 | Convergido |

Telemetria de entrenamiento: 283,0 s, 4 pasos de optimizacion, 115,8 tokens/s, pico de VRAM de 8107 MB en una RTX 3090 de 24 GB.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint publicado ocupa ~55 MB en FP16, pero la carga completa reconstruye `bert-base-uncased` (110 M de parametros), por lo que el consumo real ronda los 450 MB en FP16 mas activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor documento el entrenamiento en una NVIDIA GeForce RTX 3090 de 24 GB (pico de 8107 MB).
- Cabe en GPU consumer: si, incluidas GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090 y similares; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API `neuralops.hub` (`load_surgeried_model` o `load_pretrained_bert`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato modular con codigo remoto complica su exportacion a GGUF.
- Latencia y throughput: no se publican cifras de inferencia; el unico dato de throughput es de entrenamiento (115,8 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-primal-attention-sst2` | 110 M (solo atencion + cabeza publicadas) | 512 (heredado) | 91,86 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (segun la model card) | Apache 2.0 | Hugging Face, Transformers nativo |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, Transformers nativo |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, Transformers nativo |

La ventaja diferencial del modelo es la atencion subcuadratica y el formato de pesos modular; sus alternativas directas ofrecen carga nativa sin codigo remoto y, en el caso de DistilBERT, un tamano menor.

## Limitaciones y advertencias

- Solo clasificacion binaria de sentimiento en ingles; no es un modelo generativo ni multilingue.
- El rendimiento se ha medido unicamente en SST-2 (872 ejemplos); no hay evidencia publicada de generalizacion a otras tareas GLUE ni a dominios distintos.
- Requiere `trust_remote_code=True` y ejecuta codigo remoto (`modeling_neuralops_bert.py`) al cargar, lo que implica una superficie de riesgo de seguridad y una dependencia de la libreria `neuralops`.
- El checkpoint no es autocontenido: depende de descargar `bert-base-uncased` para reconstruir los pesos congelados, por lo que el footprint real de despliegue es mayor que los ~55 MB anunciados.
- La model card incluye dos bloques de citacion con URLs y organizaciones distintas (`tahamajs/NeuralOps` y `Hooshaai/bert-primal-attention-sst2`), lo que introduce ambiguedad sobre la procedencia y el mantenimiento del artefacto.
- El entrenamiento consta de solo 4 pasos de optimizacion; la entropia cruzada de validacion empeora ligeramente tras la destilacion (0,2649 frente a 0,2428 del profesor), lo que sugiere una calibracion de probabilidades peor aunque la exactitud sea similar.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos ambiguos, sarcasticos o fuera de dominio.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo base `bert-base-uncased` mantiene su propia licencia Apache 2.0, que debe respetarse al redistribuir.
- Los datos de contexto y cuantizacion no estan documentados de forma explicita; cualquier uso en produccion con secuencias largas debe validarse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-primal-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
