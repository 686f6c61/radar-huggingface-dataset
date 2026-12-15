# saswattulo/whisper-small-ami

## Resumen

`whisper-small-ami` es un ajuste fino de `openai/whisper-small`, el modelo de reconocimiento automatico del habla (ASR) de OpenAI, publicado por el usuario `saswattulo` en Hugging Face. El modelo resuelve la tarea de transcripcion de audio a texto en ingles y ha sido entrenado durante 1600 pasos con un regimen de aprendizaje supervisado estandar (AdamW fused, learning rate 1e-05, precision mixta nativa), lo que sugiere un fine-tuning sobre un corpus especifico no documentado en la model card.

Con 241,7 millones de parametros, hereda la arquitectura encoder-decoder transformer de Whisper y el tokenizador multilingue del modelo base, aunque la model card declara unicamente ingles como idioma soportado. Su relevancia es limitada: se trata de un experimento de ajuste con 0 descargas y 0 likes en el momento de la consulta, sin documentacion sobre el dataset de entrenamiento ni sobre el caso de uso previsto, y con un WER de evaluacion de 12,71 que no viene acompanado de la referencia del conjunto de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion a 8 y 4 bits via herramientas externas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder disenado para ASR que procesa espectrogramas log-Mel de 80 canales en ventanas de 30 segundos y genera tokens de texto mediante decodificacion autorregresiva. El ajuste fino se realizo con `Trainer` de Transformers 5.20.2 sobre PyTorch 2.11.0+cu130, con `train_batch_size` de 16, `eval_batch_size` de 16, semilla 42, planificador lineal con 150 pasos de calentamiento y 1600 pasos totales (aproximadamente 2 epocas segun la columna `Epoch` de la tabla de entrenamiento). La perdida de entrenamiento descendio de 0,2387 en el paso 400 a 0,0749 en el paso 1600, mientras la perdida de validacion se mantuvo practicamente plana entre 0,2522 y 0,2455, lo que indica un ajuste rapido a un conjunto de datos pequeno o poco diverso.

No se documenta el dataset de entrenamiento (la model card lo describe como "unknown dataset"), ni la composicion del mismo, ni si hubo etapas de RLHF o DPO. Tampoco se declaran innovaciones tecnicas adicionales sobre el modelo base: no hay decodificacion especulativa, atencion lineal ni modificaciones arquitectonicas. El nombre del repositorio sugiere un ajuste sobre el corpus AMI (reuniones multiparte en ingles), pero esta circunstancia no esta confirmada en la informacion disponible.

## Capacidades

- Transcripcion de audio a texto en ingles, con marcas de tiempo a nivel de segmento propias de la familia Whisper.
- Reconocimiento de habla en ventanas de hasta 30 segundos por pasada, con encadenamiento de ventanas para audios mas largos.
- Deteccion de idioma y traduccion hacia ingles heredadas del modelo base, aunque no estan garantizadas tras el ajuste fino y la model card solo declara ingles.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking mode), vision, audio generativo ni capacidades multimodales mas alla de la entrada de audio.
- Compatible con el pipeline `automatic-speech-recognition` de Transformers y con endpoints compatibles segun las etiquetas del Hub.

## Casos de uso

- Transcripcion de reuniones en ingles: el modelo puede procesar grabaciones de reuniones y generar transcripciones con marcas de tiempo, aprovechando la ventana de 30 segundos de Whisper y el ajuste sobre un corpus que, por el nombre del repositorio, podria estar relacionado con el corpus AMI de reuniones multiparte.
- Generacion de subtitulos para contenido en ingles: la salida con marcas de tiempo permite alinear subtitulos en videos cortos o medios, con un WER de evaluacion de 12,71 que debe validarse en el dominio concreto antes de produccion.
- Prototipado de asistentes de voz: integracion en pipelines de `automatic-speech-recognition` para experimentar con dictado o comandos de voz en ingles en entornos de desarrollo.
- Investigacion academica sobre ASR: punto de partida para comparar estrategias de fine-tuning de Whisper small sobre corpus especificos, dado que la model card incluye la curva completa de entrenamiento y evaluacion.
- Analisis de llamadas o entrevistas: transcripcion por lotes de audio en ingles para extraer texto indexable y alimentar busquedas o resumenes posteriores con un LLM.
- Evaluacion comparativa de modelos ASR: uso como referencia en benchmarks internos frente a `openai/whisper-small` sin ajustar y frente a otros fine-tunes de la misma familia.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card son los siguientes. No se especifica el conjunto de evaluacion ni la metrica de comparacion con el modelo base.

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,2455 |
| WER | 12,7088 |
| WER normalizado | 12,7980 |
| Model Preparation Time | 0,0064 |

Evolucion durante el entrenamiento:

| Paso | Epoca | Loss de entrenamiento | Loss de validacion | WER | WER normalizado |
|---|---|---|---|---|---|
| 400 | 0,4950 | 0,2387 | 0,2522 | 13,2458 | 13,4506 |
| 800 | 0,9901 | 0,1926 | 0,2472 | 13,4845 | 13,5074 |
| 1200 | 1,4851 | 0,0921 | 0,2522 | 13,0072 | 12,9966 |
| 1600 | 1,9802 | 0,0749 | 0,2455 | 12,7088 | 12,7980 |

El `model-index` de la model card declara el nombre "whisper-small fine-tuned (english)" con una lista de resultados vacia, por lo que no hay entradas estructuradas de benchmark adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,5 GB para los pesos (241,7 M de parametros) mas el overhead de activaciones y buffers de audio, en torno a 1-2 GB en total.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,25-0,5 GB de pesos; en 4 bits, por debajo de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU para audios cortos.
- Cabe holgadamente en GPU consumer de gama baja e incluso en equipos sin GPU dedicada mediante cuantizacion.
- Opciones de despliegue: `transformers` con el pipeline `automatic-speech-recognition`, `faster-whisper` (si se convierte a su formato CTranslate2), `whisper.cpp` (requiere conversion a GGML) y servidores compatibles con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `saswattulo/whisper-small-ami` | 241,7 M | 30 s por ventana | ingles | Apache 2.0 | Hugging Face, 0 descargas |
| `openai/whisper-small` | 241,7 M | 30 s por ventana | multilingue | Apache 2.0 | Hugging Face, ampliamente usado |
| `openai/whisper-base` | 74 M | 30 s por ventana | multilingue | Apache 2.0 | Hugging Face |
| `openai/whisper-medium` | 769 M | 30 s por ventana | multilingue | Apache 2.0 | Hugging Face |

El ajuste no modifica el tamano ni la arquitectura respecto a `openai/whisper-small`; la diferencia se limita al dominio de entrenamiento y al rendimiento en el conjunto de evaluacion no documentado. Frente a `whisper-base` ofrece mayor capacidad a costa de mas computo, y frente a `whisper-medium` es mas ligero pero con menor precision esperada en dominios dificiles. No hay datos publicados que permitan afirmar que este fine-tune supere al modelo base en un conjunto de evaluacion comun.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado ("unknown dataset"), lo que impide conocer la distribucion de dominios, acentos y condiciones acusticas cubiertas.
- El WER de 12,71 se declara sin especificar el conjunto de evaluacion, por lo que no es comparable con cifras publicadas de otros modelos.
- La perdida de validacion apenas mejora entre los pasos 400 y 1600, lo que sugiere sobreajuste o un conjunto de validacion poco representativo; conviene validar en datos propios antes de usar en produccion.
- Solo se declara soporte de ingles; el comportamiento en otros idiomas del modelo base no esta garantizado tras el ajuste.
- Riesgo de alucinacion y de transcripciones repetitivas propio de la familia Whisper en audios con ruido, silencios largos o habla solapada.
- Sesgos heredados del corpus de entrenamiento de Whisper y del corpus de ajuste no documentado (posibles sesgos de acento, genero y dominio).
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo sin uso demostrado ni mantenimiento documentado (0 descargas, 0 likes, creado y actualizado el mismo dia) no se recomienda como dependencia en produccion sin evaluacion propia.
- El repositorio ocupa 11,6 GB, muy por encima de lo esperable para 241,7 M de parametros, lo que sugiere la presencia de checkpoints intermedios u otros artefactos; conviene revisar el contenido antes de descargarlo completo.

## Enlaces

- Hugging Face: https://huggingface.co/saswattulo/whisper-small-ami
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio de Whisper en OpenAI: https://github.com/openai/whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Corpus AMI (posible origen del ajuste, no confirmado): https://groups.inf.ed.ac.uk/ami/corpus/
