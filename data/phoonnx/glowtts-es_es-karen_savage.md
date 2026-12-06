# Phoonnx/glowtts-es_es-karen_savage

## Resumen

glowtts-es_es-karen_savage es un modelo de sintesis de voz (text-to-speech) en espanol de Espana, empaquetado en formato ONNX por Phoonnx a partir del modelo original de Rhasspy publicado en el proyecto Larynx. El modelo emplea la arquitectura Glow-TTS, un modelo de sintesis acustica basado en normalizing flows que genera espectrogramas de mel a partir de fonemas, y se complementa con un vocoder HiFi-GAN (hifigan-multi-vctk-small) que convierte esos espectrogramas en audio. La voz corresponde a la locutora karen_savage y esta orientada al dialecto es-ES.

El modelo no es un modelo de lenguaje generativo ni un transformer de gran escala: es un sistema TTS ligero y determinista, pensado para sintesis de voz en local. Su relevancia radica en que permite integrar sintesis de voz en espanol en asistentes de voz, sistemas de accesibilidad o aplicaciones de lectura sin depender de servicios en la nube, gracias a su formato ONNX y a su integracion con las librerias phoonnx y scriptconv, asi como con el ecosistema OVOS (Open Voice OS).

La entrada de texto se procesa mediante el fonemizador gruut, que normaliza el texto y lo convierte a fonemas IPA antes de pasarlo al modelo acustico. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja el reducido tamano del modelo. No se dispone de informacion publica sobre el numero de parametros ni sobre el contexto de entrenamiento en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico basado en normalizing flows) + vocoder HiFi-GAN (hifigan-multi-vctk-small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de LLM) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | es-ES (espanol de Espana) |
| Licencia | other (sin licencia registrada; consultar la release upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis acustica que combina normalizing flows con un mecanismo de alineamiento monotono (monotonic alignment search) para transformar secuencias de fonemas en espectrogramas de mel sin necesidad de un alineador externo entrenado por separado. La generacion de audio final se delega en un vocoder HiFi-GAN, en este caso la variante hifigan-multi-vctk-small, que convierte el espectrograma de mel en forma de onda.

El modelo procede de la release v1.0 del proyecto Larynx de Rhasspy (es-es_karen_savage-glow_tts), un conjunto de voces TTS de codigo abierto orientadas a asistentes de voz. Phoonnx se limita a empaquetar los pesos originales en ONNX e integrarlos en su libreria. No se dispone de informacion detallada sobre el numero de horas de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste fino adicionales. El front-end de texto utiliza el fonemizador gruut de la libreria scriptconv para normalizar y convertir el texto a fonemas IPA.

## Capacidades

- Sintesis de voz a partir de texto en espanol de Espana (es-ES).
- Conversion de texto a fonemas IPA mediante el fonemizador gruut.
- Generacion de espectrogramas de mel con Glow-TTS y conversion a audio con HiFi-GAN.
- Ejecucion en local mediante ONNX, sin dependencia de servicios en la nube.
- Integracion con la libreria phoonnx (Python) y con el plugin ovos-tts-plugin-phoonnx para OVOS.
- Salida de audio en formato WAV mediante la API `synthesize_wav`.
- No soporta tool calling, agentes, razonamiento multi-paso ni vision: es exclusivamente un modelo TTS.
- No dispone de modo thinking ni de capacidades multimodales mas alla del audio generado.

## Casos de uso

- Asistentes de voz en local: el modelo se integra en OVOS mediante el plugin ovos-tts-plugin-phoonnx, permitiendo que un asistente domotico responda en espanol sin enviar texto a servicios externos.
- Lectura de textos y accesibilidad: aplicaciones de lectura de pantalla o lectores de documentos pueden convertir articulos o notificaciones en audio en es-ES usando la API de phoonnx.
- Sistemas de anuncios automatizados: en entornos como transporte publico, comercios o fabricas, el modelo puede generar avisos hablados a partir de plantillas de texto con baja latencia.
- Integracion en pipelines de Python: al cargarse como objeto de voz en phoonnx, puede invocarse desde scripts de automatizacion que generen ficheros WAV por lotes.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten una voz es-ES ligera para pruebas de concepto pueden desplegarla en local sin coste de API.
- Educacion y aprendizaje de idiomas: generacion de audio de apoyo para materiales didacticos en espanol de Espana.
- Sistemas embebidos y de bajo consumo: el tamano reducido del repositorio (~0,1 GB) y el formato ONNX facilitan su ejecucion en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (~0,1 GB) se trata de un modelo muy ligero que probablemente funciona en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de pequeno tamano, no requiere GPU de gama alta.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el reducido tamano, aunque no se confirma en la documentacion.
- Opciones de despliegue: phoonnx (Python) y el plugin ovos-tts-plugin-phoonnx para OVOS; ejecucion via ONNX Runtime.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo pertenece a la misma familia que el resto de voces Glow-TTS de Rhasspy empaquetadas por Phoonnx (por ejemplo, otras voces es-ES de la coleccion Glow-TTS), que comparten arquitectura, vocoder y formato, diferenciandose principalmente por la voz y el idioma.

| Modelo | Arquitectura | Idioma | Formato | Licencia |
|---|---|---|---|---|
| glowtts-es_es-karen_savage | Glow-TTS + HiFi-GAN | es-ES | ONNX | other (sin registrar) |
| Otras voces Glow-TTS de Phoonnx | Glow-TTS + HiFi-GAN | varios | ONNX | other |
| Modelos TTS neuronales de gran escala | no disponible | varios | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia figura como "other" y no hay licencia registrada para el modelo; es necesario consultar la release original de Rhasspy antes de cualquier uso, especialmente comercial.
- Al ser un modelo TTS y no un modelo de lenguaje, no razona ni comprende el texto: puede producir pronunciaciones incorrectas ante abreviaturas, numeros o palabras fuera del dominio de entrenamiento.
- La calidad de sintesis depende del front-end gruut y de la correcta fonemizacion; errores en la normalizacion del texto afectan directamente al audio.
- Solo soporta espanol de Espana (es-ES); no cubre otras variantes del espanol ni otros idiomas.
- No se dispone de informacion sobre sesgos de la voz ni sobre la diversidad del dataset de entrenamiento.
- El modelo esta empaquetado para phoonnx y OVOS; su uso fuera de ese ecosistema requiere manejar directamente los ficheros ONNX y el vocoder.
- No hay datos publicados de benchmarks, latencia ni calidad perceptual (MOS), por lo que la evaluacion en produccion debe hacerse mediante pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-es_es-karen_savage
- Release original de Rhasspy Larynx: https://github.com/rhasspy/larynx/releases/download/v1.0/es-es_karen_savage-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
