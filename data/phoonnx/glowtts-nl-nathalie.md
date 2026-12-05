# Phoonnx/glowtts-nl-nathalie

## Resumen

glowtts-nl-nathalie es un modelo de sintesis de voz (text-to-speech) en neerlandes empaquetado en formato ONNX por Phoonnx para su libreria de inferencia TTS homonima. El modelo original es un Glow-TTS entrenado por Rhasspy dentro del proyecto Larynx, una familia de voces TTS de codigo abierto orientadas a asistentes de voz offline. Phoonnx se limita a convertir los pesos originales a ONNX y a integrarlos en su ecosistema de plugins, de modo que puedan ejecutarse en Python y en el asistente OVOS sin dependencias de PyTorch en tiempo de inferencia.

La arquitectura es Glow-TTS, un modelo de sintesis basado en normalizing flows que genera espectrogramas de mel a partir de fonemas, acoplado a un vocoder HiFi-GAN (variante multi-VCTK-small) que transforma el espectrograma en audio. La entrada de texto no es texto plano: el modelo consume fonemas IPA generados por el fonemizador gruut, por lo que el pipeline requiere un front-end de normalizacion y fonemizacion previo (scriptconv con el extra de gruut).

Es relevante para desarrolladores que necesitan una voz neerlandesa ligera, offline y ejecutable en CPU dentro de asistentes de voz o sistemas embebidos. El repo pesa aproximadamente 0,1 GB y no requiere GPU para inferencia, lo que lo hace adecuado para despliegues de bajo consumo. La licencia no esta registrada en el repo, lo que constituye una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow) + vocoder HiFi-GAN multi-VCTK-small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo no documenta variantes cuantizadas) |
| Idiomas soportados | neerlandes (nl) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repo | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que modela la distribucion conjunta de fonemas y espectrogramas mel mediante transformaciones invertibles. A diferencia de los modelos autorregresivos tipo Tacotron, Glow-TTS realiza alineamiento monotono mediante busqueda de ruta maxima (monotonic alignment search) durante el entrenamiento, lo que permite sintesis paralela y por tanto inferencia mas rapida. El modelo produce un espectrograma mel que posteriormente se convierte en forma de onda mediante el vocoder HiFi-GAN multi-VCTK-small, un generador adversarial entrenado sobre el corpus multi-hablante VCTK.

El entrenamiento original corresponde al proyecto Larynx de Rhasspy, que publico la voz `nl_nathalie` como parte de su release v1.0. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o ajuste fino preferencial (no aplicables habitualmente en TTS). La innovacion tecnica relevante en este empaquetado es la conversion a ONNX y la integracion con el front-end scriptconv/gruut, que normaliza el texto y lo convierte a fonemas IPA antes de la sintesis.

## Capacidades

- Sintesis de voz en neerlandes a partir de texto, con salida en formato WAV.
- Generacion de espectrogramas mel mediante Glow-TTS y conversion a audio con HiFi-GAN.
- Fonemizacion de entrada mediante gruut (alfabeto IPA), integrada en el pipeline de scriptconv.
- Ejecucion en CPU sin necesidad de GPU, gracias al formato ONNX.
- Integracion como plugin de OVOS (`ovos-tts-plugin-phoonnx`) para asistentes de voz.
- Seleccion de voz mediante identificador (`larynx/nl-nathalie-glow_tts`) en la configuracion de Mycroft/OVOS.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz offline en neerlandes: el modelo se integra como plugin de OVOS y permite respuestas habladas sin conexion a internet, adecuado para dispositivos con recursos limitados por su tamano de 0,1 GB y ejecucion en CPU.
- Lectura de notificaciones y alertas en sistemas embebidos: al no requerir GPU, puede desplegarse en Raspberry Pi u otros SBC para leer mensajes del sistema en neerlandes.
- Accesibilidad para personas con discapacidad visual: sintesis de texto a voz en neerlandes para lectores de pantalla o aplicaciones de lectura de documentos.
- Generacion de audiolibros o contenido narrado en neerlandes: sintesis por frases con salida WAV que puede posprocesarse y concatenarse en pipelines de produccion de audio.
- Pruebas de integracion continua para pipelines TTS: al ser un modelo ONNX ligero, sirve como voz de referencia en tests automatizados de sistemas de sintesis sin depender de servicios en la nube.
- Prototipado de interfaces conversacionales en neerlandes: permite validar flujos de dialogo con voz real antes de invertir en voces comerciales o modelos de mayor calidad.
- Sistemas de megafonia o anuncios automatizados en entornos controlados: sintesis de frases fijas o plantillas en neerlandes con latencia baja en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU el modelo es lo suficientemente pequeno (repo de 0,1 GB) como para caber en cualquier GPU consumer con al menos 1-2 GB de memoria libre, aunque no se documentan cifras exactas.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime. Cualquier GPU NVIDIA o integrada compatible con ONNX Runtime serviria para acelerar la inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, dado el tamano reducido del modelo.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft, y ONNX Runtime de forma directa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| glowtts-nl-nathalie (este modelo) | Glow-TTS + HiFi-GAN | nl | no aplica | other (sin registrar) | ONNX | Hugging Face, 124 descargas |
| Otras voces Larynx (Rhasspy) | Glow-TTS + HiFi-GAN | multiples | no aplica | segun release upstream | tar.gz / ONNX | GitHub Rhasspy |
| Piper (Rhasspy) | VITS | multiples | no aplica | MIT (segun proyecto) | ONNX | GitHub, Hugging Face |
| Coqui TTS (voces nl) | Tacotron2 / VITS | nl y otros | no aplica | MPL-2.0 / otras | PyTorch | GitHub, Hugging Face |

La comparacion con Piper es la mas directa: Piper es el sucesor practico de Larynx dentro del ecosistema Rhasspy, usa VITS en lugar de Glow-TTS y suele ofrecer mejor calidad con tamano similar. Coqui TTS ofrece mayor variedad de arquitecturas y voces, pero con mayor peso de dependencias (PyTorch). No se dispone de datos de benchmarks objetivos para comparar calidad de audio entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia sin registrar: la model card indica explicitamente que no hay licencia registrada y recomienda consultar el release upstream antes de usar el modelo. No se garantiza el uso comercial.
- Idioma unico: solo soporta neerlandes; el texto en otros idiomas producira fonemizacion incorrecta o fallos.
- Dependencia del front-end: requiere gruut y scriptconv para la fonemizacion; sin ellos el modelo no puede procesar texto plano directamente.
- Calidad de voz: al ser un modelo Glow-TTS de la generacion Larynx v1.0, la naturalidad y prosodia son inferiores a las de modelos TTS neuronales modernos (VITS, difusion, LLM-based TTS).
- Riesgo de alucinacion acustica: como todo modelo generativo de audio, puede producir artefactos, pronunciaciones erroneas o inestabilidad en frases largas o con caracteres especiales.
- Sin soporte de control de estilo, emocion ni velocidad mas alla de lo que permita el pipeline externo.
- Documentacion escasa: no se publican parametros, datos de entrenamiento ni benchmarks, lo que dificulta la evaluacion rigurosa.
- Fecha de creacion del repo (2026) posterior a la informacion disponible del modelo original; verificar que los pesos corresponden realmente al release v1.0 de Larynx.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-nl-nathalie
- Release upstream de Larynx (voz nl_nathalie): https://github.com/rhasspy/larynx/releases/download/v1.0/nl_nathalie-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK-small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
