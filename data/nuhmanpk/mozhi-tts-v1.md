# nuhmanpk/mozhi-tts-v1

## Resumen

Mozhi TTS v1 es un modelo de sintesis de voz (text-to-speech) especializado en malayalam, desarrollado por el usuario nuhmanpk y publicado en Hugging Face. Se trata de un fine-tuning del modelo Kokoro-82M de hexgrad, un modelo TTS ligero de arquitectura basada en StyleTTS2, adaptado para generar voz natural en malayalam y en manglish (malayalam escrito con caracteres latinos). El modelo resuelve el problema de la escasez de sistemas TTS de calidad para malayalam, un idioma dravidico con mas de 35 millones de hablantes y una representacion limitada en herramientas de sintesis vocal open source.

El modelo se distribuye en formato ONNX y esta disenado para inferencia en dispositivo (on-device), sin conexion y en CPU, lo que lo hace adecuado para aplicaciones de voz en tiempo real en entornos con recursos limitados. Con aproximadamente 937 millones de parametros y un tamano de repositorio de 0,8 GB, es un modelo compacto que prioriza la eficiencia sobre la escala. La licencia CC-BY-SA 4.0 permite uso comercial con atribucion y compartir igual.

Es relevante ahora porque demuestra que es posible adaptar modelos TTS pequenos y eficientes a idiomas de bajos recursos mediante fine-tuning, y porque su enfoque en manglish facilita la integracion en aplicaciones de mensajeria y asistentes de voz para usuarios que escriben malayalam con alfabeto latino. El acceso esta restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de su descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Kokoro-82M (StyleTTS2 con decoder ISTFTNet), adaptada a malayalam |
| Parametros totales | 937.817.577 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX (formato de exportacion); no se detallan niveles de cuantizacion |
| Idiomas soportados | Malayalam (ml), manglish (malayalam en caracteres latinos) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | ONNX (repo de 0,8 GB); libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de Kokoro-82M, un TTS de 82 millones de parametros construido sobre StyleTTS2 con un decoder ISTFTNet, conocido por su calidad de voz natural con un coste computacional muy bajo. El fine-tuning eleva el numero de parametros hasta los 937 millones reportados en safetensors, lo que sugiere una adaptacion sustancial de la cabeza del modelo o de los modulos de estilo y prosodia para el inventario fonetico y las particularidades prosodicas del malayalam. La arquitectura resultante mantiene el enfoque de sintesis neuronal extremo a extremo con generacion de forma de onda mediante ISTFTNet.

El entrenamiento se realizo sobre el dataset nuhmanpk/mozhi-malayalam-speech, complementado con el corpus ai4bharat/Rasa, segun los tags del repositorio. No se dispone de informacion publica sobre el numero exacto de horas de audio, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente a TTS). La innovacion principal es la adaptacion de un modelo TTS pequeno y eficiente a un idioma de bajos recursos, con soporte explicito para manglish, lo que amplia la accesibilidad para usuarios que no escriben en alfabeto malayalam. La exportacion a ONNX y el diseno para CPU permiten inferencia en tiempo real sin GPU.

## Capacidades

- Sintesis de voz en malayalam a partir de texto en alfabeto malayalam.
- Soporte de manglish: entrada de texto malayalam transcrito con caracteres latinos.
- Generacion de voz expresiva con control de prosodia y estilo heredado de Kokoro.
- Inferencia en dispositivo (on-device), sin conexion y en CPU.
- Ejecucion en tiempo real gracias al modelo compacto y la exportacion ONNX.
- Aplicaciones de voice-over y locucion automatizada.
- No se documenta soporte de tool calling ni de agentes multi-paso (no aplicable a un modelo TTS).
- Capacidades multilingues limitadas al malayalam y manglish.
- No se documentan modos de razonamiento, vision ni audio de entrada.

## Casos de uso

- Audiolibros y narracion en malayalam: el modelo genera voz natural para convertir textos largos en audio, adecuado por su bajo coste y su capacidad de ejecucion en CPU sin infraestructura GPU.
- Asistentes de voz para aplicaciones moviles: al ejecutarse on-device y en tiempo real, permite respuestas habladas en malayalam sin enviar datos a la nube, lo que mejora la privacidad y reduce la latencia.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de contenido web y documentos en malayalam, con soporte de manglish para textos informales.
- Voice-over para videos y contenido educativo: generacion de locuciones en malayalam para cursos, tutoriales y material divulgativo sin necesidad de estudio de grabacion.
- Integracion en chatbots y sistemas de atencion al cliente: sintesis de respuestas en malayalam para usuarios que escriben en manglish en plataformas de mensajeria.
- Sistemas de navegacion y avisos por voz: anuncios hablados en malayalam en aplicaciones de transporte o conduccion, con inferencia local y baja latencia.
- Prototipado rapido de interfaces de voz: gracias al formato ONNX y a la licencia permisiva, permite integrar TTS en demos y productos experimentales con esfuerzo minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo esta disenado para CPU. En GPU, una tarjeta con 2-4 GB de VRAM seria suficiente para el modelo en formato ONNX.
- GPU recomendadas: no necesarias; opcionalmente cualquier GPU consumer (RTX 3060, RTX 4090) para acelerar la inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime, transformers con soporte ONNX, y potencialmente llama.cpp u Ollama no aplican (no es un modelo de lenguaje). Se puede integrar via Python con onnxruntime.
- Latencia y throughput estimados: no disponibles de forma oficial; el diseno apunta a tiempo real en CPU, con un tamano de 0,8 GB que sugiere latencias bajas por frase.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mozhi TTS v1 | 937.817.577 | no disponible | Malayalam, manglish | CC-BY-SA 4.0 | Gated en Hugging Face |
| Kokoro-82M (base) | 82 M | no disponible | Ingles y otros | Apache 2.0 (segun modelo base) | Publico |
| Modelos TTS multilingues comerciales (p. ej. ElevenLabs) | no disponible | no disponible | Multiples | Propietaria | API comercial |

La comparativa directa con alternativas open source especificas para malayalam es limitada por la falta de datos publicos de benchmarks. Kokoro-82M sirve como referencia de arquitectura y eficiencia, mientras que Mozhi anade la adaptacion al malayalam con un coste de parametros mayor.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con datasets especificos (mozhi-malayalam-speech y Rasa), puede reproducir sesgos de acento, genero o registro presentes en el corpus.
- Riesgo de alucinacion: en TTS, el riesgo se traduce en pronunciaciones incorrectas o prosodia anomalа ante palabras fuera del vocabulario o manglish no estandar.
- Limitaciones de contexto o idioma: soporta unicamente malayalam y manglish; no se documenta longitud maxima de texto por inferencia.
- Restricciones de licencia: CC-BY-SA 4.0 permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia; el acceso esta restringido (gated) y requiere aceptar condiciones.
- Caveats para produccion: la calidad en manglish puede variar segun la transcripcion; no hay benchmarks publicos que garanticen robustez en dominios especializados; el modelo base Kokoro tiene su propia licencia que debe verificarse para uso comercial.
- El modelo no es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/nuhmanpk/mozhi-tts-v1
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Dataset de entrenamiento: https://huggingface.co/datasets/nuhmanpk/mozhi-malayalam-speech
- Dataset complementario: https://huggingface.co/datasets/ai4bharat/Rasa
