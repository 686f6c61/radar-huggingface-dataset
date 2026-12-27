# ttsfree/mirror-openvoiceos-model-exports-glowtts-be_by-common-graphemes

## Resumen

Este repositorio no es un modelo lingüístico, sino un espejo de solo lectura de los ficheros de ejecución de un modelo de síntesis de voz (TTS) en bielorruso: `glowtts-be_by-common-graphemes`, exportado a ONNX para la biblioteca phoonnx. El modelo original es un Glow-TTS entrenado por el proyecto Coqui TTS sobre datos de voz de Mozilla Common Voice en la variante `be-BY`, y empaquetado por OpenVoiceOS Model Exports.

El autor del espejo, `ttsfree`, mantiene una copia sin modificar de los binarios (un único `model.onnx` de 114.792.344 bytes, verificado por SHA-256 contra la revisión original fijada `c084affda398a4d9c61bf00fe7f0402abcdcbef6`) para que las voces que consume la aplicación TTSFree4U sigan funcionando si el repositorio de origen se mueve o desaparece.

Su relevancia es acotada: sirve para despliegues de TTS bielorruso en navegador o en entornos embebidos que requieran un único fichero ONNX sin dependencia de PyTorch, pero no aporta pesos nuevos, entrenamiento propio ni licencia adicional. El repo ocupa unos 0,1 GB y lleva la licencia CC BY-SA 4.0 heredada del origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acústico normalizing flow de Coqui TTS) acoplado a vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (distribución en ONNX; no se documentan variantes) |
| Idiomas soportados | bielorruso (`be-BY`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (`model.onnx`, 114.792.344 bytes) |

## Arquitectura y entrenamiento

Glow-TTS es un modelo acústico basado en flows normalizantes que genera un espectrograma mel a partir de caracteres, mediante un encoder Transformer y bloques de flow invertibles con alineamiento monotónico (monotonic alignment search). El espectrograma resultante se convierte en audio mediante el vocoder HiFi-GAN referenciado en la model card del origen, `Phoonnx/hifigan-be_by-common`, que phoonnx descarga junto a la voz.

El entrenamiento procede del proyecto Coqui TTS, en concreto del paquete `tts_models--be--common-voice--glow-tts.zip` de la versión 0.16.6, entrenado sobre datos de habla de Mozilla Common Voice en bielorruso. El front-end de texto no usa fonemas: el modelo consume grafemas directamente (de ahí el sufijo `common-graphemes`), normalizados por la biblioteca `scriptconv` de TigreGotico.

No hay información sobre número de tokens o horas de audio de entrenamiento, composición del dataset ni uso de RLHF o DPO. La exportación a ONNX es de OpenVoiceOS Model Exports y este repositorio es un espejo literal con los SHA-256 verificados.

## Capacidades

- Síntesis de voz en bielorruso a partir de texto escrito en grafemas.
- Generación de espectrogramas mel mediante Glow-TTS y conversión a audio con vocoder HiFi-GAN.
- Ejecución vía ONNX Runtime sin necesidad de PyTorch.
- Integración con phoonnx (Python) y con el plugin de OVOS `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador (la model card indica que son ficheros "browser-ready").
- No dispone de tool calling, razonamiento multi-step, agentes ni capacidades multimodales.

## Casos de uso

- **Asistentes de voz en OVOS**: configurando `ovos-tts-plugin-phoonnx` en `mycroft.conf` con la voz `coqui-be-common-voice-glow-tts` se obtiene síntesis en bielorruso para un asistente doméstico.
- **Aplicaciones web offline de TTS**: al ser un único `model.onnx` de ~114 MB y formato ONNX, se puede servir desde un CDN y ejecutar con ONNX Runtime Web sin backend Python.
- **Lectura de accesibilidad en bielorruso**: convertir texto de artículos, avisos o menús en audio para usuarios con discapacidad visual mediante la API de phoonnx (`voice.synthesize_wav`).
- **Pipelines de doblaje o locución automatizada**: generar narración en bielorruso para vídeos, audiolibros o contenidos educativos en entornos sin GPU.
- **Prototipado multilingüe en dispositivos embebidos**: para asistentes con poca memoria, el modelo y el vocoder pueden cargarse en CPU y desplegarse en Raspberry Pi u ordenadores de placa reducida.
- **Respaldo de voces ante repositorios huérfanos**: el propio repositorio cumple el caso de uso de servir de mirror reproducible (SHA-256 fijado) para aplicaciones que dependen de esta voz, evitando roturas si el origen cambia de licencia o se borra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay MOS, UTMOS, RTF ni métricas objetivas en la model card ni en el repositorio del espejo.

## Requisitos de hardware

- **VRAM**: no disponible de forma oficial. Por el tamaño del fichero (114 MB en ONNX FP32, aproximadamente 29 M de parámetros si todos fueran FP32) puede ejecutarse en CPU sin GPU dedicada.
- **GPU recomendadas**: ninguna en particular; cabe en cualquier GPU consumer y en placas integradas con soporte ONNX (NVIDIA Consumer, AMD ROCm, Apple Silicon vía CoreML/ONNX Runtime).
- **Consumer GPU**: sí, cabe en GPUs RTX 20/30/40, Apple M1 y superiores y en Raspberry Pi 4 con margen.
- **Opciones de despliegue**: phoonnx (`pip install --pre phoonnx`), ONNX Runtime Python/Node/Web, `ovos-tts-plugin-phoonnx`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- **Latencia y throughput**: no disponibles. No se han publicado mediciones RTF ni tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glowtts-be_by-common-graphemes (este mirror) | Glow-TTS + HiFi-GAN, ONNX | bielorruso | no disponible (~29 M estimados por tamaño) | CC-BY-SA-4.0 | Hugging Face (mirror + origen) |
| `OpenVoiceOS-Model-Exports/glowtts-multilingual` (colección Phoennx/Glow-TTS) | Glow-TTS, ONNX | varies | no disponible | CC-BY-SA-4.0 | Hugging Face (colección Glow-TTS) |
| `Phoonnx/hifigan-be_by-common` | HiFi-GAN, ONNX | bielorruso (vocoder) | no disponible | no disponible en el proyecto | Hugging Face |
| Voces TTS multilingües de Coqui (coqui-ai/TTS) | Glow-TTS/Tacotron/VITS | varios | según modelo | Coqui Public Model License / CC-BY-SA según modelo | GitHub releases |

No hay datos de rendimiento comparativo publicados para estos modelos en la información disponible.

## Limitaciones y advertencias

- **Idioma único**: solo se ha entrenado para bielorruso `be-BY`; el texto en otros idiomas produce resultados degenerados.
- **Calidad limitada por el dataset**: Common Voice tiene hablantes de geoestructura variada y audio ruidoso; es habitual que Glow-TTS entrenado sobre CV presente prosodia plana y artefactos en frases largas.
- **Exige el vocoder externo**: sin `Phoonnx/hifigan-be_by-common` este modelo solo produce espectrogramas, no audio.
- **Licencia share-alike**: CC-BY-SA-4.0 obliga a atribución y a publicar derivados con la misma licencia; puede ser incompatible con usos comerciales cerrados.
- **Espejo sin soporte**: el autor del espejo, `ttsfree`, no mantiene el modelo ni garantiza disponibilidad futura del vocoder; cualquier incidencia debe dirigirse al origen o al proyecto phoonnx.
- **Sin métricas de calidad**: no hay MOS, evaluación de naturalidad ni pruebas de robustez, lo que complica validar el modelo en producción.
- **Riesgos de alucinación en TTS**: como todo TTS, puede pronunciar incorrectamente palabras fuera del vocabulario del corpus o producir artefactos audibles; no hay garantía de inteligibilidad para nombres propios y siglas.
- **Sin ficha de sesgos**: no se documentan sesgos demográficos ni de género vocal, aunque Common Voice está sesgado hacia hablantes con acceso tecnológico.

## Enlaces

- Repositorio del espejo: https://huggingface.co/ttsfree/mirror-openvoiceos-model-exports-glowtts-be_by-common-graphemes
- Repositorio original: https://huggingface.co/OpenVoiceOS-Model-Exports/glowtts-be_by-common-graphemes
- Paquete original de Coqui TTS: https://github.com/coqui-ai/TTS/releases/download/v0.16.6/tts_models--be--common-voice--glow-tts.zip
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección Glow-TTS en Hugging Face: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN: https://huggingface.co/Phoonnx/hifigan-be_by-common
- Aplicación que consume el espejo: https://ttsfree4u.vercel.app
