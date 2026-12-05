# Synth-NLP/laya-multilingual-massive-sint-v3-D2

## Resumen

Laya multilingual massive sint v3 D2 es un ajuste fino del checkpoint multilingual de Laya, un modelo base desarrollado por Convai Innovations orientado a la interaccion conversacional y a la clasificacion de intenciones mediante un paradigma de preguntas con opciones. Este checkpoint concreto, publicado por Synth-NLP, especializa el modelo base en la tarea de clasificacion de intenciones en portugues de Brasil, dentro de un experimento de investigacion que compara el rendimiento de datos sinteticos generados por una pipeline agentica frente a datos reales.

El modelo forma parte de la pipeline sintetica v3 del autor y se entrena con una combinacion de datos reales y datos sinteticos correspondientes a 30 intenciones nuevas. Su grupo de control es el checkpoint entrenado solo con datos reales, lo que permite aislar el efecto del aumento de datos sinteticos. El estado declarado por el autor es de modelo de investigacion con resultados en curso.

Con 321.908.998 parametros y un repositorio de 0,7 GB en formato safetensors, es un modelo de tamano medio que se puede ejecutar en hardware de consumo. Su relevancia actual reside en que documenta de forma reproducible una comparacion entre datos sinteticos y reales para una tarea concreta de comprension del lenguaje, con metricas desglosadas entre escenarios vistos y no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Laya; no se detalla en la informacion proporcionada) |
| Parametros totales | 321.908.998 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt, pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification (intent-classification) |
| Libreria | laya |
| Tamano del repositorio | 0,7 GB |
| Modelo base | convaiinnovations/laya |

## Arquitectura y entrenamiento

No se detalla en la informacion proporcionada la arquitectura interna del modelo base Laya (tipo de transformer, mecanismo de atencion, numero de capas o dimension del modelo). Lo que si se describe es el paradigma de uso: el modelo no genera texto libre, sino que responde a una pregunta estructurada con un conjunto de opciones candidatas, devolviendo la opcion elegida. En el ejemplo de la model card, se le pasa un diccionario con el tipo de pregunta (`choice`), las instrucciones y los criterios, y el modelo devuelve la intencion seleccionada.

El entrenamiento se realizo con el fichero `train_laya_D2_v3.jsonl` del dataset Synth-NLP/massive-pt-br-sintetico-v3, que combina datos reales con datos sinteticos de 30 intenciones nuevas. La configuracion corresponde a los valores por defecto de `laya.train.finetune` version 0.4.14: 4 epocas, lote efectivo de 64, objetivo `rlcd` y semilla 0, anadiendo `shuffle_options=("choice",)` para barajar las opciones candidatas. Los datos sinteticos fueron generados con Gemma 4 12B y Qwen3.5-9B, y parte de las frases derivan del corpus MASSIVE (CC BY 4.0). No se especifica el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Clasificacion de intenciones en portugues de Brasil mediante seleccion entre opciones candidatas.
- Respuesta a preguntas estructuradas de tipo `choice` con criterios definidos en tiempo de inferencia.
- Manejo de opciones barajadas durante el entrenamiento (`shuffle_options`), lo que reduce el sesgo posicional hacia una opcion concreta.
- Generalizacion a intenciones no vistas durante el entrenamiento, con una precision medida de 0,723 en el conjunto `nao_vistas`.
- Integracion con la libreria `laya` mediante `laya.load` y el metodo `predict`.
- No se documentan capacidades de generacion libre, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutado de intenciones en asistentes conversacionales en portugues: el modelo recibe la frase del usuario y una lista de intenciones candidatas, y devuelve la mas probable, lo que permite dirigir la peticion al modulo adecuado (clima, agenda, domotica) sin necesidad de un clasificador entrenado desde cero.
- Prototipado rapido de clasificadores de intenciones con pocas etiquetas: al formular la tarea como una pregunta con opciones, se pueden anadir o retirar intenciones en tiempo de inferencia sin reentrenar, lo que acelera la experimentacion.
- Evaluacion de pipelines de datos sinteticos: el checkpoint sirve como brazo experimental para medir si el aumento con datos sinteticos mejora o degrada la precision frente al entrenamiento solo con datos reales, con metricas separadas para escenarios vistos y no vistos.
- Investigacion sobre robustez a opciones no vistas: al haberse entrenado con opciones barajadas y evaluado en intenciones reservadas, es util para estudiar la generalizacion fuera de la distribucion de entrenamiento en tareas de seleccion.
- Clasificacion de bajo coste en produccion: con 322 millones de parametros y pesos en safetensors de 0,7 GB, se puede desplegar en una unica GPU de consumo o incluso en CPU para volumenes moderados de peticiones.
- Benchmark interno de modelos base conversacionales: permite comparar el checkpoint multilingual de Laya frente a alternativas en una tarea controlada en portugues, con un protocolo de evaluacion reproducible (20 opciones sorteadas, media de tres semillas).

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion Synth-NLP/massive-pt-br-avaliacao, con 20 opciones sorteadas entre las intenciones del conjunto y media de las semillas 0, 1 y 2. El valor de azar es 0,050. La referencia del modelo entrenado solo con datos reales es 0,889 en `vistas` y 0,728 en `nao_vistas`.

| Conjunto | Acurácia | Macro-F1 |
|---|---:|---:|
| `vistas` | 0,893 | 0,856 |
| `nao_vistas` | 0,723 | 0,681 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,3 GB solo para pesos, mas activaciones y overhead del runtime.
- VRAM estimada en fp16/bf16: aproximadamente 0,65 GB para pesos, mas overhead; en la practica, entre 1,5 y 3 GB segun el framework y el tamano de lote.
- Cabe holgadamente en cualquier GPU de consumo con 4 GB o mas, como RTX 3050, RTX 4060, RTX 3060 o superiores; tambien es viable en CPU para cargas moderadas.
- GPU recomendadas para produccion con mayor throughput: A100, H100 o L40S, aunque el modelo es lo bastante pequeno como para que una RTX 4090 resulte sobredimensionada.
- Opciones de despliegue: la libreria `laya` es la via documentada por el autor; no se especifica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la informacion proporcionada. La unica referencia directa es el checkpoint del mismo autor entrenado solo con datos reales, Synth-NLP/laya-multilingual-massive-real, que sirve como grupo de control del experimento.

| Modelo | Parametros | Contexto | Acurácia `vistas` | Acurácia `nao_vistas` | Licencia |
|---|---|---|---|---|---|
| laya-multilingual-massive-sint-v3-D2 | 321.908.998 | no disponible | 0,893 | 0,723 | Apache 2.0 |
| laya-multilingual-massive-real | no disponible | no disponible | 0,889 | 0,728 | Apache 2.0 (presumible, no confirmado) |

## Limitaciones y advertencias

- Modelo de investigacion con resultado en curso y repositorio privado en el momento de la publicacion; no esta pensado como componente de produccion estable.
- Entrenado exclusivamente para portugues de Brasil y para la tarea de seleccion de intenciones entre opciones; no se debe esperar un comportamiento correcto en otros idiomas ni en generacion libre.
- La caida de rendimiento entre escenarios vistos (0,893) y no vistos (0,723) indica una generalizacion limitada a intenciones fuera de la distribucion de entrenamiento.
- El numero de descargas (1) y de likes (0) sugiere una validacion externa practicamente nula.
- Riesgo de alucinacion no aplicable en el sentido clasico, pero si de seleccion erronea cuando la intencion real no figura entre las opciones candidatas.
- La licencia Apache 2.0 permite uso comercial, pero los datos derivados de MASSIVE estan sujetos a CC BY 4.0 y requieren atribucion a Amazon.com, Inc. o afiliadas.
- No se documentan sesgos especificos, pero al entrenarse con datos sinteticos generados por Gemma 4 12B y Qwen3.5-9B puede heredar sesgos de esos generadores.
- No se especifica la longitud de contexto soportada, lo que impide garantizar el comportamiento con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synth-NLP/laya-multilingual-massive-sint-v3-D2
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Grupo de comparacion real: https://huggingface.co/Synth-NLP/laya-multilingual-massive-real
- Dataset de entrenamiento: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-sintetico-v3
- Dataset de evaluacion: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-avaliacao
- Paper de MASSIVE: https://arxiv.org/abs/2204.08582
