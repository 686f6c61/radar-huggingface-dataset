# ThakurLabsAI/TESSERA

## Resumen

TESSERA-Log es un modelo simbolico adaptativo de secuencias de eventos, desarrollado por Usama Thakur (ThakurLabsAI), que predice el siguiente evento semantico de forma causal en flujos de logs de software. No es un transformer ni un modelo de lenguaje neuronal: su nucleo, heredado de una implementacion previa denominada BioUM02, mantiene estructuras acotadas de atomos y complejos, contadores, retroalimentacion, decaimiento por recencia y un estado de ciclo de vida con forma de energia. La configuracion Full habilita composicion y retroalimentacion, con un presupuesto de 262.144 estructuras logicas y orden de contexto 16.

El modelo se publica como release candidate de investigacion (v0.1.2) e incluye tres checkpoints preentrenados para dominios concretos de LogHub-2.0 (HDFS, BGL y Spark), junto con adaptadores semanticos, centroides, codigo de inferencia y artefactos de evaluacion. Su relevancia actual es metodologica: explora una alternativa no neuronal y no basada en gradientes al modelado de secuencias, con adaptacion online evento a evento, y publica una comparativa honesta frente a referencias simbolicas y neuronales en la tarea de prediccion del siguiente evento semantico en logs.

Es importante senalar que el repositorio tiene 0 descargas, 0 likes y un tamano de 0.0 GB en el momento de la consulta, y que la licencia figura como no disponible, con el propio autor indicando que es un release candidate privado hasta resolver las cuestiones de licencia y redistribucion recogidas en `LICENSE_STATUS.md`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Simbolica adaptativa no basada en gradientes (nucleo BioUM02 con atomos, complejos, contadores, retroalimentacion y decaimiento) |
| Parametros totales | No disponible (no es una red neuronal; el presupuesto es de 262.144 estructuras logicas, que no equivale a un recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Orden de contexto 16 (configuracion Full seleccionada) |
| Tipos de cuantizacion | No aplica / no disponible (estado simbolico en Python y NumPy, sin pesos neuronales que cuantizar) |
| Idiomas soportados | No disponible (opera sobre IDs de evento semanticos derivados de plantillas de log) |
| Licencia | No disponible (el autor indica release candidate privado pendiente de resolver en `LICENSE_STATUS.md`) |
| Formato de pesos | No disponible (checkpoints portables de estado simbolico; no se especifica formato de fichero) |

## Arquitectura y entrenamiento

El nucleo BioUM02 mantiene estructuras acotadas de atomos y complejos con contadores, retroalimentacion, recencia y decaimiento, y un estado de ciclo de vida con forma de energia. La configuracion Full anade composicion y retroalimentacion. El modelo no usa gradientes para su actualizacion: la adaptacion se realiza de forma online, evento a evento, mediante `observe` o `step` (que predice primero y solo despues actualiza con el evento observado). La inferencia del nucleo simbolico se ejecuta en CPU con Python y NumPy, sin importar PyTorch ni CUDA.

La evaluacion v1.2 procesa 31.874.118 eventos de LogHub-2.0 en HDFS, BGL y Spark, con 6.374.825 eventos reservados para test. El parser y los centroides semanticos se ajustan sobre la particion de entrenamiento y cada evento de test se puntua antes de cualquier actualizacion online. La interfaz de inferencia consume IDs de evento semanticos producidos por un adaptador de dominio: las plantillas exactas de entrenamiento se mapean directamente y las plantillas no vistas pueden embeberse con una revision fijada de MiniLM (dependencia opcional `semantic-encoder`). El parseo de logs crudos con Drain es un paso separado que no forma parte de este release.

## Capacidades

- Prediccion causal del siguiente evento semantico en flujos de logs de software (`predict_next`, con `top_k`).
- Adaptacion online evento a evento de secuencias de eventos, con actualizacion tras cada observacion.
- Modelado de contexto de orden 16 sobre IDs de evento.
- Composicion y retroalimentacion en la configuracion Full.
- Mapeo de plantillas exactas de entrenamiento sin modelo de embeddings.
- Embedding de plantillas no vistas mediante MiniLM (dependencia opcional, ejecutable en CPU).
- Tres dominios preentrenados con vocabularios y centroides propios: HDFS, BGL y Spark.
- No soporta generacion de lenguaje natural ni generacion de codigo.
- No soporta tool calling, function calling ni razonamiento multi-paso de tipo agente.
- No incluye vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en prediccion causal de eventos de log: usar los checkpoints HDFS, BGL o Spark para reproducir la evaluacion prequencial (puntuar antes de actualizar) y comparar con referencias simbolicas y neuronales bajo el mismo protocolo.
- Experimentos de adaptacion online de flujos de eventos: alimentar una secuencia en directo con `step` para medir como evoluciona la NLL a medida que el modelo observa eventos nuevos, sin reentrenamiento por lotes.
- Comparativa metodologica de computacion simbolica adaptativa: emplear TESSERA-Log Full como linea base no neuronal frente a VOM estatico, PPM-C, GRU y transformer en tareas de prediccion de secuencias.
- Diagnostico en tiempo de ejecucion en pipelines de fiabilidad: integrar el predictor sobre un parser Drain existente para anticipar el siguiente evento semantico de un flujo de log y estudiar su utilidad como senal de diagnostico (sin asumir deteccion de anomalias en produccion).
- Analisis de latencia de primer evento: cargar un checkpoint, alimentar un prefijo de calentamiento y medir latencia y acierto del primer evento en un flujo vivo, tal como propone el ejemplo `semantic_event_inference.py`.
- Estudio de coste computacional en CPU: ejecutar el nucleo simbolico en entornos sin GPU, dado que la inferencia no depende de PyTorch ni CUDA, y comparar el presupuesto de estructuras logicas frente al coste de modelos neuronales.
- Investigacion sobre transferencia entre corpus: utilizar el experimento de transferencia entre corpus como evaluacion separada para estudiar el comportamiento en corpus de logs no vistos.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la tarea de prediccion causal del siguiente evento semantico, medidos como NLL online en nats por evento (menor es mejor), con la configuracion TESSERA-Log Full de 262.144 estructuras logicas, orden de contexto 16 y semilla 137:

| Corpus | TESSERA-Log Full | Static-VOM | PPM-C-style | GRU online* | Transformer online* |
|---|---:|---:|---:|---:|---:|
| HDFS | 0.45581 | 0.44895 | 0.60340 | 0.44124 | 0.44037 |
| BGL | 0.33076 | 0.31354 | 0.41676 | 0.32685 | 0.33235 |
| Spark | 0.40483 | 0.36213 | 0.34753 | 0.25551 | 0.26349 |

Las referencias neuronales se reportan como online con lotes diferidos (batch size 512), mientras que TESSERA-Log y las referencias simbolicas actualizan evento a evento; el propio autor advierte que no son comparaciones con la misma cadencia. Los checkpoints seleccionados de TESSERA-Log Full usan la semilla 137, frente a tres semillas en las referencias neuronales. La ablacion v1.2 indica que Full mejora a Primary en configuraciones equivalentes, con la mayor estimacion puntual en Spark, y se califica como ablacion interna de arquitectura, no como prueba de superioridad frente a sistemas externos.

## Requisitos de hardware

- VRAM: no aplica para el nucleo simbolico, que se ejecuta en CPU con Python y NumPy y no importa PyTorch ni CUDA.
- GPU: no se requiere GPU para la inferencia; el pipeline original de entrenamiento y evaluacion v1.2 uso CUDA para la codificacion con MiniLM y las lineas base neuronales.
- GPU de consumo: el modelo cabe en cualquier maquina con CPU, al no depender de acelerador; no hay datos de despliegue en Raspberry Pi, ARM o microcontroladores y el autor lo desmiente explicitamente.
- Opciones de despliegue: instalacion con `pip install .` desde la raiz del repositorio y uso de `TESSERAPredictor.from_pretrained` junto con `SemanticTemplateAdapter`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras publicadas; las figuras de recursos v1.2 se midieron en el host de experimentos y no son mediciones de Raspberry Pi ni de IoT.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | NLL HDFS | NLL BGL | NLL Spark | Licencia |
|---|---|---|---:|---:|---:|---|
| TESSERA-Log Full | Simbolico adaptativo no neuronal | Orden 16 | 0.45581 | 0.33076 | 0.40483 | No disponible |
| Static-VOM | Simbolico estatico | No disponible | 0.44895 | 0.31354 | 0.36213 | No disponible |
| PPM-C-style | Simbolico de compresion | No disponible | 0.60340 | 0.41676 | 0.34753 | No disponible |
| GRU online | Neuronal recurrente | No disponible | 0.44124 | 0.32685 | 0.25551 | No disponible |
| Transformer online | Neuronal transformer | No disponible | 0.44037 | 0.33235 | 0.26349 | No disponible |

Las referencias neuronales usan actualizacion online con lotes diferidos de 512 y tres semillas; TESSERA-Log actualiza evento a evento con la semilla 137. La comparativa no esta igualada en cadencia de actualizacion.

## Limitaciones y advertencias

- No es un modelo de lenguaje general ni un generador de codigo; no debe emplearse para generacion de texto libre.
- No se ha validado para analisis de causa raiz ni para correccion automatica de errores.
- No es un detector de anomalias listo para produccion.
- No se ha demostrado superioridad universal frente a transformers, GRU, VOM ni metodos PPM.
- No hay evidencia de despliegue en Raspberry Pi, ARM o microcontroladores ni de eficiencia energetica superior.
- El rendimiento de transferencia a corpus de logs no vistos es un experimento separado y no esta establecido como capacidad general.
- La interfaz consume plantillas ya parseadas con Drain; no se aceptan lineas de log crudas sin un parser compatible.
- Los IDs de evento no son intercambiables entre dominios: HDFS, BGL y Spark tienen vocabularios, centroides y mapas de plantillas propios.
- Un predictor recien cargado parte con historial de runtime vacio; para evaluar latencia o acierto del primer evento en un flujo vivo hay que alimentar antes un prefijo de calentamiento.
- La licencia no esta disponible y el autor describe el release como candidato privado pendiente de resolver en `LICENSE_STATUS.md`; el uso comercial no puede asumirse.
- El repositorio no redistribuye datos crudos de LogHub.
- El presupuesto de 262.144 estructuras logicas no es un recuento de parametros neuronales y no debe compararse como tal.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion, al no ser un modelo generativo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/ThakurLabsAI/TESSERA
- Fichero de estado de licencia citado por el autor: `LICENSE_STATUS.md` (en el repositorio)
- Ejemplo de inferencia citado: `examples/semantic_event_inference.py` (en el repositorio)
- Artefactos de evaluacion citados: directorio `evaluation/` (en el repositorio)
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios de codigo o demos.
