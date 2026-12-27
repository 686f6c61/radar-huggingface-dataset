# ttsfree/mirror-openvoiceos-model-exports-vits-gl_es-sabela-hitz_center-cotovia

## Resumen

Este repositorio es un espejo no modificado del modelo de síntesis de voz `vits-gl_es-sabela-hitz_center-cotovia`, un sistema TTS en gallego (gl-ES) desarrollado por HiTZ Center (Universidad del País Vasco) y publicado originalmente en el repositorio `OpenVoiceOS-Model-Exports`. El modelo emplea la arquitectura VITS y se distribuye como un único archivo ONNX (`model.onnx`, unos 60,3 MB) listo para inferencia en navegador y en entornos ligeros. El mirro de `ttsfree` existe para asegurar que las voces sigan funcionando si el repositorio de origen se mueve, manteniendo fines los derechos con los autores originales.

La relevancia práctica de este modelo radica en que proporciona una voz gallega de calidad para entornos de agentes de voz y asistentes domésticos, integrable mediante la librería `phoonnx` de OpenVoiceOS (OVOS). El texto se convierte a fonemas mediante el sistema de pronunciación Cotovia, desarrollado por la Universidade de Santiago de Compostela, y el modelo consume directamente esos fonemas en alfabeto Cotovia. Se trata de un modelo extremadamente ligero (60 MB) orientado a despliegue en dispositivos y navegadores, no a grandes servidores.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con última actualización el 27 de diciembre de 2026, y no ofrece datos sobre benchmarks ni sobre el número de parámetros o duración del contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech, end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX estándar (no se documentan variantes cuantizadas) |
| Idiomas soportados | gallego (`gl-ES`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es VITS, un modelo generativo end-to-end de síntesis de voz que combina un encoder de texto, una red normalizing flow y un decoder-decoder basado en HiFi-GAN (o variantes) para producir audio directamente desde fonemas, sin necesidad de un modelo acústico y un vocoder separados. El modelo acepta como entrada fonemas en alfabeto Cotovia (no texto plano): es el pipeline de `scriptconv` el que normaliza el texto y aplica el fonemizador `CotoviaPhonemizer` antes de pasarlo al modelo.

El modelo original procede de `HiTZ/TTS-gl_sabela`, desarrollado por HiTZ Center, y ha sido empaquetado para la librería `phoonnx` de OpenVoiceOS Model Exports. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni hiperparámetros de entrenamiento. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.). El modelo se distribuye como archivo ONNX sin cuantización documentada.

## Capacidades

- Síntesis de voz (text-to-speech) en gallego `gl-ES`, a partir de fonemas en alfabeto Cotovia.
- Conversión de texto a fonemas mediante el fonemizador Cotovia de la Universidade de Santiago de Compostela (`CotoviaPhonemizer`).
- Integración con asistentes domésticos vía el plugin `ovos-tts-plugin-phoonnx` de OpenVoiceOS (OVOS), seleccionable en `mycroft.conf`.
- Ejecución en navegador y en entornos ligeros gracias al formato ONNX (60,3 MB).
- No se documentan capacidades de tool calling, agentes, razonamiento, visión, audio o multilingual (el modelo solo cubre gallego).

## Casos de uso

- Asistente de voz doméstico en OpenVoiceOS: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar la voz `hitz/gl_sabela-vits` en `mycroft.conf` para que un asistente doméstico hable en gallego sin enviar audio a la nube.
- Aplicaciones web de TTS en gallego: el archivo ONNX de 60 MB puede cargarse en navegador para sintetizar texto gallego sin backend, con la latencia de un modelo VITS ligero.
- Accesibilidad y lectores de pantalla: integración de síntesis gallega en aplicaciones de lectura de pantalla o interfaces accesibles sin depender de servicios externos.
- Generación de audiolibros o contenido educativo en gallego: el modelo puede sintetizar párrafos largos desde la API de `phoonnx`, manteniendo la pronunciación mediante el alfabeto Cotovia.
- Sistemas de anuncios y megafonía local en gallego: despliegue en dispositivos con pocos recursos (Raspberry Pi, altavoces inteligentes) donde no cabe un modelo TTS grande.
- Prototipado de agentes de voz en investigación: el bajo peso del ONNX permite iterar rápidamente sobre pipelines de diálogo en gallego, combinando `phoonnx` con el resto de componentes de OVOS.
- Pruebas de regresión de pipelines TTS: el refresco de voz gallega como caso de prueba en sistemas de evaluación de TTS para lenguas con pocos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información; el archivo ONNX pesa unos 60,3 MB, por lo que el modelo es muy ligero y cabe en memoria de CPU y en GPUs modestas.
- GPU recomendadas: no se documentan; por el tamaño del modelo, cualquier GPU con suficiente memoria para el archivo ONNX (e incluso CPU) es candidata.
- Cabe en GPU consumer: sí, por el tamaño del archivo (60 MB), aunque no se documentan requisitos concretos (RTX 4090, etc.).
- Opciones de despliegue: `phoonnx` (librería Python y plugin OVOS `ovos-tts-plugin-phoonnx`), ONNX Runtime, despliegue en navegador. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (son framework orientados a LLM, no a VITS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Formato | Tamaño | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (mirror de `vits-gl_es-sabela-hitz_center-cotovia`) | VITS TTS | gallego (gl-ES) | Apache-2.0 | ONNX | 60,3 MB | repo `ttsfree/mirror-openvoiceos-model-exports-vits-gl_es-sabela-hitz_center-cotovia` |
| `HiTZ/TTS-gl_sabela` (origen) | VITS TTS | gallego | Apache-2.0 | no disponible en la información | no disponible | Hugging Face (HiTZ) |
| Resto de la colección VITS de `Phoonnx` | VITS TTS | varias | no disponible | ONNX | no disponible | colección `Phoonnx/vits-6af8ea9ae9adb8b94ec31a65` |

No se dispone en la información proporcionada de datos de rendimiento ni de benchmarks para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo solo cubre gallego (`gl-ES`); no soporta castellano ni otras lenguas.
- El texto de entrada no es texto plano: debe convertirse antes a fonemas en alfabeto Cotovia mediante `scriptconv` (`scriptconv[gl]`) y su `CotoviaPhonemizer`.
- El modelo no ofrece herramientas de LLM (tool calling, agentes, razonamiento); es exclusivamente un modelo TTS.
- La licencia Apache-2.0 cubre el modelo y los exports; sin embargo, el frontend de pronunciación se ha portado desde `pycotovia/Cotovia`, que está bajo GPL-3.0-or-later, por lo que hay que revisar la compatibilidad de licencias en despliegues combinados.
- El repositorio es un mirror no modificado; los derechos y la licencia pertenecen a los autores originales. Si el repo de origen desaparece, la trazabilidad queda referenciada únicamente en la model card del mirror.
- Riesgo de alucinación no aplicable en el sentido de LLM, pero sí puede haber artefactos de pronunciación en fonemas fuera de lo visto durante el entrenamiento.
- No se documentan sesgos, idiomas compatibles con el pipeline, latencias ni calidad subjetiva de la voz; los datos de benchmarks no están disponibles.
- Uso comercial: permitido bajo Apache-2.0, pero sujeto a la revisión previa de la GPL-3.0-or-later del fonemizador Cotovia.

## Enlaces

- Hugging Face (mirror): https://huggingface.co/ttsfree/mirror-openvoiceos-model-exports-vits-gl_es-sabela-hitz_center-cotovia
- Repo de origen: https://huggingface.co/OpenVoiceOS-Model-Exports/vits-gl_es-sabela-hitz_center-cotovia
- Modelo upstream: https://huggingface.co/HiTZ/TTS-gl_sabela
- phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoónnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- TTSFree4U: https://ttsfree4u.vercel.app
- Revisión fijada de origen: `789f20add25e3b88a87476029087b27d7dee8392`
