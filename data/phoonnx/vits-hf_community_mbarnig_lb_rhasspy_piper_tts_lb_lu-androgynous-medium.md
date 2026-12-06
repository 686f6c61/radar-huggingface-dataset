# Phoonnx/vits-hf_community_mbarnig_lb_rhasspy_piper_tts_lb_LU-androgynous-medium

## Resumen

Este repositorio contiene un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, empaquetado en formato ONNX por el usuario Phoonnx para su uso con la libreria phoonnx. El modelo original fue entrenado por mbarnig a partir del corpus Rhasspy Piper TTS para la variante luxemburguesa del idioma luxemburgues (lb-LU), con una voz de tipo androgynous y calidad media. El paquete no introduce cambios en los pesos: se limita a adaptar el modelo upstream al formato y a la interfaz de inferencia de phoonnx.

El modelo resuelve la sintesis de voz en luxemburgues, un idioma de bajos recursos con escasa cobertura en sistemas TTS comerciales. Su relevancia practica radica en que permite integrar sintesis de voz luxemburguesa en asistentes de voz open source como OVOS, mediante el plugin ovos-tts-plugin-phoonnx, sin depender de servicios en la nube. El repositorio es de tamano reducido (0,1 GB) y esta publicado bajo licencia CC-BY-4.0.

La entrada de texto no es texto plano directo: el modelo espera fonemas en alfabeto IPA generados por espeak-ng, lo que condiciona tanto el pipeline de inferencia como la calidad de la pronunciacion. Es, por tanto, una pieza de infraestructura TTS mas que un modelo de lenguaje, y debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no procesa contexto de texto) |
| Tipos de cuantizacion | no disponible; pesos distribuidos en ONNX |
| Idiomas soportados | lb-LU (luxemburgues, variante de Luxemburgo) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Voz | androgynous, calidad media |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto basado en transformers, un prior variacional, un decoder generativo y un discriminador adversarial entrenado con perdidas de dominio temporal y espectral. El modelo genera waveform directamente a partir de fonemas, sin etapas separadas de duracion o vocoder clasico. La variante empaquetada aqui corresponde a la configuracion "medium" del upstream de mbarnig, orientada a un equilibrio entre calidad y coste computacional.

No se dispone de informacion sobre el numero de horas de audio, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de fine-tuning o ajuste de prosodia mas alla del pipeline estandar de Rhasspy Piper TTS. El front-end de texto es externo al modelo: phoonnx delega la normalizacion y la fonemizacion en la libreria scriptconv, que usa EspeakPhonemizer para producir los fonemas IPA que consume la red. Esta separacion implica que la calidad final depende tanto del modelo como de la version de espeak-ng instalada.

## Capacidades

- Sintesis de voz a partir de texto en luxemburgues (lb-LU), con salida en formato WAV.
- Generacion de audio mediante fonemas IPA producidos por espeak-ng, lo que permite control fino de la pronunciacion si se proporcionan fonemas directamente.
- Integracion con asistentes de voz OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Uso en Python a traves de TTSModelManager y en navegador mediante phoonnx.js (que soporta entrada espeak o unicode).
- Voz unica de tipo androgynous con calidad media; no se documentan voces multiples ni control de estilo, emocion o velocidad mas alla de los parametros estandar de phoonnx.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz domesticos en luxemburgues: integracion en OVOS mediante el plugin ovos-tts-plugin-phoonnx, seleccionando la voz piper_community/mbarnig/lb-LU_androgynous en mycroft.conf para respuestas habladas en tiempo real.
- Lectura de notificaciones y alertas en aplicaciones locales: el modelo sintetiza mensajes cortos en lb-LU con baja latencia, adecuado para sistemas embebidos o Raspberry Pi que ejecutan phoonnx en local.
- Accesibilidad para hablantes de luxemburgues: conversion de texto a voz en lectores de pantalla o interfaces de voz para personas con discapacidad visual, sin depender de servicios cloud.
- Generacion de audio para contenidos educativos o culturales en luxemburgues: narracion de materiales didacticos o patrimoniales donde no existen voces comerciales de calidad para este idioma.
- Prototipado de interfaces conversacionales multilingues: uso como voz de un idioma de bajos recursos dentro de un pipeline mayor que combine varios modelos TTS de phoonnx.
- Pruebas de regresion en pipelines de TTS: al ser un modelo ONNX pequeno (0,1 GB), sirve para validar el front-end de scriptconv y la fonemizacion espeak-ng en integracion continua.
- Demos web de sintesis de voz: phoonnx.js permite ejecutar esta voz en el navegador con la demo de tigregotico.pt/demo, util para validacion rapida sin instalacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se dispone de metricas MOS, MCD ni comparativas objetivas de calidad para este modelo en la documentacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (0,1 GB) y la arquitectura VITS "medium", la huella es reducida y cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM deberia ser suficiente; tambien es viable en CPU para sintesis de frases cortas.
- Cabe en GPU consumer: si, previsiblemente en modelos como GTX 1650, RTX 3050, RTX 4060 o superiores; no se documentan requisitos minimos oficiales.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- Latencia y throughput estimados: no disponibles. La latencia dependera de la longitud del texto, del backend ONNX Runtime y del hardware; la fonemizacion con espeak-ng anade un coste adicional por frase.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Phoonnx/vits-hf_community_mbarnig_lb_rhasspy_piper_tts_lb_LU-androgynous-medium) | VITS | lb-LU | CC-BY-4.0 | ONNX | Hugging Face, 87 descargas |
| mbarnig/lb_rhasspy_piper_tts (upstream) | VITS | lb-LU | CC-BY-4.0 | Piper/ONNX | Hugging Face |
| Otras voces Piper de Rhasspy para idiomas de bajos recursos | VITS | varios | variable | ONNX | Hugging Face, repositorios Rhasspy |

No se dispone de datos de rendimiento comparativo (MOS, latencia) entre estas alternativas en la informacion proporcionada. La diferencia principal frente al upstream es el empaquetado para phoonnx y la integracion con scriptconv y OVOS.

## Limitaciones y advertencias

- La entrada debe ser texto en luxemburgues (lb-LU); el modelo no esta entrenado para otros idiomas y producira pronunciaciones incorrectas fuera de ese ambito.
- La calidad depende de espeak-ng: si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, segun advierte la propia model card.
- Voz unica androgynous de calidad media; no hay control de emocion, estilo ni velocidad mas alla de los parametros de phoonnx.
- Riesgo de prosodia incorrecta en textos con numeros, siglas o palabras extranas, ya que la normalizacion depende de scriptconv y de las reglas de espeak-ng para lb-LU.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es obligatorio citar al autor original (mbarnig) y respetar los terminos de la licencia.
- No se documentan sesgos especificos, pero al entrenarse sobre un corpus limitado de un idioma de bajos recursos puede reflejar sesgos de los hablantes y del dominio del corpus Rhasspy.
- El modelo no genera texto ni razona: no debe evaluarse con benchmarks de LLM ni usarse para tareas distintas de la sintesis de voz.
- No se dispone de informacion sobre el numero de parametros, horas de audio de entrenamiento ni evaluaciones subjetivas, lo que limita la comparacion rigurosa con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_mbarnig_lb_rhasspy_piper_tts_lb_LU-androgynous-medium
- Upstream (mbarnig): https://huggingface.co/mbarnig/lb_rhasspy_piper_tts/tree/main/lb/lb_LU/androgynous/medium
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
