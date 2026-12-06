# Phoonnx/glowtts-en_us-cmu_clb

## Resumen

GlowTTS-en_us-cmu_clb es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, originalmente desarrollado por Rhasspy dentro del proyecto Larynx y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo convierte texto en ingles estadounidense, representado como fonemas IPA mediante el fonemizador gruut, en un espectrograma que posteriormente es convertido en audio por el vocoder hifigan-multi-vctk-small.

Se trata de un modelo acustico pequeno (el repositorio completo ocupa aproximadamente 0,1 GB) orientado a sintesis de voz en tiempo real y a entornos con recursos limitados, como asistentes de voz embebidos. Su integracion principal es el ecosistema OVOS (Open Voice OS), donde se distribuye a traves del plugin ovos-tts-plugin-phoonnx.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje generativo ni compite en tareas de razonamiento, sino un componente especializado de un pipeline TTS. Su interes radica en la portabilidad del formato ONNX, la disponibilidad de un vocoder ligero y la integracion con una cadena de procesamiento de texto completa (normalizacion, conversion de script y fonemizacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de texto por frase, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (no se registra licencia concreta; consultar el release upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | aproximadamente 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo acustico generativo basado en normalizing flows que modela directamente la distribucion del espectrograma mel condicionada al texto, sin necesidad de alineamiento externo ni de un modelo autoregresivo de duracion. La alineacion entre fonemas y frames se resuelve mediante busqueda monotona (monotonic alignment search) durante el entrenamiento, lo que permite una sintesis rapida y determinista en inferencia. El modelo genera un espectrograma que se entrega al vocoder HiFi-GAN (variante multi-vctk-small) para producir la forma de onda final.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, el numero de pasos ni si se aplicaron tecnicas de RLHF o ajuste fino posteriores. El modelo original procede de la release v1.0 de Larynx de Rhasspy, orientada a voces de calidad media para asistentes de voz. La innovacion practica de este empaquetado es la conversion a ONNX y la integracion con la cadena de texto de phoonnx y scriptconv, que incluye normalizacion de texto y fonemizacion mediante GruutPhonemizer.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en formato WAV.
- Generacion de espectrogramas mel condicionados a fonemas IPA, convertidos a audio por el vocoder HiFi-GAN.
- Normalizacion y conversion de texto de entrada mediante scriptconv antes de la fonemizacion.
- Fonemizacion con gruut (extra scriptconv[gruut]) para transformar texto plano en fonemas.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx y seleccion de voz en mycroft.conf.
- Ejecucion en Python a traves de TTSModelManager, con carga y fusion de voces por defecto.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- Capacidad multilingue limitada a en-US.

## Casos de uso

- Asistentes de voz embebidos en OVOS: el modelo se selecciona como modulo TTS en mycroft.conf y sintetiza respuestas del asistente en ingles con latencia baja gracias al formato ONNX y al vocoder ligero.
- Lectura de notificaciones y alertas en dispositivos domoticos: frases cortas en en-US pueden sintetizarse en el propio dispositivo sin depender de servicios en la nube, lo que reduce la exposicion de datos.
- Generacion de avisos pregrabados para sistemas de megafonia o interfaces de voz: el pipeline texto a WAV permite producir ficheros de audio de forma reproducible y por lotes.
- Prototipado de interfaces conversacionales: al integrarse con scriptconv y gruut, permite experimentar con normalizacion de texto y fonemizacion sin montar un stack TTS completo desde cero.
- Pruebas de regresion en pipelines de voz: el caracter determinista de Glow-TTS y la salida WAV facilitan la comparacion automatizada de resultados entre versiones del modelo o del vocoder.
- Educacion e investigacion en sintesis de voz: sirve como referencia de un modelo acustico de flujo normalizador con alineamiento monotono, util para comparar con enfoques autoregresivos o de difusion.
- Despliegue en entornos con recursos limitados: el tamano reducido del repositorio (aproximadamente 0,1 GB) y la inferencia ONNX permiten ejecutarlo en dispositivos de bajas prestaciones donde otros modelos TTS no caben.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (aproximadamente 0,1 GB) se espera un consumo de memoria muy bajo, compatible con CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- GPU de consumo: previsiblemente cabe en cualquier GPU de consumo e incluso en dispositivos embebidos, aunque no se aportan cifras oficiales.
- Opciones de despliegue: phoonnx (Python) y el plugin ovos-tts-plugin-phoonnx para OVOS; el formato ONNX permite su uso con ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlowTTS-en_us-cmu_clb (este modelo) | Glow-TTS + HiFi-GAN | en-US | ONNX | other (no registrada) | Hugging Face, via phoonnx |
| Otras voces Larynx de Rhasspy | Glow-TTS + vocoder | varias (en-US, entre otras) | tarball original, empaquetados ONNX en la coleccion Phoonnx | segun release upstream | GitHub de Larynx y coleccion Phoonnx |
| Piper (sucesor de Larynx) | VITS | multiples | ONNX | MIT (segun proyecto) | GitHub de Piper |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingue.
- La licencia figura como "other" y la model card indica que no se registra licencia concreta: es imprescindible revisar el release upstream de Larynx antes de cualquier uso comercial.
- No se han publicado benchmarks ni metricas de calidad (MOS, inteligibilidad) en la informacion disponible.
- Al ser un modelo acustico pequeno orientado a asistentes, la naturalidad y expresividad de la voz es limitada en comparacion con sistemas TTS neuronales de mayor tamano.
- Requiere un front-end de texto especifico (scriptconv con gruut) y el vocoder hifigan-multi-vctk-small; un uso incorrecto del pipeline produce audio defectuoso.
- Riesgo de errores en la normalizacion de texto (numeros, abreviaturas, simbolos) que afectan a la pronunciacion.
- No dispone de control de prosodia avanzado ni de emociones; la salida es determinista para una misma entrada.
- El numero de descargas (83) y de likes (0) es bajo, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-cmu_clb
- Release upstream de Larynx: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_clb-glow_tts.tar.gz
- Vocoder: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
