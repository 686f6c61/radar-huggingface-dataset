# Saystroke/granite-speech-4.1-2b-plus-gguf

## Resumen

Granite Speech 4.1 2B Plus es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por IBM y redistribuido en formato GGUF por Saystroke para su uso en la aplicacion transcribe.cpp. El modelo resuelve el problema de transcripcion de audio a texto en local, con soporte para cinco idiomas (ingles, frances, aleman, espanol y portugues) y funcionalidades de marcas de tiempo y diarizacion de hablantes. Cuenta con 2.111.899.452 parametros en total (aproximadamente 2,1 miles de millones), lo que lo situa en la categoria de modelos ligeros capaces de ejecutarse en hardware de consumo.

Esta publicacion concreta es una cuantizacion Q8_0 del modelo base ibm-granite/granite-speech-4.1-2b-plus, con un tamano en disco de 2,35 GB dentro de un repositorio de 2,3 GB. Su relevancia actual radica en que permite ejecutar inferencia ASR completamente en local sin depender de servicios en la nube, manteniendo una calidad reportada de 1,5% de tasa de error de palabras (WER) en LibriSpeech test-clean. La licencia Apache 2.0 facilita su integracion en productos comerciales, aunque el modelo tiene su propia licencia separada de la aplicacion Saystroke (MIT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo speech-to-text de IBM; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 2.111.899.452 (~2,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (formato GGUF) |
| Idiomas soportados | en, fr, de, es, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `granite-speech-4.1-2b-plus-Q8_0.gguf`) |

## Arquitectura y entrenamiento

No se ha proporcionado informacion detallada sobre la arquitectura interna del modelo base ibm-granite/granite-speech-4.1-2b-plus en la informacion disponible. Se trata de un modelo de reconocimiento automatico del habla con 2,1B de parametros, orientado a transcripcion de audio con soporte de marcas de tiempo y diarizacion de hablantes. El modelo redistribuido por Saystroke es una conversion GGUF Q8_0 realizada por handy-computer, redistribuida sin cambios.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La unica referencia de evaluacion disponible es un WER del 1,5% en LibriSpeech test-clean, atribuido a mediciones upstream del repositorio handy-computer y no reproducidas independientemente por Saystroke.

## Capacidades

- Transcripcion de audio a texto (automatic speech recognition) en cinco idiomas: ingles, frances, aleman, espanol y portugues.
- Generacion de marcas de tiempo (timestamps) sobre la transcripcion.
- Diarizacion de hablantes (identificacion de quien habla en cada segmento).
- Ejecucion local mediante el runtime transcribe.cpp, sin necesidad de conexion a servicios externos.
- Flujo de uso orientado a "transcripcion despues de grabar": el usuario graba audio y al detener la grabacion obtiene la transcripcion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio generativo.

## Casos de uso

- Transcripcion local de reuniones: el modelo procesa grabaciones con marcas de tiempo y diarizacion, permitiendo identificar intervenciones de cada participante sin enviar audio a la nube, gracias al runtime transcribe.cpp y a un tamano de 2,35 GB en disco.
- Subtitulado de contenido audiovisual: las marcas de tiempo permiten alinear la transcripcion con el video para generar subtitulos en ingles, frances, aleman, espanol o portugues.
- Notas de voz en aplicaciones de productividad: integracion en apps de escritorio que convierten dictados o notas de voz en texto editable de forma local.
- Accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en tiempo diferido de conversaciones grabadas, con identificacion de hablantes.
- Analisis de llamadas o entrevistas: diarizacion y transcripcion para extraer texto estructurado por hablante en investigacion cualitativa o atencion al cliente.
- Pipelines de documentacion clinica o legal: transcripcion de grabaciones en espanol, frances, aleman o portugues ejecutada on-premise para cumplir requisitos de privacidad de datos.
- Prototipado de sistemas ASR en entornos sin GPU dedicada: el formato GGUF Q8_0 y el runtime transcribe.cpp permiten desplegar en equipos de consumo.

## Benchmarks y rendimiento

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 1,5% |

Los resultados proceden de mediciones upstream del repositorio handy-computer para esta cuantizacion; Saystroke no ha reproducido independientemente estas puntuaciones. No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que se trata de un modelo ASR y no de un modelo de lenguaje general.

## Requisitos de hardware

- El archivo GGUF Q8_0 ocupa 2,35 GB en disco; el modelo completo tiene 2,3 GB de repositorio. Se debe reservar memoria adicional para el motor transcribe.cpp y los buffers de audio.
- VRAM estimada para inferencia: no disponible de forma explicita, pero por el tamano del archivo (2,35 GB) y el numero de parametros (~2,1B) es razonable esperar que quepa en GPUs de consumo con 4 GB o mas de VRAM; el dato no esta confirmado en la informacion suministrada.
- GPU recomendadas: no disponible. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada explicitamente; el runtime transcribe.cpp sugiere ejecucion local en equipos de usuario, pero no se detallan requisitos minimos.
- Opciones de despliegue: transcribe.cpp como runtime principal y la aplicacion Saystroke como interfaz de usuario. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. No obstante, se puede senalar que el modelo base ibm-granite/granite-speech-4.1-2b-plus es la referencia directa de esta cuantizacion, y que la version de handy-computer (handy-computer/granite-speech-4.1-2b-plus-gguf) es la fuente original de la conversion GGUF redistribuida por Saystroke. No se dispone de comparativas con otras alternativas ASR como Whisper u otros modelos de la misma categoria.

## Limitaciones y advertencias

- Los sesgos conocidos del modelo no se documentan en la informacion proporcionada.
- Riesgo de alucinacion en transcripciones: inherente a los modelos ASR, no cuantificado en la ficha; especialmente relevante en audio con ruido o acentos no representados.
- Limitaciones de contexto: la longitud de contexto no esta disponible, lo que impide evaluar el limite de duracion de audio procesable por segmento.
- Cobertura idiomatica limitada a cinco idiomas (en, fr, de, es, pt); no se garantiza rendimiento en otros idiomas.
- Las puntuaciones de WER (1,5% en LibriSpeech test-clean) no han sido reproducidas por Saystroke y corresponden a mediciones upstream; deben interpretarse con cautela.
- La licencia del modelo es Apache 2.0, separada de la licencia MIT de la aplicacion Saystroke; el uso comercial del modelo debe ceñirse a los terminos de Apache 2.0.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por la comunidad.
- El contenido del repositorio es una redistribucion sin cambios de una conversion de terceros (handy-computer); la trazabilidad de la cuantizacion Q8_0 depende de ese repositorio intermedio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/granite-speech-4.1-2b-plus-gguf
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-4.1-2b-plus
- Conversion GGUF original (handy-computer): https://huggingface.co/handy-computer/granite-speech-4.1-2b-plus-gguf
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil del autor: https://huggingface.co/Saystroke
- Descarga directa del GGUF Q8_0: https://huggingface.co/Saystroke/granite-speech-4.1-2b-plus-gguf/resolve/main/granite-speech-4.1-2b-plus-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/granite-speech-4.1-2b-plus-gguf/blob/main/LICENSE
- Creditos: https://huggingface.co/Saystroke/granite-speech-4.1-2b-plus-gguf/blob/main/NOTICE
