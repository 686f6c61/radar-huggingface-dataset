# Phoonnx/glowtts-en_us-judy_bieber

## Resumen

Glow-TTS en inglés estadounidense con la voz "judy_bieber", empaquetado en formato ONNX por Phoonnx a partir del modelo original publicado por Rhasspy dentro del proyecto Larynx (version 1.0). Es un modelo de sintesis de voz (text-to-speech) que convierte fonemas IPA generados por gruut en un espectrograma, que posteriormente se transforma en audio mediante el vocoder HiFi-GAN multi-VCTK small. No es un modelo de lenguaje: su unico proposito es la generacion de audio hablado a partir de texto.

El modelo emplea la arquitectura Glow-TTS, un modelo generativo basado en flujos normalizadores que aprende una alineacion monotona entre fonemas y frames de espectrograma sin necesidad de atencion autorregresiva, lo que permite sintesis rapida y paralela. El repositorio pesa aproximadamente 0,1 GB y esta pensado para ejecutarse en entornos ligeros, incluidos dispositivos de bajos recursos, mediante la libreria phoonnx y su integracion con el asistente OVOS.

Su relevancia actual es practica: ofrece una voz inglesa preentrenada y empaquetada en ONNX, lista para desplegar en pipelines de TTS sin dependencias pesadas de PyTorch, con solo 84 descargas y sin likes, lo que indica un uso niche dentro del ecosistema Rhasspy/OVOS. La licencia no esta registrada en el repositorio, lo que supone una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flujos normalizadores) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo indica formato ONNX sin detallar cuantizacion) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis de voz basado en flujos normalizadores (normalizing flows) que modela la distribucion conjunta de fonemas y espectrogramas. A diferencia de los modelos seq2seq con atencion autorregresiva, Glow-TTS aprende una alineacion monotona mediante programacion dinamica durante el entrenamiento, lo que permite generar el espectrograma completo en paralelo y reduce la latencia de inferencia. El modelo produce un mel-espectrograma que el vocoder HiFi-GAN multi-VCTK small convierte en forma de onda de audio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino adicional. El modelo original procede del proyecto Larynx de Rhasspy (version 1.0), orientado a voces de sintesis para asistentes de voz locales. La innovacion destacable es el empaquetado ONNX para phoonnx, que elimina la dependencia de PyTorch en tiempo de inferencia y permite su uso en OVOS y en entornos embebidos.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles estadounidense a partir de texto plano.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut integrado en scriptconv.
- Generacion de audio WAV a traves del vocoder HiFi-GAN multi-VCTK small, descargado automaticamente por phoonnx.
- Integracion con el asistente OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en Python mediante la libreria phoonnx con pesos ONNX.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada exclusivamente a en-US.

## Casos de uso

- Asistente de voz local en OVOS: el modelo se selecciona en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx` y proporciona respuestas habladas en ingles sin conexion a servicios en la nube, gracias a su formato ONNX ligero.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: se puede invocar `voice.synthesize_wav(text, wav_file)` para generar avisos hablados en ingles con baja latencia, adecuado para sistemas con recursos limitados.
- Prototipado de interfaces conversacionales: permite validar flujos de dialogo en ingles antes de invertir en voces comerciales, usando la voz judy_bieber como referencia.
- Accesibilidad para personas con discapacidad visual: conversion de texto en pantalla a audio en ingles estadounidense en aplicaciones de lectura, con un peso de repositorio de solo 0,1 GB.
- Generacion de audio para contenidos educativos o demos: sintesis de frases en ingles para materiales de aprendizaje de idiomas o pruebas de concepto.
- Integracion en pipelines de CI/CD para pruebas de regresion de TTS: al ser ONNX y no requerir GPU, se puede ejecutar en runners de integracion continua para verificar que la sintesis produce audio valido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB) y la naturaleza ONNX del modelo, es previsible que funcione en CPU sin GPU dedicada, aunque no se confirma en la informacion.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU en la model card.
- Cabe en GPU de consumo: no confirmado, pero el reducido tamano del modelo sugiere que si; no hay datos oficiales.
- Opciones de despliegue: libreria phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/glowtts-en_us-judy_bieber | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | Hugging Face, 84 descargas |
| Otras voces Glow-TTS de la coleccion Phoonnx | Glow-TTS + HiFi-GAN | en-US y otras | ONNX | other | Coleccion Glow-TTS en Hugging Face |
| Voces Larynx originales (Rhasspy) | Glow-TTS | en-US y otras | tar.gz (PyTorch) | segun upstream | GitHub rhasspy/larynx |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no registrada: la model card indica explicitamente que no hay licencia registrada y recomienda consultar la release upstream antes de usar el modelo; esto supone un riesgo legal para uso comercial.
- Idioma unico: solo soporta ingles estadounidense (en-US); no es multilingue.
- Dependencia del front-end gruut: la calidad de la sintesis depende de la fonemizacion correcta del texto de entrada; texto fuera de dominio puede producir pronunciaciones erroneas.
- Riesgo de alucinacion acustica: como todo modelo generativo de voz, puede producir artefactos o prosodia incorrecta en frases largas o con puntuacion atipica.
- Sesgos de la voz: la voz "judy_bieber" procede de un dataset concreto de Larynx; puede presentar sesgos de acento, genero y estilo limitados al corpus de entrenamiento.
- Sin datos de benchmarks: no hay metricas objetivas (MOS, WER) publicadas en la informacion disponible, lo que dificulta evaluar su calidad frente a alternativas.
- Peso y mantenimiento: el repositorio tiene pocas descargas y actualizaciones recientes; el soporte a largo plazo depende de los proyectos phoonnx y scriptconv.
- No apto para tareas de lenguaje: no soporta razonamiento, codigo, tool calling ni agentes; su uso esta restringido a sintesis de voz.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-judy_bieber
- Upstream Larynx (release v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_judy_bieber-glow_tts.tar.gz
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
