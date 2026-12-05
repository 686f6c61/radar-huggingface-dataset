# Synth-NLP/laya-multilingual-massive-sint-v2-E

## Resumen

Laya multilingual massive sint v2 E es un ajuste fino del checkpoint multilingual de Laya (Convai Innovations) para clasificación de intenciones en portugues de Brasil. Lo desarrolla Synth-NLP dentro de un experimento que compara el rendimiento de datos sinteticos generados por una pipeline agentica frente a datos reales; este brazo concreto (E) se entrena con datos sinteticos v2 mas cinco familias de comandos de asistente que aportan 20 intenciones hermanas. El modelo base es un transformer con 321.908.998 parametros (aproximadamente 322 millones), empaquetado en safetensors con un repositorio de 0,7 GB.

El modelo no es un generador de texto generalista: es un clasificador de intenciones que opera mediante la API de Laya, formulando la tarea como una pregunta de eleccion multiple con criterios y opciones. Su relevancia es metodologica: permite medir si el entrenamiento con datos sinteticos reprodu ce la precision de un modelo entrenado con datos reales (0,889 en escenarios vistos y 0,728 en no vistos). La ficha se publica como modelo de investigacion en curso, con pesos derivados del modelo base y licencia Apache 2.0.

El contexto maximo, el numero de tokens de entrenamiento y la composicion exacta del dataset no se detallan en la informacion disponible; la model card solo indica la configuracion de ajuste fino (4 epocas, lote efectivo de 64, objetivo rlcd, semilla 0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (checkpoint multilingual de Laya); no se detalla la variante interna |
| Parametros totales | 321.908.998 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues (pt, pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto (intent-classification) |
| Libreria | laya |
| Modelo base | convaiinnovations/laya |
| Tamano del repositorio | 0,7 GB |
| Descargas / likes | 1 / 0 |

## Arquitectura y entrenamiento

El modelo parte del checkpoint multilingual de Laya, que se carga mediante la libreria `laya` y expone una interfaz de agente con `predict()`. La tarea se formula como una pregunta de tipo `choice` con instrucciones y un diccionario de criterios (por ejemplo, `consultar clima`, `consultar agenda`, `ligar luz`), de modo que el modelo selecciona una opcion entre las candidatas. No se especifica en la informacion disponible si la arquitectura interna es un transformer denso clasico, ni el numero de capas, dimensiones ocultas o cabezas de atencion.

El ajuste fino se realizo con la configuracion por defecto de `laya.train.finetune` 0.4.14: 4 epocas, lote efectivo de 64, objetivo `rlcd` y semilla 0, anadiendo `shuffle_options=("choice",)` para barajar las opciones. Los datos de entrenamiento son `train_laya_E.jsonl` del dataset `Synth-NLP/massive-pt-br-sintetico-v2-familias-E`, con hash sha256 registrado en `results/treino.json`. Los datos sinteticos se generaron con Gemma 4 12B y Qwen3.5-9B; el brazo D incorpora frases derivadas de MASSIVE (CC BY 4.0). Los pesos del primer entrenamiento de este brazo no se conservaron y el modelo publicado es un retreno con los mismos datos y configuracion. No se documenta el uso de RLHF o DPO; el objetivo `rlcd` es el unico detalle del procedimiento de optimizacion.

## Capacidades

- Clasificacion de intenciones en portugues de Brasil mediante eleccion multiple entre opciones definidas por el usuario.
- Formulacion de la tarea como pregunta estructurada con instrucciones y criterios, a traves de la API de Laya.
- Seleccion de una opcion entre un conjunto de candidatas, con soporte de barajado de opciones durante el entrenamiento.
- Evaluacion en escenarios vistos y no vistos del dataset de validacion `Synth-NLP/massive-pt-br-avaliacao`.
- Capacidad multilingue limitada al checkpoint base; el ajuste fino y la evaluacion se restringen a portugues.
- No se documentan capacidades de generacion libre, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificacion de intenciones en asistentes de voz o chat en portugues: el modelo recibe la frase del usuario y un conjunto de intenciones candidatas, y devuelve la etiqueta seleccionada, integrable en un enrutador de dialogos.
- Enrutamiento de peticiones en un bot de atencion al cliente: dado un mensaje como "vai chover amanha?", el modelo lo asigna a la intencion `consultar clima` para derivarlo al servicio correspondiente.
- Investigacion sobre datos sinteticos: sirve como brazo experimental para comparar la precision de un clasificador entrenado con datos sinteticos frente al modelo entrenado con datos reales (`Synth-NLP/laya-multilingual-massive-real`).
- Validacion de pipelines de generacion de datos: al medir la precision en escenarios `nao_vistas`, permite evaluar si la pipeline agentica cubre la variabilidad real de las intenciones.
- Prototipado rapido de clasificadores de dominio cerrado: con 322 millones de parametros y un repositorio de 0,7 GB, se puede desplegar en entornos con recursos limitados para pruebas de concepto.
- Clasificacion de comandos de hogar digital: las intenciones de ejemplo (`ligar luz`, `consultar agenda`) permiten integrar el modelo en un asistente domestico de dominio restringido.
- Evaluacion comparativa de estrategias de ajuste fino: la configuracion documentada (4 epocas, lote 64, objetivo rlcd) permite reproducir el experimento y comparar variantes.

## Benchmarks y rendimiento

Resultados en el conjunto de validacion `Synth-NLP/massive-pt-br-avaliacao`, con 20 opciones sorteadas entre las intenciones del conjunto (azar = 0,050) y media de las semillas 0, 1 y 2:

| Conjunto | Acurácia | Macro-F1 | Acurácia en el entrenamiento original |
|---|---:|---:|---:|
| `vistas` | 0,816 | 0,783 | 0,816 |
| `nao_vistas` | 0,727 | 0,676 | 0,727 |

Referencia del modelo entrenado con datos reales: 0,889 en `vistas` y 0,728 en `nao_vistas`. El modelo sintetico queda 7,3 puntos por debajo en escenarios vistos y practicamente iguala al modelo real en escenarios no vistos (0,727 frente a 0,728). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un modelo de 322 millones de parametros en precision de 16 bits ocupa aproximadamente 0,65 GB de pesos, por lo que cabe holgadamente en GPUs de consumo, aunque esta estimacion no procede de datos publicados por el autor.
- GPU recomendadas: no disponibles; por el tamano del modelo, cualquier GPU consumer con al menos 4 GB de VRAM deberia ser suficiente, pero no se confirma en la documentacion.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio (0,7 GB), aunque no se documenta oficialmente.
- Opciones de despliegue: la model card solo documenta la libreria `laya` (`laya.load` y `agente.predict`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acurácia `vistas` | Acurácia `nao_vistas` | Licencia |
|---|---|---:|---:|---:|---|
| laya-multilingual-massive-sint-v2-E | 321.908.998 | No disponible | 0,816 | 0,727 | Apache 2.0 |
| Synth-NLP/laya-multilingual-massive-real | No disponible | No disponible | 0,889 | 0,728 | No disponible en la informacion |
| convaiinnovations/laya (base) | No disponible | No disponible | No evaluado en esta tarea | No evaluado en esta tarea | No disponible en la informacion |

La comparativa se limita a los brazos del mismo experimento; no se dispone de datos de otros clasificadores de intenciones comparables (por ejemplo, variantes de BERT o XLM-R ajustadas a MASSIVE) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion en estado "resultado en curso"; el autor lo marca como privado y no esta pensado para produccion.
- El primer entrenamiento de este brazo no conservo sus pesos; el modelo publicado es un retreno, por lo que la reproducibilidad exacta respecto al resultado original no esta garantizada.
- Rendimiento inferior al modelo entrenado con datos reales en escenarios vistos (0,816 frente a 0,889), lo que sugiere que los datos sinteticos no cubren por completo la distribucion real.
- Ambito linguistico restringido al portugues de Brasil; no se evalua su comportamiento en otros idiomas.
- La tarea es de clasificacion cerrada: solo puede elegir entre las opciones proporcionadas, sin generacion libre ni razonamiento abierto.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de asignacion erronea de intenciones fuera del conjunto de opciones.
- No se documentan sesgos conocidos, limitaciones de contexto ni restricciones adicionales de licencia; la licencia Apache 2.0 permite uso comercial, pero los datos derivados de MASSIVE requieren atribucion a Amazon.com, Inc. o afiliadas (CC BY 4.0).
- El modelo base es de Convai Innovations; los pesos derivados deben mantener la atribucion correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synth-NLP/laya-multilingual-massive-sint-v2-E
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Grupo de comparacion real: https://huggingface.co/Synth-NLP/laya-multilingual-massive-real
- Dataset de entrenamiento: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-sintetico-v2-familias-E
- Dataset de evaluacion: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-avaliacao
- Paper de MASSIVE: https://arxiv.org/abs/2204.08582
