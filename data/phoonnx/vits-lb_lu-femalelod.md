# Phoonnx/vits-lb_lu-femalelod

## Resumen

vits-lb_lu-femalelod es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo original fue entrenado por mbarnig y proviene del proyecto Rhasspy/Piper TTS, concretamente de la variante femaleLOD de tamano medium para luxemburgues (lb-LU). Phoonnx se limita a reempaquetar los pesos en formato ONNX y a integrarlos en su ecosistema de inferencia, que incluye el plugin OVOS para asistentes de voz.

El modelo resuelve la sintesis de voz en luxemburgues, un idioma de bajos recursos con escasa cobertura en sistemas TTS comerciales. La entrada de texto no es texto plano directo: el front-end convierte el texto a fonemas IPA mediante espeak-ng (o el port espyak) antes de alimentar el modelo, lo que condiciona tanto la integracion como la calidad de pronunciacion.

Es relevante para desarrolladores que construyen asistentes de voz o aplicaciones de accesibilidad en luxemburgues, y como ejemplo de pipeline TTS completo y ligero (repo de 0,1 GB) desplegable en local. No es un modelo de lenguaje: no genera texto, razona ni ejecuta tool calling; su unica funcion es convertir fonemas en audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference TTS, end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados; el repo no detalla variantes) |
| Idiomas soportados | luxemburgues (lb-LU) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak (alfabeto IPA) |
| Variante de voz | femaleLOD, tamano medium |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python y OVOS) |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial en entrenamiento. El modelo aprende a mapear secuencias de fonemas a formas de onda directamente, sin vocoder externo separado, lo que simplifica el despliegue. La variante empaquetada corresponde al tamano medium del pipeline Rhasspy/Piper, pensada para inferencia rapida en CPU.

No se dispone de informacion sobre el numero de tokens de audio, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o fine-tuning preferencial; la model card solo indica el origen (mbarnig/lb_rhasspy_piper_tts) y el autor. La innovacion practica del paquete es el front-end de texto: phoonnx delega la normalizacion y la fonemizacion en scriptconv, que usa `EspeakPhonemizer` de `scriptconv_copyleft.phonemizers.mul`. El modelo consume fonemas IPA, no texto crudo, de modo que la calidad final depende de espeak-ng y de sus diferencias con el port espyak.

## Capacidades

- Sintesis de voz a partir de texto en luxemburgues, previa conversion a fonemas IPA.
- Voz femenina (femaleLOD) de tamano medium, orientada a lectura de frases completas.
- Generacion de audio WAV mediante `voice.synthesize_wav(text, wav_file)`.
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`, seleccionable en `mycroft.conf`.
- Ejecucion en navegador mediante phoonnx.js, con entrada espeak o Unicode.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- Capacidad multilingue limitada al luxemburgues; no se documentan otros idiomas.
- No dispone de modo thinking ni de funciones de generacion de texto.

## Casos de uso

- Asistentes de voz en luxemburgues: el modelo se integra en OVOS mediante el plugin phoonnx y permite respuestas habladas en un asistente domestico local, sin depender de servicios en la nube.
- Lectura de contenido web o documentos: dada una frase en lb-LU, el front-end la fonemiza y el modelo genera el WAV correspondiente, util para lectores de pantalla o podcasts automatizados.
- Accesibilidad para hablantes de luxemburgues: conversion de texto a voz en aplicaciones de lectura para personas con discapacidad visual, con despliegue en local y bajo consumo de recursos.
- Prototipado de interfaces conversacionales: el tamano reducido del repo (0,1 GB) y la inferencia ONNX permiten iterar rapidamente en demos de voz sin infraestructura GPU.
- Síntesis en el navegador: mediante phoonnx.js, el modelo puede ejecutarse en el cliente para generar avisos o narraciones sin enviar texto a un servidor.
- Investigacion en TTS de bajos recursos: sirve como linea base reproducible para comparar tecnicas de fonemizacion (espeak-ng frente a espyak) y su impacto en la pronunciacion del luxemburgues.
- Generacion de avisos y anuncios pregrabados: sustitucion de locuciones fijas por sintesis dinamica en paneles informativos o sistemas de megafonia en luxemburgues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repo (0,1 GB) y la variante medium de Piper, es previsible que quepa en CPU y en GPU de gama baja, pero no se confirma en la documentacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el modelo esta empaquetado en ONNX y el ecosistema phoonnx prioriza inferencia ligera.
- Opciones de despliegue: phoonnx (Python), plugin OVOS (`ovos-tts-plugin-phoonnx`), phoonnx.js en navegador. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto/entrada | Licencia | Formato |
|---|---|---|---|---|---|
| vits-lb_lu-femalelod (este) | VITS | lb-LU | fonemas espeak IPA | CC-BY-4.0 | ONNX |
| mbarnig/lb_rhasspy_piper_tts (upstream) | VITS (Piper) | lb-LU | fonemas espeak IPA | CC-BY-4.0 | Piper/ONNX |
| Otras voces VITS de la coleccion Phoonnx | VITS | varios | fonemas espeak IPA | segun modelo | ONNX |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada; la comparacion se limita a arquitectura, idioma, licencia y formato.

## Limitaciones y advertencias

- Solo soporta luxemburgues (lb-LU); no se documentan otros idiomas ni cambio de voz.
- La entrada debe ser texto en lb-LU que el front-end convierta a fonemas IPA; texto en otros idiomas producira pronunciaciones incorrectas.
- Diferencias entre espeak-ng y el port espyak pueden provocar errores de pronunciacion en algunas palabras, segun advierte la propia model card.
- Riesgo de alucinacion acustica: como todo TTS, puede generar prosodia o articulaciones poco naturales en frases fuera de dominio.
- No se documentan sesgos de genero o acento mas alla de la etiqueta femaleLOD; la voz es exclusivamente femenina.
- Licencia CC-BY-4.0: permite uso comercial con atribucion al autor (mbarnig) y al empaquetado (Phoonnx); es necesario conservar la atribucion.
- No hay datos publicados de benchmarks, latencia ni calidad subjetiva (MOS), lo que dificulta evaluar su idoneidad en produccion.
- Dependencia de espeak-ng instalado en el sistema o del extra `phoonnx[espeak]`; sin el, la sintesis no funciona correctamente.
- El modelo no realiza normalizacion de texto de alto nivel mas alla de lo que aporte scriptconv; abreviaturas y numeros pueden requerir preprocesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-lb_lu-femalelod
- Modelo upstream: https://huggingface.co/mbarnig/lb_rhasspy_piper_tts/tree/main/lb/lb_LU/femaleLOD/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
