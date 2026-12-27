# ttsfree/mirror-openvoiceos-model-exports-vits-gl_es-brais-hitz_center-cotovia

## Resumen

`ttsfree/mirror-openvoiceos-model-exports-vits-gl_es-brais-hitz_center-cotovia` es un espejo sin modificaciones del repositorio `OpenVoiceOS-Model-Exports/vits-gl_es-brais-hitz_center-cotovia`, mantenido por el autor `ttsfree` para que las voces que consume TTSFree4U sigan operativas si el repositorio de origen se mueve. No es un modelo original: el espejo añade cero desarrollo propio y conserva todos los derechos de los autores originales.

El modelo subyacente es una voz de síntesis de habla en gallego (`gl-ES`) entrenada por HiTZ Center (Universidad del País Vasco) con la arquitectura VITS. Deriva de `HiTZ/TTS-gl_brais` y se ha exportado a ONNX para su uso con la biblioteca `phoonnx`, con el sistema de pronunciación Cotovia (Universidade de Santiago de Compostela) como frontal fonemizador. El único artefacto ÉD은 un `model.onnx` de 60.333.923 bytes (aproximadamente 60 MB).

Su relevancia es acotada pero practica: proporciona TTS en gallego ejecutable en navegador y en entornos embebidos (OVOS/Mycroft) con una licencia permisiva Apache-2.0, sin depender de servicios en la nube. No hay datos de rendimiento, idiomas adicionales ni parámetros de inferencia publicados en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible (peso ONNX de 60.333.923 bytes; el número de parámetros no se declara) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; entrada de texto por fonemas, sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible; se distribuye un único artefacto ONNX sin variantes cuantizadas |
| Idiomas soportados | `gl-ES` (gallego); campo `language` del repo de origen: `gl` |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

El modelo es una implementación de VITS, una arquitectura de síntesis de voz extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial durante el entrenamiento. La entrada del modelo no es texto plano, sino fonemas codificados en el alfabeto Cotovia, generados por `CotoviaPhonemizer` (paquete `scriptconv_copyleft.phonemizers.gl`, instalado con el extra `scriptconv[gl]`). La salida es forma de onda de audio, consumida por `phoonnx` y por el plugin `ovos-tts-plugin-phoonnx`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la duración total de audio, ni si se aplicaron técnicas de RLHF, DPO o post-procesado. El repo de origen apunta a `HiTZ/TTS-gl_brais` como modelo upstream, pero los detalles de entrenamiento no están en la información proporcionada. Las revisiones del origen están fijadas en `84c6d0a122f30cd881d7037494ca9e363beca439` y el archivo se verifica por SHA-256 contra el original (`3bacbd045acd61cea1fde0c88828a321f93e16b6fd83af445e5cdaa954bb9dcc`).

## Capacidades

- Síntesis de voz en gallego (`gl-ES`) a partir de texto normalizado y fonemizado con el sistema Cotovia.
- Conversión texto a voz (TTS) de extremo a extremo con la biblioteca `phoonnx`.
- Integración con OpenVoiceOS (OVOS) mediante el plugin `ovos-tts-plugin-phoonnx`, seleccionable en `mycroft.conf`.
- Ejecución en navegador y en entornos embebidos gracias a la exportación ONNX.
- No dispone de tool calling, function calling, razonamiento multi-paso, visión, audio de entrada ni capacidades multilingües más allá del gallego.
- No dispone de modo de pensamiento ni de generación de texto; es un modelo exclusivamente TTS.

## Casos de uso

- Asistentes de voz locales en gallego: integrar la voz `hitz/gl_brais-vits` en un asistente OVOS/Mycroft mediante `ovos-tts-plugin-phoonnx` para responder por voz sin enviar texto a servicios en la nube.
- Lectura de notificaciones y avisos en aplicaciones web en gallego: usar el `model.onnx` en el navegador para locutar mensajes de interfaz o alertas con baja latencia y sin dependencias externas.
- Síntesis de voz para aplicaciones de accesibilidad en gallego: leer en voz alta contenidos de pantalla o documentos para usuarios con discapacidad visual para los que las voces en castellano no son aceptables.
- Generación de audiolibros y contenidos educativos en gallego: convertir textos largos en audio por lotes con `phoonnx`, dado que el modelo no requiere GPU y se ejecuta localmente.
- Prototipado de interfaces conversacionales en gallego: validar flujos de diálogo con una voz local antes de invertir en modelos de mayor tamaño o servicios comerciales.
- Sistema de megafonía o avisos en entornos con hardware limitado: al ser un ONNX de unos 60 MB, cabe en dispositivos sin GPU dedicada y se puede desplegar en Raspberry Pi o similares mediante `phoonnx`.
- Investigación en TTS para lenguas minoritarias: usar el modelo como línea base o punto de comparación en experimentos de síntesis de voz en gallego con la arquitectura VITS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto ONNX ocupa aproximadamente 60 MB; se infiere un uso de memoria del orden de cientos de megabytes, pero no hay medidas publicadas.
- GPU recomendadas: no disponible. El modelo no declara requisitos de GPU y está pensado para ejecución en CPU y navegador.
- GPU de consumo: cabe previsiblemente en cualquier GPU consumer, e incluso sin GPU, al ser un ONNX de 60 MB; no hay datos de latencia para confirmarlo.
- Opciones de despliegue: `phoonnx` (Python y plugin OVOS `ovos-tts-plugin-phoonnx`); ejecución directa de ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ttsfree/mirror-openvoiceos-model-exports-vits-gl_es-brais-hitz_center-cotovia` | VITS (ONNX) | gl-ES | Apache-2.0 | Hugging Face (espejo) |
| `HiTZ/TTS-gl_brais` | VITS (upstream) | gl-ES | Apache-2.0 | Hugging Face |
| `OpenVoiceOS-Model-Exports/vits-gl_es-brais-hitz_center-cotovia` | VITS (ONNX) | gl-ES | Apache-2.0 | Hugging Face (origen) |

No se han identificado en la información proporcionada otros modelos TTS comparables en gallego con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Es un espejo sin modificaciones: cualquier actualización o corrección debe venir del repositorio de origen `OpenVoiceOS-Model-Exports/vits-gl_es-brais-hitz_center-cotovia`; el espejo podría quedar desactualizado.
- El frontal de pronunciación `pycotovia/Cotovia` se distribuye bajo GPL-3.0-or-later, mientras que el modelo y los exports son Apache-2.0. Ese componente GPL-3.0 puede condicionar el uso comercial si se incluye en un producto distribuido; conviene revisar la compatibilidad de licencias.
- Solo soporta gallego (`gl-ES`); no hay capacidades multilingües declaradas.
- No hay datos de benchmarks, latencia ni evaluaciones subjetivas de calidad de voz (MOS) en la información disponible.
- Riesgo de alucinación y sesgos: no hay evaluación publicada; en TTS el riesgo se manifiesta como prosodia incorrecta o pronunciación errónea de palabras fuera del dominio de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por parte de terceros.
- No se garantiza soporte de tool calling, agentes ni razonamiento: es un modelo exclusivamente de síntesis de voz.

## Enlaces

- [Hugging Face: ttsfree/mirror-openvoiceos-model-exports-vits-gl_es-brais-hitz_center-cotovia](https://huggingface.co/ttsfree/mirror-openvoiceos-model-exports-vits-gl_es-brais-hitz_center-cotovia)
- [Repositorio de origen: OpenVoiceOS-Model-Exports/vits-gl_es-brais-hitz_center-cotovia](https://huggingface.co/OpenVoiceOS-Model-Exports/vits-gl_es-brais-hitz_center-cotovia)
- [Modelo upstream: HiTZ/TTS-gl_brais](https://huggingface.co/HiTZ/TTS-gl_brais)
- [phoonnx (biblioteca ONNX TTS)](https://github.com/TigreGotico/phoonnx)
- [scriptconv (normalización y fonemizadores)](https://github.com/TigreGotico/scriptconv)
- [Colección VITS para phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
- [TTSFree4U](https://ttsfree4u.vercel.app)
