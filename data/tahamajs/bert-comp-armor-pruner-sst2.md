# tahamajs/bert-comp-armor-pruner-sst2

## Resumen
`tahamajs/bert-comp-armor-pruner-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado en GLUE SST-2 y comprimido fisicamente mediante el motor `armor_pruner` (`ARMORPruner`) de la libreria NeuralOps, en el rango seleccionado `k=256`. El autor mantiene la arquitectura BERT-base original (12 capas, dimension oculta 768) pero almacena una topologia comprimida de 151.951.106 parametros frente a los 109.483.778 declarados para el modelo base en la model card, con una reduccion declarada del 38,79 % y una ratio de compresion fisica de 0,721x.

El modelo resuelve una tarea concreta de clasificacion binaria de sentimiento (0 = negativo, 1 = positivo) sobre textos en ingles, y su interes esta en el compromiso entre compresion y precision: declara un 91,40 % de accuracy en la validacion de SST-2 frente al 91,63 % de su linea base docente, una diferencia de -0,23 puntos. El repositorio ocupa 0,3 GB, la licencia es MIT, se publica con la libreria `neuralops` y no esta integrado de forma nativa en el pipeline estandar de `transformers`: la carga requiere reconstruir la topologia comprimida con `compress_model`.

Se trata de un modelo de nicho, con 40 descargas y 0 me gusta en el momento de la consulta, orientado a experimentos de compresion de modelos y no a despliegues genericos de clasificacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (12 capas, dimension oculta 768) con topologia comprimida por `armor_pruner` |
| Parametros totales | 151.951.106 en el checkpoint comprimido (el autor declara 109.483.778 para el modelo base) |
| Parametros activos | No aplica (denso, no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base BERT-base admite hasta 512 tokens) |
| Tipos de cuantizacion | No disponible; la model card menciona que el state dict puede incluir factores de bajo rango y buffers de cuantizacion, sin detallar formatos |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); no se publican pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo parte de `google-bert/bert-base-uncased`, un encoder transformer bidireccional de 12 capas y 768 unidades ocultas, y anade una cabeza de clasificacion con `num_labels=2`. Sobre esa base se aplica `ARMORPruner`, un compresor de poda estructural del registro `COMPRESSOR_REGISTRY` de NeuralOps. La compresion se evalua en cuatro rangos (`k=256, 128, 64 y 32`) y el checkpoint publicado corresponde al rango `k=256`; la model card indica que en ese rango no fue necesario aplicar recuperacion LoRA ("LoRA Recovery Applied: False").

El procedimiento de evaluacion descrito por el autor aplica curacion LoRA (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) cuando la compresion zero-shot degrada la accuracy mas de 2,0 puntos porcentuales junto con una reduccion superior a 1,10x. Las evaluaciones se hicieron fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la particion de validacion de SST-2. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni si hubo etapas de RLHF o DPO; el dataset de evaluacion/afinado citado es `nyu-mll/glue` (configuracion `sst2`).

## Capacidades
- Clasificacion binaria de sentimiento en ingles sobre frases de SST-2 (etiquetas 0 y 1).
- Clasificacion de texto corto a partir de entradas tokenizadas con el vocabulario `bert-base-uncased`.
- Compresion fisica del checkpoint respecto al modelo base, pensada para escenarios con restricciones de almacenamiento o memoria.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documentan capacidades de generacion de texto abierta, codigo, matematicas, vision, audio ni modo de razonamiento.
- Multilingue: no; unicamente ingles.

## Casos de uso
- Analisis de sentimiento en resenas o comentarios en ingles: el modelo emite directamente una de dos clases sobre textos cortos, con 91,40 % de accuracy declarado en la validacion de SST-2, adecuado para preetiquetado masivo donde no se requiere un modelo de mayor tamano.
- Filtrado previo de menciones en redes sociales: clasificar mensajes como positivos o negativos antes de un analisis mas profundo, aprovechando el reducido tamano del checkpoint (0,3 GB de repositorio) para ejecutarlo en paralelo en varios procesos.
- Investigacion en compresion de modelos: el repositorio incluye `compression_summary.json` con la telemetria de los rangos 256, 128, 64 y 32, lo que permite reproducir la curva de Pareto accuracy-reduccion de parametros declarada.
- Servicio interno de moderacion o enrutado de tickets: como componente de triaje que etiqueta la polaridad de un mensaje y lo envia a la cola correspondiente, con inferencia en CPU o GPU pequena.
- Evaluacion comparativa de tecnicas de poda: sirve como referencia cuantitativa frente a otros compresores de NeuralOps sobre la misma tarea y el mismo modelo base.
- Prototipado academico de aplicaciones de PLN en ingles: punto de partida con un modelo conocido (BERT-base) y un checkpoint comprimido que reduce coste de almacenamiento sin cambios de interfaz relevantes.

## Benchmarks y rendimiento
Los resultados de la tabla son los declarados por el autor en el model-index y en la model card; no han sido verificados.

| Tarea | Dataset | Metrica | Valor declarado |
|---|---|---|---|
| Clasificacion de sentimiento | GLUE SST-2 (validacion, 872 muestras) | Accuracy | 91,40 % |
| Linea base docente (no esta en el model-index, dato de la model card) | GLUE SST-2 | Accuracy | 91,63 % |

Evaluacion multi-rango declarada por el autor (RTX 3090, 24 GB):

| Rango (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy tras curacion | Diferencia frente al docente (91,63 %) |
|---|---|---|---|---|---|
| 256 (publicado) | 0,72x | 151.951.106 (-38,8 %) | 91,40 % | 91,40 % | -0,23 pp |
| 128 | 0,84x | 130.717.442 (-19,4 %) | 90,83 % | 90,83 % | -0,80 pp |
| 64 | 0,91x | 120.100.610 (-9,7 %) | 89,79 % | 89,79 % | -1,84 pp |
| 32 | 0,95x | 114.792.194 (-4,8 %) | 88,42 % | 88,42 % | -3,21 pp |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas distintas de SST-2.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de la familia BERT-base (109 millones de parametros), una inferencia en float32 en memoria requiere aproximadamente 0,4 GB de pesos, y menos en float16 o int8.
- GPU recomendadas: no especificadas por el autor. La evaluacion declarada se realizo en NVIDIA GeForce RTX 3090 (24 GB).
- El checkpoint deberia caber sin problemas en GPU de gama de consumo (por tamano de pesos, inferior a 1 GB en float32), pero no hay mediciones publicadas especificas de este checkpoint.
- Opciones de despliegue: requiere la libreria `neuralops`. La carga se hace reconstruyendo la topologia con `compress_model(model, {"compressors": [{"method": "armor_pruner", "rank": 256}]})` sobre `google-bert/bert-base-uncased`, seguida de `load_state_dict(state_dict, strict=False)`. Tambien existe el asistente `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, por lo que su despliegue fuera de `neuralops` no esta soportado segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Accuracy SST-2 (declarada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-armor-pruner-sst2` | 151.951.106 (comprimido) | No disponible (BERT-base: hasta 512 tokens) | 91,40 % (validacion) | MIT | Hugging Face, requiere `neuralops` |
| Linea base docente citada (BERT-base afinado en SST-2) | 109.483.778 | Hasta 512 tokens | 91,63 % | Segun el modelo base (no disponible) | No identificado como repo concreto |
| `google-bert/bert-base-uncased` | 109.483.778 | Hasta 512 tokens | No declarado para SST-2 | Apache 2.0 (segun el modelo base) | Hugging Face, `transformers` |
| `k=128`, `k=64`, `k=32` del mismo zoo | 130.717.442 / 120.100.610 / 114.792.194 | No disponible | 90,83 % / 89,79 % / 88,42 % | MIT | Solo configuraciones evaluadas, no publicadas como checkpoints en este repo |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio proyecto y al modelo base.

## Limitaciones y advertencias
- La model card declara 151.951.106 parametros en el checkpoint comprimido, un valor superior a los 109.483.778 del modelo base y dificil de conciliar con la reduccion declarada del 38,79 %; conviene verificar los conteos antes de citarlos en produccion.
- No hay pesos en safetensors ni en GGUF; la carga precisa `pytorch_model.bin` y la libreria `neuralops`, por lo que el checkpoint no funciona con los flujos estandar de `transformers` sin el paso de reconstruccion.
- La carga se hace con `load_state_dict(..., strict=False)`, lo que puede enmascarar claves no cargadas correctamente; se recomienda verificar que las predicciones coinciden con la accuracy declarada.
- El resultado de 91,40 % esta declarado como no verificado (`verified: false`) en el model-index.
- Monolingue en ingles: el rendimiento fuera del ingles no esta evaluado.
- Riesgo de alucinacion: no aplica a generacion abierta, pero si existen errores de clasificacion en dominios alejados de SST-2 (resenas de peliculas), ya que no se documenta generalizacion a otros corpus.
- No se documentan sesgos demograficos, sociales ni linguistischeos; al tratarse de BERT-base sin informacion adicional de afinado, aplican los sesgos conocidos de su corpus de preentrenamiento.
- Licencia MIT, lo que permite uso comercial; la licencia del modelo base debe revisarse por separado.
- Al tratarse de un modelo experimental de un zoo de compresion, no se documentan garantias de soporte, versionado ni mantenimiento del formato.
- El artefacto ocupaba 0,3 GB en el repositorio y contaba con 40 descargas en el momento de la consulta.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/tahamajs/bert-comp-armor-pruner-sst2
- Licencia (NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor `armor_pruner`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/armor_pruner.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
