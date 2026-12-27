# ttsfree/mirror-openvoiceos-model-exports-vits-gl_es-celtia-hitz_center-cotovia

## Resumen

`ttsfree/mirror-openvoiceos-model-exports-vits-gl_es-celtia-hitz_center-cotovia` es un espejo no modificado de un modelo de síntesis de voz (text-to-speech) en gallego, exportado a ONNX para su ejecución en navegador y en el asistente OpenVoiceOS. El modelo original es `OpenVoiceOS-Model-Exports/vits-gl_es-celtia-hitz_center-cotovia`, a su vez derivado de `HiTZ/TTS-gl_celtia` del centro HiTZ (Universidad del País Vasco), con el sistema de pronunciación Cotovia de la Universidade de Santiago de Compostela.

Técnicamente se trata de una red VITS (Variational Inference with adversarial learning for end-to-end TTS), un modelo end-to-end que convierte fonemas en forma de onda de audio sin necesidad de un vocoder separado. El paquete incluye un único fichero `model.onnx` de 60 333 923 bytes (aproximadamente 57,5 MiB), lo que permite inferencia ligera en CPU y en entornos web.

Su relevancia es acotada pero práctica: cubre una lengua de recursos limitados como el gallego con una voz de calidad de producción, bajo licencia Apache-2.0, y sirve como respaldo si el repositorio original deja de estar disponible. El repositorio espejo no aporta cambios ni licencia adicional; todos los derechos permanecen en los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS, inferencia sobre ONNX) |
| Parametros totales | no disponible (peso ONNX de 60 333 923 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantizacion | no disponible; se distribuye un único `model.onnx` (presumiblemente fp32) |
| Idiomas soportados | gallego (`gl`, variante `gl-ES`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, SHA-256 `b72696ea5f0386d15d0de2ade19de900b7138f8847f8fb0e8ecfec643d1cc3df`) |

## Arquitectura y entrenamiento

VITS combina un codificador de texto, un prior variacional y un decodificador generativo que produce audio directamente, entrenado de forma adversarial junto con un discriminador. La entrada de texto no es grafémica: el modelo consume fonemas generados por el fonemizador Cotovia (`CotoviaPhonemizer` de `scriptconv_copyleft.phonemizers.gl`, portado de pycotovia/Cotovia, GPL-3.0-or-later) y el alfabeto cotovia. El paquete `phoonnx` actúa como runtime (Python y plugin `ovos-tts-plugin-phoonnx`) y `scriptconv` realiza la normalización de texto.

No hay información disponible sobre el volumen de datos de entrenamiento, la composición del corpus, el uso de RLHF o DPO (no aplicables a un modelo TTS de este tipo) ni sobre innovaciones adicionales. Se conoce el linaje: `HiTZ/TTS-gl_celtia` como origen, exportación a ONNX por OpenVoiceOS Model Exports y espejo por ttsfree. La revisión fijada del origen es `d3aea5544e4187a153b0e94a6d25f67255b2b5e8`.

## Capacidades

- Síntesis de voz completa (texto a audio WAV) en gallego `gl-ES` a partir de fonemas Cotovia.
- Normalización de texto y conversión a fonemas mediante `scriptconv` (extra `scriptconv[gl]`).
- Integración como plugin de TTS en OpenVoiceOS (`ovos-tts-plugin-phoonnx`), con selección de voz mediante `mycroft.conf`.
- Ejecución en navegador y en CPU gracias al formato ONNX.
- Voces: `hitz/gl_celtia-vits`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni generación de texto; es exclusivamente un modelo TTS.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Atención al cliente en gallego: el modelo permite responder con voz a usuarios gallegohablantes en un canal telefónico o web, usando la voz `gl_celtia-vits` y el runtime `phoonnx`; el coste de inferencia es bajo al tratarse de un ONNX de ~58 MiB ejecutable en CPU.
- Asistentes de código abierto en el hogar: como plugin de OpenVoiceOS (`ovos-tts-plugin-phoonnx`), proporciona lectura de respuestas y avisos en gallego dentro de un asistente local, configurable en `mycroft.conf`.
- Lectura de contenidos digitales: convertirse en el motor de TTS de un lector de noticias o de un lector de pantalla para artículos en gallego, con normalización previa de números y abreviaturas mediante `scriptconv`.
- Síntesis en el navegador sin backend: al cargar `model.onnx` con un runtime ONNX en cliente, se pueden generar las locuciones en el propio navegador, evitando enviar texto a servidores externos y reduciendo latencia de red.
- Accesibilidad y educación: narración de materiales didácticos en gallego, incluidos ejercicios interactivos, aprovechando que la licencia Apache-2.0 permite redistribución en productos educativos.
- Sistemas de megafonía o avisos automáticos: generación de avisos de transporte, aulas o comercios locales en gallego a partir de plantillas de texto, gracias al reducido tamaño del modelo y a su capacidad de ejecutarse en hardware modesto.
- Respaldo de disponibilidad: si el repositorio original (`OpenVoiceOS-Model-Exports/...`) deja de publicarse, este espejo con SHA-256 verificado permite reproducir exactamente la misma voz, manteniendo el servicio operativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria estimada para inferencia: no disponible en la documentación; con un peso ONNX de ~57,5 MiB (60 333 923 bytes) más buffers de runtime, se espera una huella reducida (probablemente por debajo de 0,5 GB en RAM), aunque no se confirma.
- GPU recomendadas: no disponible; el formato ONNX permite ejecución en CPU, lo que hace innecesaria una GPU para el caso de uso previsto.
- ¿Cabe en GPU de consumo? Sí en principio para cualquier GPU con soporte ONNX Runtime, dado el tamaño del fichero; no se detallan modelos concretos.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OpenVoiceOS y, en general, cualquier runtime de ONNX Runtime; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS VITS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (espejo VITS gl_es) | VITS, ONNX | no disponible (~58 MiB de pesos) | no aplica | gallego `gl-ES` | Apache-2.0 | Hugging Face (espejo) |
| `HiTZ/TTS-gl_celtia` (origen) | VITS | no disponible | no aplica | gallego | Apache-2.0 | Hugging Face |
| `OpenVoiceOS-Model-Exports/vits-gl_es-celtia-hitz_center-cotovia` | VITS, ONNX | no disponible (~58 MiB) | no aplica | gallego | Apache-2.0 | Hugging Face |
| Otros VITS empaquetados para `phoonnx` | VITS, ONNX | no disponible | no aplica | según modelo | variable | colección Phoennx en Hugging Face |

Los tres primeros comparten arquitectura, pesos e idioma; la diferencia es el rol del repositorio (origen, exportación y espejo). No se dispone de comparativas numéricas con alternativas de TTS neuronal en gallego.

## Limitaciones y advertencias

- Sesgos: no hay información sobre sesgos fonéticos, vocales o prosódicos del corpus de entrenamiento.
- Riesgo de alucinación: aplicable en el sentido de pronosticar fonemas o prosodia incorrectos; el modelo depende del fonemizador Cotovia y de la normalización de `scriptconv`, por lo que errores en la normalización se reflejarán en el audio.
- Limitación de idioma: solo gallego; no se declaran capacidades multilingües.
- Dependencia de licencias: el peso del modelo y la exportación son Apache-2.0, pero el frontend de pronunciación procede de pycotovia/Cotovia bajo GPL-3.0-or-later; integrarlo en productos propietarios requiere revisar la compatibilidad de esa dependencia.
- Es un espejo sin modificaciones: no añade cambios, correcciones ni licencia nueva; los derechos permanecen en los autores originales.
- El repositorio no tiene descargas ni likes y está creado en diciembre de 2026; la superficie de mantenimiento es mínima.
- No hay benchmarks ni mediciones de latencia publicadas; cualquier afirmación de rendimiento debe validarse con pruebas propias.
- Al ser un modelo VITS, no soporta control fino de estilo o emoción, ni clonación de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ttsfree/mirror-openvoiceos-model-exports-vits-gl_es-celtia-hitz_center-cotovia
- Repositorio original (exportación OpenVoiceOS): https://huggingface.co/OpenVoiceOS-Model-Exports/vits-gl_es-celtia-hitz_center-cotovia
- Modelo upstream HiTZ: https://huggingface.co/HiTZ/TTS-gl_celtia
- Runtime phoonnx: https://github.com/TigreGotico/phoonnx
- Biblioteca de conversión de texto scriptconv: https://github.com/TigreGotico/scriptconv
- Colección de modelos VITS para phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Servicio TTSFree4U: https://ttsfree4u.vercel.app
