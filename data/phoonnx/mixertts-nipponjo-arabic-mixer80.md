# Phoonnx/mixertts-nipponjo-arabic-mixer80

## Resumen

MixerTTS nipponjo arabic mixer80 es un modelo de sintesis de voz (text-to-speech) para arabe, empaquetado por Phoonnx a partir del modelo original de nipponjo (tts-arabic-onnx). El modelo sigue la arquitectura MixerTTS y se distribuye en formato ONNX, lo que permite su ejecucion en entornos Python y en el asistente de voz OVOS mediante el plugin ovos-tts-plugin-phoonnx. Con 91 descargas y ningun "like" en el momento de la consulta, se trata de un artefacto de nicho orientado a la integracion en pipelines TTS concretos mas que a un uso generalista.

El flujo de sintesis es en dos etapas: el modelo MixerTTS genera un espectrograma a partir de fonemas y un vocoder HiFi-GAN especifico para arabe (hifigan-ar-nipponjo) lo convierte en audio. La entrada de texto no es texto plano directo, sino fonemas en el alfabeto Buckwalter generados por el fonemizador Mantoq (MantoqPhonemizer) de la libreria scriptconv, que phoonnx descarga e instala como extra.

La relevancia de esta ficha es limitada pero clara: cubre una laguna de TTS en arabe dentro del ecosistema phoonnx/OVOS, con un modelo pequeno y desplegable en CPU via ONNX. No obstante, la licencia no esta registrada ("other" sin detalle) y el repositorio ocupa 0.0 GB, lo que sugiere que los pesos pueden no estar incluidos o que el tamano es minimo; conviene verificar el contenido real antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixerTTS (generador de espectrogramas) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en ONNX) |
| Idiomas soportados | arabe (ar) |
| Licencia | other (sin licencia concreta registrada) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas mantoq en alfabeto Buckwalter |
| Vocoder asociado | hifigan-ar-nipponjo |
| Libreria de inferencia | phoonnx |
| Tamano del repositorio | 0.0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura es MixerTTS, un modelo generador de espectrogramas mel que se apoya en un vocoder HiFi-GAN especifico para arabe para producir la forma de onda final. El modelo no procesa texto crudo: requiere una etapa previa de normalizacion y fonemizacion con MantoqPhonemizer (scriptconv_nonfree.phonemizers.ar), que transforma el texto arabe en una secuencia de fonemas representados en alfabeto Buckwalter. Esta separacion entre front-end de texto, acustica y vocoder es la habitual en pipelines TTS neuronales y permite sustituir componentes de forma independiente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del entrenamiento. El modelo original procede de nipponjo/tts-arabic-onnx y este repositorio es unicamente un empaquetado para phoonnx, por lo que los detalles de entrenamiento deben consultarse en el repositorio upstream. Tampoco se documentan tecnicas de decodificacion especulativa ni atencion lineal.

## Capacidades

- Sintesis de voz (text-to-speech) en arabe a partir de texto normalizado y fonemizado.
- Generacion de espectrogramas mel mediante MixerTTS y conversion a audio con vocoder HiFi-GAN.
- Integracion nativa con la libreria phoonnx en Python (TTSModelManager, synthesize_wav).
- Soporte en OVOS mediante el plugin ovos-tts-plugin-phoonnx, configurable en mycroft.conf.
- Front-end de texto basado en scriptconv con el fonemizador Mantoq para arabe.
- Ejecucion en ONNX, lo que facilita despliegue en CPU y entornos sin GPU.
- No se documentan capacidades de clonacion de voz, control de estilo, emocion, tool calling ni agentes.

## Casos de uso

- Asistentes de voz en arabe sobre OVOS: el modelo se selecciona como voz en mycroft.conf y permite respuestas habladas en arabe dentro de un asistente domestico o de escritorio, aprovechando la integracion directa del plugin.
- Lectura de contenidos en arabe en aplicaciones de accesibilidad: conversion de articulos o mensajes a audio para usuarios con discapacidad visual, con la ventaja de que el modelo corre en ONNX y no exige GPU.
- Generacion de audiolibros o podcasts en arabe: sintesis por lotes de textos largos previamente normalizados y fonemizados con scriptconv, almacenando los WAV resultantes.
- Notificaciones y avisos automatizados en arabe: integracion en sistemas de alertas (transporte, banca, administracion) que necesitan locuciones generadas dinamicamente sin depender de grabaciones humanas.
- Prototipado de interfaces conversacionales en arabe: uso del modelo como componente TTS en pruebas de concepto de asistentes, dado su bajo coste de despliegue en CPU.
- Investigacion en TTS arabe: el modelo sirve como linea base reproducible en ONNX para comparar con otros sistemas de sintesis en arabe, especialmente en estudios de fonemizacion con Mantoq.
- Educacion de idiomas: generacion de ejemplos de pronunciacion en arabe a partir de texto, con la salvedad de que la calidad y naturalidad no estan documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo ONNX de TTS de tamano reducido (repositorio de 0.0 GB), es probable que funcione en CPU, pero no se confirma.
- GPU recomendadas: no disponible; no se documentan requisitos de GPU.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX sugiere que puede ejecutarse en CPU y en GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: phoonnx (Python) y OVOS mediante ovos-tts-plugin-phoonnx; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/mixertts-nipponjo-arabic-mixer80 | MixerTTS + HiFi-GAN | arabe | ONNX | other (sin especificar) | Hugging Face |
| nipponjo/tts-arabic-onnx (upstream) | TTS arabe ONNX | arabe | ONNX | no disponible | Hugging Face |
| Otros modelos de la coleccion MixerTTS de Phoonnx | MixerTTS | varios | ONNX | other | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia figura como "other" sin texto concreto; la propia model card advierte de que no hay licencia registrada y recomienda revisar la version upstream antes de usarlo. No se garantiza el uso comercial.
- El repositorio ocupa 0.0 GB segun Hugging Face, lo que puede indicar que los pesos no estan incluidos o que el empaquetado es incompleto; verificar antes de integrar.
- El modelo solo soporta arabe; no hay capacidades multilingues documentadas.
- Requiere un front-end especifico (MantoqPhonemizer via scriptconv con el extra ar-phonemizers); sin el, la entrada de texto no es valida.
- Depende de un vocoder externo (hifigan-ar-nipponjo) que phoonnx descarga junto con la voz; un fallo en esa descarga impide la sintesis.
- No hay informacion sobre sesgos, tasa de alucinacion (en TTS, artefactos o pronunciacion incorrecta) ni calidad subjetiva (MOS).
- No se documentan limitaciones de longitud de texto ni de contexto.
- El numero de descargas (91) y la ausencia de "likes" sugieren poca validacion por parte de la comunidad; conviene probarlo en el caso de uso concreto antes de produccion.
- La fecha de creacion del repositorio (2026) es posterior a la fecha habitual de consulta; verificar la vigencia y el estado del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/mixertts-nipponjo-arabic-mixer80
- Modelo upstream: https://huggingface.co/nipponjo/tts-arabic-onnx
- Vocoder: https://huggingface.co/Phoonnx/hifigan-ar-nipponjo
- Coleccion MixerTTS: https://huggingface.co/collections/Phoonnx/mixertts-6af8ea927256661d4786e3a8
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
