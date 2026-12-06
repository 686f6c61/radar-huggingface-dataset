# Phoonnx/vits-es_es-mls_9972-low

## Resumen

vits-es_es-mls_9972-low es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, derivado del voice pack original de Rhasspy Piper para espanol de Espana (`es_ES/mls_9972/low`). Lo publica el usuario Phoonnx como empaquetado listo para su libreria ONNX de TTS llamada phoonnx, que actua como runtime y gestor de voces en Python y en el ecosistema OVOS (OpenVoiceOS). El modelo no se entrena desde cero aqui: es una redistribucion en formato ONNX de un checkpoint Piper ya existente.

El problema que resuelve es practico: ofrecer una voz en castellano de baja latencia y tamano reducido (repo de 0,1 GB) que se pueda ejecutar en local, sin dependencias de servicios en la nube, integrada en un pipeline de sintesis con fonemizacion mediante espeak-ng. La variante "low" indica la configuracion de menor calidad y menor coste computacional de la familia Piper, pensada para dispositivos embebidos, asistentes de voz y aplicaciones en tiempo real.

Es relevante para desarrolladores que construyen asistentes conversacionales o sistemas de accesibilidad en castellano y necesitan una voz libre (licencia MIT) que corra en CPU. Al estar empaquetado para phoonnx, se integra con el plugin `ovos-tts-plugin-phoonnx` y con la cadena de normalizacion de texto de scriptconv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech, extremo a extremo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos ya en ONNX, variante "low") |
| Idiomas soportados | espanol de Espana (es-ES) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz extremo a extremo que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento. Genera waveform directamente a partir de fonemas, sin necesidad de un vocoder separado en inferencia. La variante "low" de Piper corresponde a una configuracion reducida en numero de canales y capas, lo que baja el coste computacional a cambio de menor fidelidad acustica.

Los detalles de entrenamiento (numero de horas de audio, composicion del dataset MLS, regimen de entrenamiento) no estan disponibles en la informacion proporcionada. El identificador `mls_9972` sugiere que el checkpoint original de Rhasspy se entreno sobre el corpus Multilingual Libre Speech (MLS) para espanol, pero no se confirma en la model card. El empaquetado para phoonnx no modifica los pesos: solo los convierte y distribuye en ONNX con la metadata necesaria para el runtime.

## Capacidades

- Sintesis de voz a partir de texto en castellano de Espana, con salida en WAV.
- Fonemizacion mediante espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`).
- Normalizacion y conversion de texto de entrada mediante la libreria scriptconv.
- Ejecucion en CPU mediante runtime ONNX, sin GPU obligatoria.
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`) configurable desde `mycroft.conf`.
- Uso en navegador mediante phoonnx.js con entrada espeak o Unicode (demo en tigregotico.pt/demo).
- No soporta clonacion de voz, control emocional, vision, audio de entrada ni tool calling: es exclusivamente TTS.

## Casos de uso

- Asistentes de voz locales: integrar la voz en OVOS o en un asistente propio para responder en castellano sin enviar texto a la nube, gracias a la licencia MIT y al runtime ONNX en CPU.
- Accesibilidad: leer en voz alta contenido web, notificaciones o documentos para usuarios con discapacidad visual, con un modelo de 0,1 GB que cabe en dispositivos de bajos recursos.
- Sistemas embebidos y Raspberry Pi: la variante "low" y el formato ONNX permiten sintesis en tiempo real en hardware sin GPU, adecuado para altavoces inteligentes y kioscos.
- Generacion de audiolibros o podcasts de bajo coste: sintetizar grandes volumenes de texto por lotes con una voz consistente en es-ES.
- Pruebas y prototipado de pipelines de voz: usar la voz como baseline barato antes de migrar a modelos de mayor calidad, comparando latencia y naturalidad.
- Aplicaciones web con TTS en el cliente: mediante phoonnx.js se puede sintetizar en el navegador sin backend, util para lectores de pantalla o tutoriales interactivos.
- Avisos y locuciones dinamicas: generar mensajes de voz personalizados en sistemas de transporte, comercio o telefonia con latencia baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU el modelo es tan pequeno (repo de 0,1 GB) que cabe en cualquier GPU con al menos 1 GB de memoria, aunque el runtime ONNX de phoonnx esta pensado para CPU.
- GPU recomendadas: no necesarias; cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo pero no aporta ventaja significativa frente a CPU para esta variante "low".
- GPU de consumo: cabe en cualquier GPU consumer, e incluso en iGPU y en Raspberry Pi.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, phoonnx.js en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput: no disponibles en la informacion proporcionada; la variante "low" esta disenada para inferencia rapida en CPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-es_es-mls_9972-low (este) | VITS low | es-ES | MIT | ONNX | Empaquetado para phoonnx, 0,1 GB |
| Piper es_ES mls_9972 medium/high (Rhasspy) | VITS medium/high | es-ES | MIT | ONNX | Mayor calidad, mayor coste; upstream del anterior |
| Coqui TTS (modelos VITS es) | VITS | multi | MPL-2.0 / otras | PyTorch, ONNX | Ecosistema mas amplio, mayor peso |
| Kokoro / otros TTS neuronales | varias | multi | variable | ONNX/PyTorch | Calidad superior, requisitos mayores |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad acustica limitada por la variante "low": puede sonar mas roboticamente y con menos naturalidad que las variantes medium o high del mismo voice pack.
- Dependencia de espeak-ng: si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, segun advierte la propia model card.
- Solo soporta espanol de Espana; no hay cobertura para otros idiomas ni variantes regionales.
- Sin control de prosodia, emocion, velocidad ni estilo mas alla de lo que permita el runtime.
- Riesgo de errores de pronunciacion en nombres propios, siglas y neologismos por la fonemizacion basada en reglas.
- Licencia MIT declarada por el upstream (rhasspy/piper-voices); conviene verificar la procedencia del corpus MLS antes de uso comercial a gran escala.
- No se documentan sesgos especificos, pero al derivar de un corpus de habla (MLS) puede reflejar sesgos de acento y genero del dataset original.
- El repo tiene muy pocas descargas (89) y cero likes: ecosistema pequeno, menor soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-es_es-mls_9972-low
- Upstream Piper voices: https://huggingface.co/rhasspy/piper-voices/tree/main/es/es_ES/mls_9972/low
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
