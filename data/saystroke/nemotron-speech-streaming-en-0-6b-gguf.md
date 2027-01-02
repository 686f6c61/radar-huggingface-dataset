# Saystroke/nemotron-speech-streaming-en-0.6b-gguf

## Resumen

Nemotron Speech Streaming English 0.6B (GGUF) es una cuantizacion en formato GGUF del modelo de reconocimiento automatico del habla (ASR) en streaming `nvidia/nemotron-speech-streaming-en-0.6b`, redistribuida por el usuario Saystroke para su ejecucion con el runtime `transcribe.cpp` dentro de la aplicacion Saystroke. El modelo original lo desarrolla NVIDIA y esta orientado a transcripcion de voz en tiempo real en ingles, emitiendo texto parcial mientras el usuario habla. El artefacto pesa 729,7 MB en disco (0,7 GB de repositorio) y contiene 618 millones de parametros.

La relevancia practica de esta ficha radica en que permite ejecutar un modelo ASR de 618 M de parametros de forma local y sin conexion en equipos de consumo, algo poco habitual en transcripcion en streaming con emision incremental. La cuantizacion publicada es Q8_0 y la model card reporta una tasa de error de palabras (WER) del 2,31 % en LibriSpeech test-clean, si bien advierte de que esas mediciones provienen del conversion previa de Handy y no han sido reproducidas de forma independiente por Saystroke.

Se trata, por tanto, de un modelo de un solo proposito: transcripcion de audio a texto en ingles, no un modelo de lenguaje generativo. No incluye capacidades de razonamiento, generacion de codigo, tool calling ni vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR en streaming de NVIDIA; no se detalla la arquitectura interna en la informacion proporcionada) |
| Parametros totales | 618.079.745 (618 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (unica variante publicada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | GGUF (`nemotron-speech-streaming-en-0.6b-Q8_0.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni los datos de entrenamiento (numero de tokens, composicion del corpus, uso de tecnicas como RLHF o DPO). Lo unico documentado es que se trata de un modelo de reconocimiento automatico del habla con capacidad de streaming, es decir, disenado para procesar audio de forma incremental y emitir transcripciones parciales durante la locucion, y que soporta marcas de tiempo (timestamps).

El artefacto publicado no es un entrenamiento nuevo: es una cuantizacion Q8_0 del modelo original de NVIDIA realizada por Handy, redistribuida sin cambios por Saystroke. El runtime objetivo es `transcribe.cpp` y el modelo se integra en la aplicacion Saystroke, que ejecuta inferencia local en el ordenador del usuario. El peso en disco del fichero GGUF es de 729,7 MB y el SHA-256 declarado es `90d8c89714cd31efc88be62a40c6b2bea57e0cc2063af1ffe2c28f1a228ca110`.

## Capacidades

- Transcripcion automatica de voz a texto en ingles con modo streaming y emision de texto parcial durante el habla.
- Generacion de marcas de tiempo en la transcripcion.
- Inferencia completamente local y sin conexion a traves del runtime `transcribe.cpp`.
- Ejecucion en la aplicacion Saystroke (flujo: Models, buscar el modelo, Download, Use).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta flujos de agentes ni razonamiento multi-paso.
- Monolingue: unicamente ingles (`en`).

## Casos de uso

- Subtitulado en directo de reuniones y videollamadas: el modo streaming permite mostrar texto parcial mientras los participantes hablan, y las marcas de tiempo facilitan sincronizar los subtitulos con el audio.
- Dictado local en aplicaciones de escritorio: al ejecutarse con `transcribe.cpp` sin conexion, puede integrarse en editores de texto o herramientas de notas para dictar en ingles con latencia inferior a un bucle de envio a un servicio en la nube.
- Transcripcion de clases, entrevistas y notas de voz: el modelo genera texto con timestamps, lo que simplifica la busqueda posterior por marcas temporales en grabaciones en ingles.
- Automatizacion de actas de reunion offline: en entornos con requisitos de privacidad o sin acceso a red, un modelo de 0,7 GB se puede desplegar en el propio puesto de trabajo sin enviar audio a terceros.
- Accesibilidad para personas con discapacidad auditiva: la emision incremental permite presentar subtitulos en pantalla con retraso minimo durante una conversacion presencial o una charla.
- Prototipado de interfaces de voz para desarrolladores: el formato GGUF y el runtime `transcribe.cpp` permiten probar pipelines de ASR en streaming en un portatil antes de escalar a un servicio de produccion, y el WER reportado (2,31 % en LibriSpeech test-clean) sirve como referencia de la calidad base.

## Benchmarks y rendimiento

Los unicos datos disponibles son las mediciones del upstream (Handy) para esta cuantizacion, que Saystroke reproduce en su model card advirtiendo de que no las ha comprobado de forma independiente.

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 2,31 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, otros conjuntos de test, latencia o throughput) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el fichero GGUF Q8_0 ocupa 729,7 MB en disco y los pesos totales suman 618 M de parametros; la model card indica que hay que reservar memoria adicional para el motor y los buffers de audio.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: el tamano inferior a 1 GB de pesos hace plausible su ejecucion en GPU de consumo, pero la informacion disponible no confirma modelos concretos ni requisitos minimos.
- Opciones de despliegue: `transcribe.cpp` (runtime objetivo segun los tags de la ficha) y la aplicacion Saystroke. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | WER LibriSpeech test-clean | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron Speech Streaming English 0.6B (GGUF) | 618 M | No disponible | 2,31 % | NVIDIA Open Model License | GGUF Q8_0 |
| `nvidia/nemotron-speech-streaming-en-0.6b` (original) | 618 M | No disponible | No disponible | NVIDIA Open Model License | No disponible |
| Alternativas de ASR en streaming | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Monolingue: unicamente soporta ingles; no se debe esperar transcripcion util de audio en castellano u otros idiomas.
- Sesgos y robustez: no se documentan sesgos conocidos ni evaluaciones por acento, ruido de fondo o dominio; el unico dato de calidad es el WER del 2,31 % en un conjunto de lectura limpia (LibriSpeech test-clean), que no representa condiciones reales de microfono y sala.
- Riesgo de errores de transcripcion: al ser un modelo ASR, puede producir palabras incorrectas, nombres propios mal transcritos y omisiones; no debe usarse sin revision en contextos legales o medicos.
- Longitud de contexto y ventana de streaming: no documentadas, lo que impide estimar el limite de audio continuo sin reinicio de estado.
- Licencia: NVIDIA Open Model License, distinta de la licencia MIT de la aplicacion Saystroke; es necesario revisar sus terminos antes de cualquier uso comercial o redistribucion.
- Verificacion: las metricas declaradas no han sido reproducidas de forma independiente por Saystroke; conviene validar el modelo sobre el propio conjunto de audio antes de llevarlo a produccion.
- Artefacto redistribuido: es una cuantizacion Q8_0 sin cambios de Handy; no se documentan otras precisiones (Q4, Q5, FP16) en este repositorio.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de redactar la ficha; no hay historial de uso comunitario ni soporte documentado.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Saystroke/nemotron-speech-streaming-en-0.6b-gguf
- Descarga directa del fichero Q8_0: https://huggingface.co/Saystroke/nemotron-speech-streaming-en-0.6b-gguf/resolve/main/nemotron-speech-streaming-en-0.6b-Q8_0.gguf?download=true
- Licencia en el repositorio: https://huggingface.co/Saystroke/nemotron-speech-streaming-en-0.6b-gguf/blob/main/LICENSE
- Credits / NOTICE: https://huggingface.co/Saystroke/nemotron-speech-streaming-en-0.6b-gguf/blob/main/NOTICE
- Modelo base original de NVIDIA: https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b
- Conversion GGUF de Handy (mediciones upstream): https://huggingface.co/handy-computer/nemotron-speech-streaming-en-0.6b-gguf/blob/7d9b719206789e4068d87c6398262ab4dfd4e45d/README.md
- Perfil del autor Saystroke: https://huggingface.co/Saystroke
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
