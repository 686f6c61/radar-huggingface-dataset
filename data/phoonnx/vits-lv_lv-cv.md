# Phoonnx/vits-lv_lv-cv

## Resumen

vits-lv_lv-cv es un modelo de sintesis de voz (text-to-speech) de la familia VITS, desarrollado originalmente por Coqui a partir de su toolkit TTS (version 0.8.0) y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo convierte texto en letón (lv-LV) en audio inteligible y esta entrenado sobre el corpus Common Voice, segun se desprende de la nomenclatura del checkpoint upstream (tts_models--lv--cv--vits).

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje generativo ni de un LLM, sino de un sintetizador neuronal de voz de un solo idioma, orientado a integrarse en asistentes de voz y sistemas de lectura en entornos open source. Su interes practico radica en que es una distribucion ONNX lista para produccion, integrable en el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx, con licencia BSD-3-Clause que permite uso comercial.

El modelo es de tamano reducido (el repositorio ocupa aproximadamente 0,1 GB) y no dispone de parametros de contexto ni de ventana de tokens en el sentido de los LLM: su entrada es texto a nivel de caracteres y su salida es una forma de onda de audio. Las cifras de parametros totales y activos no estan publicadas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada de texto por caracteres) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | leton (lv-LV) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (repo de 0,1 GB) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de dominio temporal y espectral. La inferencia produce directamente la forma de onda, sin necesidad de un vocoder externo separado. El modelo original fue entrenado por Coqui y publicado en su release v0.8.0 de TTS; el checkpoint aqui distribuido es la conversion a ONNX realizada por Phoonnx.

El corpus de entrenamiento es Common Voice en leton, segun la propia model card y la tabla de licencias de Coqui. No se especifican en la informacion disponible el numero de horas de audio, el numero de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO (no aplicables en un modelo TTS). El front-end de texto no usa fonemas: la model card indica que la entrada son caracteres del texto, procesados mediante el `GraphemePhonemizer` de la libreria scriptconv, que normaliza y convierte el texto antes de pasarlo al modelo.

## Capacidades

- Sintesis de voz a partir de texto en leton (lv-LV), con salida en formato WAV.
- Entrada a nivel de caracteres (graphemes), sin necesidad de un lexico fonetico externo.
- Integracion con la libreria phoonnx en Python mediante `TTSModelManager` y `voice.synthesize_wav`.
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Voz unica: la model card solo declara la voz `coqui/lv-cv-vits`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo de razonamiento: es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de contenido en leton para aplicaciones de accesibilidad: el modelo convierte articulos o notificaciones en audio WAV que puede reproducirse en lectores de pantalla o apps de asistencia.
- Asistente de voz local en OVOS: al instalarse como plugin de TTS, permite dotar a un asistente domestico open source de voz en leton sin depender de servicios en la nube.
- Generacion de audiolibros o podcasts automatizados en leton: el modelo sintetiza fragmentos de texto por lotes y produce ficheros WAV que se pueden concatenar y posprocesar.
- Prototipado de interfaces conversacionales en leton: equipos que desarrollan IVR o chatbots de voz pueden generar respuestas de audio rapidamente sin contratar un servicio TTS comercial.
- Sistemas de anuncios publicos o senalizacion dinamica: sintesis en tiempo de ejecucion de mensajes en leton para paneles o altavoces conectados.
- Investigacion en TTS de bajo resource: al ser un modelo VITS ONNX de 0,1 GB con licencia permisiva, sirve como linea base reproducible para comparar tecnicas de sintesis en lenguas minoritarias.
- Integracion en pipelines de CI para pruebas de regresion de audio: el modelo permite generar muestras de referencia estables y verificar que los cambios en el front-end no degradan la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del repo (0,1 GB) cabe previsiblemente en GPUs de gama baja, pero no se confirma.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX permite ejecucion en CPU y en GPU mediante ONNX Runtime, pero no se detallan requisitos.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS y, por el formato ONNX, cualquier runtime compatible con ONNX (por ejemplo, ONNX Runtime). No se mencionan vLLM, llama.cpp ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|---|
| vits-lv_lv-cv (este) | VITS | leton (lv-LV) | no disponible | no aplica | BSD-3-Clause | ONNX |
| Otros modelos VITS de la coleccion Phoonnx | VITS | multiples | no disponible | no aplica | segun modelo | ONNX |
| Modelos TTS de Coqui (upstream) | VITS / otros | varios | no disponible | no aplica | segun modelo | PyTorch / varios |

No se dispone en la informacion proporcionada de datos de rendimiento (MOS, WER, latencia) que permitan una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo mono-idioma: solo soporta leton (lv-LV); el texto en otros idiomas producira una salida incorrecta o ininteligible.
- Calidad limitada por el corpus: al estar entrenado sobre Common Voice, la naturalidad y prosodia pueden ser inferiores a las de sistemas comerciales; no se aportan metricas MOS que lo cuantifiquen.
- Voz unica: no hay variantes de hablante ni control de estilo, emocion o velocidad documentados.
- Riesgo de alucinacion acustica: como todo TTS, puede generar artefactos, ruido o pronunciaciones erroneas en palabras fuera del vocabulario o en siglas.
- Dependencia del front-end: la calidad depende del `GraphemePhonemizer` de scriptconv; cambios en la normalizacion pueden alterar la salida.
- Licencia BSD-3-Clause: permite uso comercial y modificacion, pero exige conservar el aviso de copyright y la clausula de no endorsement; conviene revisar los terminos del corpus Common Voice subyacente.
- Sin garantias de soporte: el autor del empaquetado no publica benchmarks ni SLA; el modelo se distribuye tal cual.
- No apto para tareas de NLP: no genera texto, no razona y no soporta tool calling; usarlo fuera de sintesis de voz no tiene sentido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-lv_lv-cv
- Repositorio upstream de Coqui TTS (release v0.8.0): https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--lv--cv--vits.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Proyecto OVOS (Open Voice OS): no disponible en la informacion proporcionada.
