# Qucy/phoenix-qwen36-35b

## Resumen

Phoenix Qwen3.6-35B-A3B LoRA es un adaptador LoRA de rango 32 desarrollado por el usuario Qucy sobre el modelo base Qwen/Qwen3.6-35B-A3B-FP8, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones de parametros activos. El adaptador esta especializado en una tarea muy concreta: la deteccion de alertas y la clasificacion de riesgos en comunicaciones, evaluada sobre un benchmark sintetico propio denominado Phoenix, que abarca 29 categorias de riesgo.

El modelo resuelve un problema de vigilancia y moderacion de comunicaciones: dado un mensaje, decide si constituye una alerta y, en caso afirmativo, asigna una categoria de riesgo. Su relevancia practica es limitada pero acotada: se trata de un adaptador experimental con 44 pasos de optimizacion, cero descargas y cero likes en el momento de la ficha, pensado para validar un pipeline de clasificacion sobre datos sinteticos y no como un modelo de proposito general.

La ficha describe el adaptador y su modelo base; los datos de arquitectura, contexto y cuantizacion del base se indican solo cuando estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre modelo base MoE Qwen3.6-35B-A3B-FP8 |
| Parametros totales | 35.000 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | 3.000 millones (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 en el modelo base; cuantizaciones del adaptador no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (adaptador y modelo base) |
| Formato de pesos | Adaptador PEFT/LoRA; pesos del base en safetensors (formato estandar de Qwen, no confirmado en la informacion) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 acoplado a un modelo base de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. El modelo base se distribuye en formato FP8 y esta licenciado bajo Apache 2.0. El adaptador se entreno durante 44 pasos de optimizacion sobre el benchmark sintetico Phoenix, un conjunto de comunicaciones sinteticas disenado para evaluar deteccion de alertas y clasificacion top-1 en 29 categorias de riesgo.

El conjunto de test reservado contenia 3.926 comunicaciones sinteticas: 1.979 alertas etiquetadas, 1.332 alertas de alta severidad (niveles 5 y 6) y 1.947 no alertas. La puntuacion de alerta se define como la probabilidad del codigo de respuesta "yes" normalizada sobre los codigos "yes" y "no". El autor indica que el benchmark utilizo el sampler nativo de Qwen de Fastino y advierte de que otros stacks de serving pueden requerir soporte para el layout de capas MoE del adaptador. No se dispone de informacion sobre la composicion del dataset de entrenamiento, el numero de tokens vistos ni sobre el uso de RLHF o DPO.

## Capacidades

- Clasificacion binaria de alerta sobre comunicaciones (alerta / no alerta).
- Clasificacion top-1 en 29 categorias de riesgo sobre mensajes etiquetados como alerta.
- Deteccion de alertas de alta severidad (niveles 5 y 6).
- Inferencia sobre el modelo base Qwen3.6-35B-A3B-FP8, que aporta las capacidades generales de generacion de texto del base (no detalladas en la informacion disponible).
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingues: no disponibles en la informacion proporcionada para este adaptador.
- No se documentan modos de pensamiento (etiquetas think), vision ni audio.

## Casos de uso

- Moderacion de comunicaciones en plataformas: el adaptador puede puntuar mensajes con una probabilidad de alerta y asignar una de las 29 categorias de riesgo, lo que permite priorizar revision humana sobre los casos de mayor severidad.
- Triaje de bandeja de entrada de seguridad: con un umbral de corte cercano a 0,798, el modelo captura el 97,6% de los casos de alta severidad con 28 falsas alertas sobre el conjunto de test, lo que lo hace util para prefiltrar volumen antes de la revision manual.
- Monitorizacion de canales de comunicacion internos: integrado en un pipeline de ingestion, el adaptador clasifica mensajes en tiempo casi real y enruta las alertas de nivel 5 y 6 a un flujo de escalado.
- Evaluacion de sistemas de deteccion: el benchmark Phoenix y este adaptador sirven como referencia para comparar pipelines de clasificacion de riesgo sobre datos sinteticos.
- Generacion de conjuntos de entrenamiento: las predicciones del adaptador pueden usarse para etiquetar preliminarmente comunicaciones sinteticas antes de la revision humana.
- Investigacion en clasificacion de riesgos: el adaptador permite estudiar el comportamiento de un LoRA de rango 32 sobre un MoE de 35B en una tarea de clasificacion acotada, con un coste de entrenamiento bajo (44 pasos).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test reservado (3.926 comunicaciones sinteticas, 1.979 alertas etiquetadas, 1.332 de alta severidad, 1.947 no alertas):

| Punto de operacion | Falsas alertas | Casos de alta severidad detectados |
|---|---:|---:|
| Corte de validacion congelado (~0,798187) | 28 | 1.300 / 1.332 (97,6%) |
| Recall de alta severidad emparejado al 97% en holdout | 22 | 1.293 / 1.332 (97,1%) |

Precision top-1 en categoria de riesgo: 54,9% (1.086 de 1.979 alertas etiquetadas).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el modelo base tiene 35.000 millones de parametros totales en FP8, lo que implica del orden de 35 GB solo para pesos, mas overhead de activaciones y KV cache; el adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: no disponibles. Por tamano del base, el despliegue en FP8 requiere GPUs de centro de datos (A100 80GB, H100 80GB o similares); no cabe en GPUs de consumo de 24 GB sin cuantizacion adicional del base.
- Cabe en consumer GPU: no con el base en FP8; requeriria cuantizacion del modelo base a 4 bits o inferior, no documentada para este adaptador.
- Opciones de despliegue: el autor menciona el sampler nativo de Qwen de Fastino para el benchmark y advierte de que otros stacks de serving pueden necesitar soporte para el layout MoE del adaptador. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador es especifico de una tarea (clasificacion de riesgo en comunicaciones sinteticas) y no se han publicado comparaciones con otros adaptadores o clasificadores.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoenix Qwen3.6-35B-A3B LoRA | 35B base (3B activos), LoRA rango 32 | no disponible | 97,6% recall alta severidad, 54,9% top-1 | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador se entreno y evaluo exclusivamente sobre datos sinteticos; su comportamiento sobre comunicaciones reales no esta validado.
- La precision top-1 en categoria de riesgo es del 54,9%, insuficiente para asignacion automatica de categoria sin revision humana.
- Con 44 pasos de optimizacion, el adaptador puede estar infraentrenado y mostrar deriva respecto al modelo base.
- El aviso del autor sobre el layout MoE implica que la portabilidad entre stacks de serving no esta garantizada.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador se distribuyen sin garantias y con cero adopcion registrada (0 descargas, 0 likes).
- El pipeline de la ficha aparece como "no disponible", lo que complica la integracion automatica.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Qucy/phoenix-qwen36-35b
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B-FP8
- Licencia: https://huggingface.co/Qucy/phoenix-qwen36-35b/blob/main/LICENSE
