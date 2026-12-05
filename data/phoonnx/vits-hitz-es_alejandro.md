# Phoonnx/vits-hitz-es_alejandro

## Resumen

`Phoonnx/vits-hitz-es_alejandro` es un modelo de síntesis de voz (text-to-speech) de tipo VITS, desarrollado originalmente por el centro HiTZ (Universidad del País Vasco) y empaquetado por Phoonnx para su uso con su biblioteca de inferencia ONNX. El modelo convierte texto en castellano de España (es-ES) en audio, tomando como entrada fonemas en alfabeto IPA generados por el fonemizador AhoTTS.

El modelo resuelve el problema de la síntesis de voz en castellano con una arquitectura VITS, que combina un encoder de texto, un decoder acústico y un vocoder en un único modelo generativo entrenado de extremo a extremo. Su relevancia actual radica en que está empaquetado en formato ONNX, lo que facilita el despliegue en entornos de producción sin depender de frameworks pesados, y en su integración con el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`.

El repositorio tiene un tamaño de 0.1 GB, lo que indica un modelo compacto adecuado para inferencia en CPU o GPU modesta. La licencia Apache 2.0 permite uso comercial sin restricciones significativas. El modelo está orientado a una única voz (alejandro) y a un único idioma (es-ES).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | es-ES (castellano de España) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un encoder de texto basado en transformers, un prior variacional, un decoder acústico y un vocoder de flujo inverso en un único modelo entrenado con aprendizaje adversarial (GAN) y estimación variacional. Esta integración elimina la necesidad de pipelines separados de alineamiento y vocoder, lo que reduce la latencia y simplifica el despliegue.

El modelo upstream es `HiTZ/TTS-es_alejandro`, desarrollado por el centro HiTZ. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en TTS). La innovación destacable es el empaquetado en ONNX por parte de Phoonnx, que permite ejecutar el modelo con la biblioteca `phoonnx` y su front-end de texto `scriptconv`, que normaliza el texto y lo convierte a fonemas IPA mediante `AhoTTSPhonemizer`.

## Capacidades

- Síntesis de voz a partir de texto en castellano de España (es-ES).
- Entrada de texto en alfabeto IPA mediante el fonemizador AhoTTS.
- Generación de audio en formato WAV mediante la API `synthesize_wav`.
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Voz única predefinida: `hitz/es_alejandro-vits`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No soporta visión, audio de entrada ni modo thinking.
- Capacidades multilingües limitadas a es-ES.

## Casos de uso

- Asistentes de voz en castellano: el modelo puede integrarse en OVOS como motor TTS para responder a comandos de voz, gracias a su plugin nativo y a su formato ONNX ligero.
- Lectura de textos en aplicaciones de accesibilidad: conversión de documentos o noticias a audio para personas con discapacidad visual, con una voz natural en es-ES.
- Generación de audiolibros y pódcasts: síntesis de narraciones largas en castellano, procesando el texto por fragmentos y concatenando los WAV resultantes.
- Sistemas de atención al cliente con respuesta hablada: integración en IVR o chatbots telefónicos que necesiten sintetizar respuestas en castellano con baja latencia.
- Localización de contenido audiovisual: doblaje automático de vídeos o tutoriales al castellano generando pistas de audio sintéticas.
- Pruebas de integración en pipelines CI/CD: validación de sistemas de voz en entornos de desarrollo gracias al formato ONNX y a la instalación vía `pip install --pre phoonnx`.
- Prototipado rápido de interfaces conversacionales: uso en demos y pruebas de concepto donde se requiera una voz en es-ES sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.1 GB, lo que sugiere un modelo compacto que probablemente cabe en CPU y en GPUs de gama baja.
- GPU recomendadas: no disponible; por el tamaño del repo, es probable que funcione en GPUs consumer como GTX 1060 o superiores, pero no hay datos confirmados.
- Cabe en consumer GPU: probablemente sí, dado el tamaño de 0.1 GB, aunque no se dispone de confirmación oficial.
- Opciones de despliegue: biblioteca `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecución ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-hitz-es_alejandro | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face |
| HiTZ/TTS-es_alejandro (upstream) | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos VITS de Phoonnx | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face (colección VITS) |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparativa cuantitativa con alternativas. El modelo upstream `HiTZ/TTS-es_alejandro` es la referencia directa, y la colección VITS de Phoonnx agrupa otros modelos empaquetados de forma similar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser una voz única (alejandro), no cubre diversidad de género, edad o acento.
- Riesgo de alucinación: en TTS se traduce en pronunciaciones incorrectas o artefactos acústicos ante texto fuera de dominio o fonemas no vistos.
- Limitaciones de contexto o idioma: solo soporta es-ES; no se ha validado para otros dialectos del castellano ni para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream `HiTZ/TTS-es_alejandro`.
- Caveat para producción: el modelo depende de `scriptconv[eu]` y del fonemizador AhoTTS, lo que añade una dependencia externa al pipeline; la calidad de la síntesis depende de la correcta fonemización del texto de entrada.
- El modelo está empaquetado para `phoonnx`; no se garantiza su funcionamiento con otras bibliotecas TTS sin conversión adicional.

## Enlaces

- [Hugging Face: Phoonnx/vits-hitz-es_alejandro](https://huggingface.co/Phoonnx/vits-hitz-es_alejandro)
- [Modelo upstream: HiTZ/TTS-es_alejandro](https://huggingface.co/HiTZ/TTS-es_alejandro)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Colección VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
