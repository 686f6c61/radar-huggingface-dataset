# Phoonnx/glowtts-en-us-cmu_rxr

## Resumen

GlowTTS en-US CMU RXr es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado por Phoonnx para su uso con la libreria ONNX homonima. El modelo convierte texto en ingles estadounidense, previamente fonemizado con gruut, en un espectrograma que posteriormente se transforma en audio mediante el vocoder HiFi-GAN multi-VCTK small. Su relevancia radica en que es una pieza ligera y ejecutable en local dentro del ecosistema OVOS/Mycroft, pensada para asistentes de voz autoalojados y no para servicios en la nube.

El repositorio ocupa aproximadamente 0,1 GB y contiene pesos en formato ONNX, lo que permite inferencia en CPU sin necesidad de GPU. No se trata de un modelo de lenguaje generativo sino de un sistema acustico especializado: no razona, no genera codigo ni mantiene conversaciones, y su unica funcion es producir audio inteligible a partir de texto en `en-US`. La ficha se centra por tanto en sus caracteristicas acusticas, su pipeline de fonemizacion y su integracion en despliegues de voz.

La licencia figura como "other" y la model card advierte explicitamente de que no hay licencia registrada para este empaquetado, por lo que cualquier uso comercial requiere verificar la licencia del release upstream de Rhasspy/Larynx antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por frase, sin ventana definida) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; verificar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo acustico basado en normalizing flows que aprende una correspondencia monotona entre fonemas y frames de espectrograma mediante alineamiento dinamico, sin necesidad de un modelo de atencion autorregresivo. Esto le permite generar espectrogramas en una sola pasada y de forma paralela, lo que se traduce en baja latencia. El modelo original fue entrenado por Rhasspy dentro de Larynx v1.0 sobre el corpus de voz CMU RXr para ingles estadounidense, y este repositorio redistribuye esos pesos convertidos a ONNX.

El pipeline completo consta de dos etapas: el texto se normaliza y fonemiza con `scriptconv` usando el fonemizador gruut, se introduce en Glow-TTS para obtener el espectrograma y este se convierte en forma de onda con el vocoder HiFi-GAN multi-VCTK small, que phoonnx descarga junto con la voz. No se dispone de informacion sobre el numero exacto de horas de audio, la composicion del dataset ni si hubo ajuste fino adicional; la model card no detalla el proceso de entrenamiento mas alla de la procedencia upstream.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (`en-US`), con salida en WAV.
- Fonemizacion previa mediante gruut en alfabeto IPA, lo que mejora la pronunciacion de palabras fuera de diccionario.
- Generacion de espectrogramas en una sola pasada gracias a la naturaleza no autorregresiva de Glow-TTS.
- Conversion espectrograma-audio mediante vocoder HiFi-GAN integrado en el flujo de phoonnx.
- Integracion como plugin de TTS en OVOS/Mycroft (`ovos-tts-plugin-phoonnx`).
- Ejecucion en CPU mediante ONNX Runtime, sin requerir GPU.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni razonamiento multi-paso.
- No dispone de modo thinking ni de capacidades multilingues mas alla del ingles estadounidense.

## Casos de uso

- Asistentes de voz autoalojados: el modelo se integra en OVOS/Mycroft como modulo TTS y permite que un asistente domestico genere respuestas habladas en local, sin enviar texto a servicios externos.
- Lectura de notificaciones y alertas: en sistemas de domotica o monitorizacion, el modelo puede convertir mensajes cortos en audio para altavoces conectados, con latencia baja al ser no autorregresivo.
- Accesibilidad para personas con discapacidad visual: sintesis de texto de pantalla o documentos en ingles estadounidense en entornos de escritorio con CPU modesta.
- Pruebas y desarrollo de pipelines de voz: al ser un paquete ONNX pequeno (0,1 GB), sirve como voz de referencia para validar integraciones de TTS antes de pasar a voces mas pesadas.
- Generacion de audiolibros o contenido narrado en ingles: adecuado para textos largos procesados frase a frase, aunque sin control fino de prosodia.
- Prototipado de interfaces conversacionales: permite montar demos de voz en local sin coste de API y sin dependencia de proveedores cloud.
- Educacion y aprendizaje de pronunciacion: la salida fonemizada con gruut facilita generar ejemplos auditivos de palabras y frases en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; en GPU el modelo es muy pequeno (repositorio de 0,1 GB) y cabria en cualquier GPU con unos pocos cientos de MB de memoria.
- GPU recomendadas: no se documentan; el modelo esta pensado para ejecucion en CPU via ONNX Runtime.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna, aunque no es necesario.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles en la informacion proporcionada; la arquitectura no autorregresiva de Glow-TTS sugiere baja latencia por frase, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| GlowTTS en-US CMU RXr (este) | Glow-TTS + HiFi-GAN | en-US | no disponible | other (sin registrar) | ONNX | Hugging Face, 88 descargas |
| Piper (rhasspy) | VITS | Multiples (incl. en-US) | no disponible | MIT (segun proyecto) | ONNX | GitHub, amplia adopcion |
| Coqui TTS (XTTS) | VITS/Transformer | Multilingue | no disponible | MPL-2.0 / Coqui CPML | PyTorch | GitHub, amplia adopcion |

La comparativa se limita a proyectos de TTS local del mismo ecosistema; no se dispone de datos de rendimiento comparativo en la informacion proporcionada. Piper es el sucesor natural de Larynx en el ecosistema Rhasspy y suele preferirse por licencia mas clara y mayor catalogo de voces.

## Limitaciones y advertencias

- Licencia "other" sin registrar: la model card advierte de que no hay licencia documentada y recomienda verificar el release upstream antes de cualquier uso, especialmente comercial.
- Modelo unicamente en ingles estadounidense; no soporta otros idiomas ni cambio de voz.
- Entrada limitada a fonemas gruut en IPA; textos con caracteres no normalizables o idiomas distintos pueden producir pronunciaciones incorrectas.
- Riesgo de prosodia plana o poco natural en frases largas, comun en modelos Glow-TTS sin control prosodico adicional.
- No es un modelo generativo de texto: no alucina contenido linguistico, pero puede producir audio defectuoso ante entradas anomalas.
- Sin datos publicados de evaluacion (MOS, WER) en la informacion disponible, lo que dificulta estimar su calidad frente a alternativas.
- Dependencia de dos componentes (modelo acustico y vocoder) y de la libreria phoonnx/scriptconv, lo que anade superficie de mantenimiento.
- Repositorio con muy poca traccion (88 descargas, 0 likes) y actualizado en 2026; conviene comprobar la estabilidad del proyecto antes de adoptarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-cmu_rxr
- Release upstream de Rhasspy/Larynx: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_rxr-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
