# Phoonnx/vits-en_us-ryan-medium-espeak

## Resumen

`vits-en_us-ryan-medium-espeak` es un modelo de síntesis de voz (text-to-speech) de arquitectura VITS, empaquetado por Phoonnx para su librería ONNX de TTS. El modelo original procede del proyecto Piper de Rhasspy, concretamente de la voz `en_US/ryan/medium` del repositorio `rhasspy/piper-voices`. Phoonnx lo redistribuye en formato ONNX junto con las herramientas necesarias para ejecutarlo en Python y en el ecosistema OVOS (Open Voice OS).

El modelo resuelve el problema de convertir texto en inglés estadounidense a audio inteligible con una huella de almacenamiento reducida (el repositorio ocupa aproximadamente 0,1 GB) y sin dependencia de GPUs dedicadas. La entrada de texto no es texto plano directo, sino fonemas en alfabeto IPA generados por espeak-ng, lo que lo hace adecuado para pipelines donde ya existe una capa de fonemización.

Es relevante ahora por dos motivos: forma parte de una colección creciente de voces VITS empaquetadas para phoonnx, lo que facilita su integración en asistentes de voz open source; y porque el propio autor indica que esta versión ha sido reemplazada por una versión v2 (reentrenada sobre los modelos base de Piper 1.5), por lo que su interés práctico es principalmente histórico o de compatibilidad con despliegues existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | inglés estadounidense (`en-US`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamaño del repositorio | ~0,1 GB |
| Librería de ejecución | phoonnx (Python), phoonnx.js (navegador) |
| Autor original | Rhasspy (proyecto Piper) |
| Empaquetado por | Phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de síntesis de voz que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas de dominio temporal y espectral. El resultado es un modelo que genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado en tiempo de inferencia. La variante "medium" de Piper corresponde a un compromiso entre calidad y tamaño, pensado para ejecución en CPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original de Piper ni si hubo etapas de ajuste fino adicionales. La model card indica únicamente que el modelo upstream fue reentrenado sobre los modelos base de Piper 1.5, dando lugar a una versión v2 que reemplaza a esta. El front-end de texto lo aporta la librería `scriptconv`, que normaliza el texto y aplica el fonemizador `EspeakPhonemizer` del módulo `scriptconv_copyleft.phonemizers.mul`.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense, con salida en formato WAV.
- Fonemización mediante espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`), con entrada en alfabeto IPA.
- Ejecución en CPU mediante ONNX Runtime, sin requerir GPU.
- Integración con OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js, con entrada por espeak o Unicode.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje: es exclusivamente un modelo TTS.
- No soporta visión, audio de entrada ni modos de razonamiento extendido.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se selecciona en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx` y proporciona respuestas habladas en inglés sin depender de servicios en la nube, gracias a su ejecución en CPU y su tamaño reducido.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: al ocupar ~0,1 GB y ejecutarse sobre ONNX Runtime, puede embeberse en aplicaciones de escritorio o en contenedores ligeros para convertir mensajes de texto en audio.
- Síntesis en el navegador con phoonnx.js: la demo de TigreGotico muestra cómo generar voz en cliente sin backend, útil para interfaces web accesibles o para previsualizar voces antes de desplegarlas.
- Generación de audiolibros o contenido narrado por lotes: el modelo acepta frases en `en-US` y produce WAV, por lo que puede integrarse en scripts de procesamiento por lotes que conviertan documentos a audio.
- Pruebas de integración en pipelines de TTS: al ser un modelo pequeño y con licencia MIT, sirve como voz de referencia para validar pipelines de fonemización, normalización de texto y post-procesado de audio antes de cambiar a voces de mayor calidad.
- Prototipado de interfaces conversacionales: permite iterar rápidamente sobre flujos de diálogo en inglés con una voz funcional, sin coste de API y con control total sobre el modelo en local.
- Sustitución de voces en proyectos que ya usan Piper: al compartir el upstream `rhasspy/piper-voices/en/en_US/ryan/medium`, puede reemplazar configuraciones existentes de Piper manteniendo la misma voz y fonemización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecución en CPU mediante ONNX Runtime.
- GPU recomendadas: no se documentan; cualquier GPU compatible con ONNX Runtime podría acelerar la inferencia, pero no es un requisito.
- Cabe en GPU consumer: sí, aunque no es necesario; el modelo es de tamaño reducido (~0,1 GB de repositorio).
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Dependencia externa: espeak-ng debe estar instalado en el sistema, o bien usarse el extra `phoonnx[espeak]` que incluye el port espyak.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-en_us-ryan-medium-espeak | VITS | en-US | ONNX | MIT | Hugging Face, reemplazado por v2 |
| Phoonnx/vits-en_us-ryan-medium-espeak-v2 | VITS (base Piper 1.5) | en-US | ONNX | MIT (según upstream) | Hugging Face, versión vigente |
| rhasspy/piper-voices (en_US/ryan/medium) | VITS | en-US | ONNX (Piper) | MIT | Hugging Face, upstream original |
| Otras voces VITS de la colección Phoonnx | VITS | varios | ONNX | MIT (según upstream) | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar calidad objetiva (MOS, WER de transcripción) entre estas variantes.

## Limitaciones y advertencias

- Modelo reemplazado: la model card indica explícitamente que la versión v2 sustituye a este repositorio, por lo que no se recomienda para nuevos despliegues.
- Solo inglés estadounidense: no soporta otros idiomas ni variantes regionales del inglés.
- Dependencia de espeak-ng: sin espeak-ng instalado, el modelo no puede fonemizar correctamente; el port espyak incluido puede producir fonemas distintos y provocar errores de pronunciación en algunas palabras.
- Sin datos de sesgo: no se documentan sesgos conocidos del dataset de entrenamiento ni del hablante original.
- Riesgo de alucinación en TTS: como todo modelo generativo de audio, puede producir pronunciaciones incorrectas, entonación artificial o artefactos en textos con abreviaturas, números o palabras poco frecuentes.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del upstream original en `rhasspy/piper-voices` antes de redistribuir.
- Sin benchmarks publicados: no hay métricas objetivas de calidad (MOS, inteligibilidad) en la información disponible.
- Sin soporte de texto plano directo: requiere una capa de fonemización previa, lo que añade complejidad al pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-ryan-medium-espeak
- Versión v2 que reemplaza a este modelo: https://huggingface.co/Phoonnx/vits-en_us-ryan-medium-espeak-v2
- Upstream Piper (voz ryan/medium): https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/ryan/medium
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
