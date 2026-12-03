# Satya842/whisper-small-hindi-disfluency

## Resumen

whisper-small-hindi-disfluency es un ajuste fino (fine-tuning) del modelo openai/whisper-small, desarrollado por el usuario Satya842, orientado al reconocimiento automatico del habla (ASR) en hindi con transcripcion literal o verbatim. A diferencia de los ajustes convencionales que eliminan las muletillas del habla espontanea, este modelo conserva las disfluencias (interjecciones como हम्म, उम्म, अह) en la salida, lo que lo hace util para tareas de analisis linguistico, investigacion de habla espontanea y construccion de corpus que requieran fidelidad absoluta al audio original.

El modelo parte de la arquitectura transformer encoder-decoder de Whisper en su variante small, con 241.734.912 parametros totales, y se distribuye en formato safetensors con un repositorio de 1,9 GB. Esta especializado unicamente en hindi (codigo de idioma `hi`) y se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en un nicho poco cubierto: la mayoria de los sistemas ASR estan optimizados para producir transcripciones limpias y legibles, lo que destruye informacion prosodica y de vacilacion valiosa para estudios de linguistica de corpus, evaluacion de fluidez o entrenamiento de sistemas de deteccion de disfluencias. El autor incluye ademas un fichero `postproc.json` con la lista de muletillas, el vocabulario de entrenamiento y los ajustes de postprocesado para copiar dichas muletillas a una transcripcion limpia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (Whisper small opera sobre ventanas de 30 segundos de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-small: un transformer encoder-decoder con atencion estandar, disenado originalmente para tareas de reconocimiento y traduccion de voz. El ajuste fino se realizo sobre audio en hindi con transcripciones literales que conservan las muletillas del hablante, segun indica el autor. No se especifican en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (en ASR no son habituales).

La innovacion principal no es arquitectonica sino de datos y postprocesado: el modelo aprende a emitir las disfluencias como tokens reales en la salida, y el fichero `postproc.json` documenta la lista de muletillas, el vocabulario de entrenamiento y los ajustes para trasladar esas muletillas a una transcripcion limpia. La decodificacion recomendada por el autor es `model.generate(input_features, language='hi', task='transcribe', num_beams=4, max_new_tokens=300)`.

## Capacidades

- Reconocimiento automatico del habla en hindi con salida literal (verbatim).
- Preservacion de muletillas y disfluencias (हम्म, उम्म, अह, entre otras) en la transcripcion.
- Postprocesado configurable para convertir la salida verbatim en una transcripcion limpia mediante `postproc.json`.
- Decodificacion con busqueda por haces (num_beams=4) para mejorar la calidad de la transcripcion.
- Capacidad de transcripcion de audio de hasta 30 segundos por ventana, propia de la arquitectura Whisper small.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio mas alla del propio ASR.

## Casos de uso

- Investigacion linguistica de habla espontanea: el modelo permite obtener transcripciones que conservan vacilaciones y muletillas, imprescindibles para estudiar patrones de fluidez, pausas y estrategias de reformulacion en hindi.
- Construccion de corpus anotados con disfluencias: util para entrenar y evaluar sistemas de deteccion o eliminacion de disfluencias, ya que proporciona la referencia verbatim necesaria.
- Evaluacion de fluidez en aprendices de hindi: al conservar las muletillas, permite medir la naturalidad y el grado de vacilacion de hablantes no nativos en pruebas orales.
- Analisis de calidad en centros de llamadas: transcripcion fiel de conversaciones telefonicas en hindi para auditar guiones, detectar nerviosismo o medir claridad del agente.
- Generacion de subtitulos con dos variantes: a partir de la salida verbatim se puede derivar, mediante el postprocesado documentado, una version limpia para subtitulado y conservar la literal para archivo.
- Investigacion en psicologia y ciencias del comportamiento: estudio de pausas llenas y reformulaciones como marcadores cognitivos o emocionales en entrevistas en hindi.
- Prototipado de ASR especializado: base para desarrolladores que necesiten un modelo de referencia en hindi con comportamiento verbatim antes de entrenar variantes mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision fp32: aproximadamente 1 GB para los pesos (241,7 M de parametros), mas memoria para activaciones y ventanas de audio.
- En fp16 la huella de pesos se reduce a unos 0,5 GB, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia comoda; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validas. Tambien puede ejecutarse en CPU con latencia mayor.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de NVIDIA, AMD o Apple Silicon.
- Opciones de despliegue: transformers (con `WhisperForConditionalGeneration`), vLLM no aplica de forma nativa a Whisper, llama.cpp no soporta Whisper, alternativas como faster-whisper o whisper.cpp requieren conversion de pesos no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Satya842/whisper-small-hindi-disfluency | 241,7 M | ventanas de 30 s | hindi | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 M | ventanas de 30 s | multilingue (99 idiomas) | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74 M | ventanas de 30 s | multilingue | Apache 2.0 | Hugging Face |
| Modelos ASR hindi de terceros | no disponible | no disponible | hindi | variable | no disponible |

La comparativa se limita al modelo base y a la variante base de Whisper por ser los referentes directos. Frente a openai/whisper-small, este ajuste sacrifica cobertura multilingue a cambio de especializacion en hindi y preservacion de disfluencias. No se dispone de datos de rendimiento comparativo (WER) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta hindi; su uso con otros idiomas producira resultados degradados o incorrectos.
- No se han publicado metricas de error (WER/CER) ni evaluaciones independientes, por lo que se desconoce su calidad real frente al modelo base.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto no presente en el audio, especialmente en segmentos con ruido o silencio.
- El comportamiento verbatim puede no ser deseable en aplicaciones que esperan transcripciones limpias; requiere aplicar el postprocesado documentado en `postproc.json`.
- La ventana de audio de 30 segundos implica que audios largos deben segmentarse, con posible perdida de contexto entre segmentos.
- El repositorio tiene un numero muy bajo de descargas (50) y cero likes, lo que sugiere poca validacion por parte de la comunidad.
- No se documentan sesgos especificos, pero al entrenarse sobre un dataset no descrito, puede heredar sesgos de acento, genero o registro del corpus utilizado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No se especifican los datos de entrenamiento, lo que dificulta auditar su procedencia y posibles restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Satya842/whisper-small-hindi-disfluency
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper en GitHub: https://github.com/openai/whisper
