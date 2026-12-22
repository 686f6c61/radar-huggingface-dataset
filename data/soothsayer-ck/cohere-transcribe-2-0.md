# Soothsayer-CK/cohere-transcribe-2.0

## Resumen

Soothsayer-CK/cohere-transcribe-2.0 es una redistribucion cuantizada del modelo de reconocimiento automatico del habla (ASR) CohereLabs/cohere-transcribe-2.0, desarrollado originalmente por Cohere Labs. El modelo original realiza transcripcion de voz a texto en 14 idiomas y, segun la model card, es mas preciso que Nano a la mitad de velocidad, aunque no se especifica a que modelo "Nano" se refiere ni se aportan metricas concretas.

Esta copia, mantenida por el usuario Soothsayer-CK para el proyecto Soothsayer Saga, no anade entrenamiento ni fine-tuning: ofrece los mismos pesos en formatos alternativos (GGUF Q8_0 y ONNX int8) para facilitar su despliegue en entornos sin GPU y en CPU sin instrucciones AVX2. El repositorio ocupa 5,3 GB y los metadatos del Hub indican 2.147.302.279 parametros en los pesos completos.

Su relevancia practica radica en la disponibilidad de artefactos listos para inferencia local (llama.cpp via GGUF y runtime ONNX) bajo licencia Apache-2.0, lo que simplifica la integracion en aplicaciones de transcripcion on-premise sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR encoder-decoder; la model card no detalla la arquitectura interna) |
| Parametros totales | 2.147.302.279 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0; ONNX int8 con pesos redondeados a 7 bits por canal y algunas capas en float16 |
| Idiomas soportados | 14 idiomas (la lista concreta no esta disponible en la informacion proporcionada) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, ONNX, safetensors (modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo original mas alla de su tarea (automatic-speech-recognition) y de la existencia de un encoder y un decoder, inferida de los nombres de fichero del export ONNX (`encoder.int8.onnx`, `decoder.int8.onnx`). No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica de esta redistribucion es el export ONNX orientado a CPU sin AVX2: los pesos se redondean a 7 bits por canal (con algunas capas mantenidas en float16) y el preprocesado de audio se integra en el propio grafo, de modo que el modelo acepta directamente audio a 16 kHz. El GGUF Q8_0 procede de handy-computer y se incluye sin modificaciones. El repositorio incluye un fichero `SHA256SUMS` con los checksums de cada artefacto.

## Capacidades

- Reconocimiento automatico del habla (voz a texto) en 14 idiomas.
- Inferencia en CPU mediante ONNX Runtime, incluida CPU sin AVX2.
- Inferencia mediante llama.cpp u otros runtimes compatibles con GGUF Q8_0.
- Entrada de audio a 16 kHz con preprocesado integrado en el export ONNX.
- No se documentan capacidades de traduccion, diarizacion de hablantes, timestamps, tool calling ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo convierte audio de 16 kHz en texto en 14 idiomas, y la version ONNX permite ejecutarlo en servidores CPU sin GPU, lo que reduce costes en despliegues on-premise.
- Subtitulado de contenido audiovisual: integrado en un pipeline que extrae audio a 16 kHz y lo pasa por el export ONNX, se obtienen transcripciones para generar subtitulos en entornos donde no hay acelerador grafico.
- Atencion al cliente con analitica de voz: transcripcion por lotes de grabaciones de call center en CPU para alimentar indices de busqueda y analisis de calidad, aprovechando la licencia Apache-2.0 para uso comercial.
- Notas clinicas o legales dictadas: transcripcion local de dictados en entornos con requisitos de privacidad, ya que el modelo se ejecuta sin salida de datos a servicios externos.
- Accesibilidad en aplicaciones de escritorio: el GGUF Q8_0 (2,35 GB) puede cargarse con llama.cpp en equipos de sobremesa para transcribir voz en tiempo casi real sin GPU dedicada.
- Procesado por lotes de archivos de audio en servidores sin AVX2: el export ONNX int8 esta pensado explicitamente para CPU sin AVX2, lo que permite reutilizar hardware antiguo en tareas de transcripcion diferida.
- Busqueda sobre archivos de audio: transcripcion previa de un corpus de audio para construir un indice de texto consultable, con la ventaja de disponer de checksums verificables para despliegues reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma que el modelo es "mas preciso que Nano a la mitad de velocidad", sin cifras de WER, latencia ni identificacion del modelo de comparacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el GGUF Q8_0 ocupa 2,35 GB en disco y el export ONNX int8 suma aproximadamente 2,91 GB (0,22 GB decoder + 2,69 GB de datos del encoder + 6,2 MB de encoder), por lo que la huella en memoria es del orden de 2-3 GB en ambos formatos.
- GPU recomendadas: no se especifican; al tratarse de un modelo de ~2,1 mil millones de parametros, cabria en GPUs consumer como RTX 3060 12 GB o RTX 4090, aunque la informacion proporcionada no confirma requisitos.
- Cabe en GPU consumer: si, segun el tamano de los artefactos (2-3 GB), aunque no hay validacion publicada en la informacion disponible.
- Opciones de despliegue: llama.cpp u otros runtimes GGUF para el fichero Q8_0; ONNX Runtime para el export int8, con soporte explicito para CPU sin AVX2.
- Latencia y throughput: no disponibles; la unica referencia es la afirmacion de "la mitad de velocidad" frente a Nano, sin unidades ni condiciones de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos | Notas |
|---|---|---|---|---|---|---|
| Soothsayer-CK/cohere-transcribe-2.0 | 2.147.302.279 | no disponible | 14 | Apache-2.0 | GGUF Q8_0, ONNX int8 | Redistribucion cuantizada del modelo de Cohere Labs |
| CohereLabs/cohere-transcribe-2.0 | no disponible | no disponible | 14 | Apache-2.0 | safetensors | Modelo original; esta copia deriva de el |
| "Nano" (referenciado en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible | Solo se menciona como referencia de precision y velocidad; no se identifica |

No se dispone de datos suficientes para comparar con otras alternativas ASR (por ejemplo, Whisper) en parametros, contexto o rendimiento, ya que la informacion proporcionada no incluye esas cifras.

## Limitaciones y advertencias

- La model card indica que la lista de idiomas no esta detallada en el repositorio; solo se afirma que son 14, sin enumerarlos.
- No hay benchmarks publicados (WER, latencia, throughput) en la informacion disponible, por lo que el rendimiento real no puede verificarse.
- La afirmacion "mas preciso que Nano a la mitad de velocidad" carece de definicion del modelo de comparacion y de metodologia.
- Es una copia no oficial: Cohere Labs no respalda esta redistribucion, segun la propia model card.
- El export ONNX aplica redondeo a 7 bits por canal, lo que puede degradar la precision respecto al modelo original en float; no se cuantifica la perdida.
- Riesgo de alucinacion en transcripcion: no se documentan comportamientos en audio con ruido, silencios o hablantes superpuestos.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar el aviso de licencia y la atribucion a Cohere Labs.
- No se documentan requisitos de contexto ni longitud maxima de audio procesable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soothsayer-CK/cohere-transcribe-2.0
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
