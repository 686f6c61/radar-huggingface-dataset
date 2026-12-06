# Phoonnx/vits-en_us-joe-medium-espeak

## Resumen

vits-en_us-joe-medium-espeak es un modelo de síntesis de voz (text-to-speech) de arquitectura VITS, empaquetado por Phoonnx para su librería ONNX de TTS. El modelo original procede de Rhasspy, concretamente de la voz `en_US/joe/medium` del repositorio piper-voices, y se distribuye como un artefacto ONNX listo para inferencia en Python y en el ecosistema OVOS. Su función es convertir texto en inglés estadounidense en audio inteligible a partir de fonemas IPA generados por espeak-ng.

Se trata de un modelo compacto (el repositorio ocupa aproximadamente 0,1 GB) orientado a síntesis local, sin dependencia de servicios en la nube, lo que lo hace adecuado para asistentes de voz embebidos, domótica y aplicaciones de escritorio. La entrada no es texto crudo, sino fonemas espeak en alfabeto IPA, de modo que el front-end de texto (normalización y fonemización) corre a cargo de la librería scriptconv.

Es relevante ahora por su integración con el stack phoonnx/OVOS y por su licencia MIT, que facilita el uso comercial. No obstante, el propio autor advierte de que este repositorio ha sido reemplazado por una versión reentrenada sobre los modelos base de Piper 1.5 (`vits-en_us-joe-medium-espeak-v2`), por lo que se recomienda evaluar esa variante para nuevos despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no generativo de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | inglés estadounidense (`en-US`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Upstream | rhasspy/piper-voices/en/en_US/joe/medium |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema end-to-end de síntesis de voz que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado conjuntamente. VITS produce audio de forma directa a partir de la representación fonética, sin necesidad de un vocoder separado en tiempo de inferencia, lo que reduce la latencia y simplifica el despliegue.

El entrenamiento original corresponde a Rhasspy sobre el corpus de voces Piper, en la variante `en_US/joe/medium`. Según la model card, el autor upstream reentrenó esta voz sobre los modelos base de Piper 1.5, dando lugar a la versión v2 que sustituye a este repositorio. No se detallan en la información disponible el número de tokens, la composición del dataset ni si hubo etapas de RLHF o ajuste fino adicional. La innovación práctica del empaquetado Phoonnx es la exposición del modelo como artefacto ONNX consumible desde Python y OVOS, con fonemización delegada a scriptconv mediante espeak-ng.

## Capacidades

- Síntesis de voz en inglés estadounidense a partir de fonemas espeak en IPA.
- Generación de audio WAV mediante `voice.synthesize_wav(text, wav_file)` en Python.
- Integración con OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución local en CPU o GPU mediante ONNX Runtime (según el entorno de phoonnx).
- Fonemización asistida por espeak-ng o por el port espyak incluido en el extra `phoonnx[espeak]`.
- Ejecución en navegador mediante phoonnx.js con entrada espeak o Unicode.
- No soporta tool calling, agentes, razonamiento multi-paso ni visión: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se selecciona en `mycroft.conf` con la voz `piper/en_US-joe-medium` y sintetiza respuestas del asistente sin salir del dispositivo, lo que preserva la privacidad y evita latencia de red.
- Domótica y altavoces inteligentes: al ser un modelo de ~0,1 GB y ejecutable sobre ONNX, cabe en dispositivos de borde (Raspberry Pi, mini-PC) para anuncios de estado, alarmas y confirmaciones de comandos.
- Lectura de notificaciones y correos: integrado en scripts Python que convierten texto normalizado a fonemas espeak y generan WAV para reproducción o envío por mensajería.
- Accesibilidad: narración de contenido textual para personas con discapacidad visual en aplicaciones de escritorio, con voz consistente y baja huella de recursos.
- Pruebas y desarrollo de pipelines TTS: sirve como voz de referencia para validar integraciones con phoonnx y scriptconv antes de migrar a voces de mayor calidad o a la versión v2.
- Síntesis en el navegador: mediante phoonnx.js y la demo de tigregotico.pt, permite prototipar interfaces web con voz sin backend dedicado.
- Generación de audiolibros o podcasts de bajo coste: para contenido en inglés y con requisitos de naturalidad moderados, el modelo ofrece una opción ligera y con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (~0,1 GB) se espera un consumo de memoria modesto, apto para CPU.
- GPU recomendadas: no se especifican; al ser ONNX, puede ejecutarse en CPU y en GPU compatibles con ONNX Runtime (por ejemplo, RTX 4090, A100) sin requisitos publicados.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido del artefacto, aunque no hay cifras oficiales.
- Opciones de despliegue: phoonnx (Python), plugin OVOS `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-en_us-joe-medium-espeak | VITS (ONNX) | en-US | fonemas espeak IPA | MIT | Hugging Face (Phoonnx) |
| vits-en_us-joe-medium-espeak-v2 | VITS (ONNX) | en-US | fonemas espeak IPA | MIT (según upstream) | Hugging Face (Phoonnx) |
| rhasspy/piper-voices en_US/joe/medium | VITS | en-US | fonemas espeak IPA | MIT | Hugging Face (Rhasspy) |

La versión v2 es la sucesora directa y sustituye a este repositorio según la model card; el modelo original de Rhasspy es la fuente upstream. No se dispone de datos de benchmarks para comparar rendimiento objetivo entre ellas.

## Limitaciones y advertencias

- Repositorio reemplazado: el autor indica que la versión v2 sustituye a este modelo; su uso en producción debería reconsiderarse.
- Solo inglés estadounidense: no soporta otros idiomas ni variantes regionales.
- Entrada fonética: requiere fonemización previa con espeak-ng; sin él, el port espyak puede pronunciar mal algunas palabras.
- Riesgo de pronunciación incorrecta en palabras fuera del dominio de entrenamiento, siglas y nombres propios.
- No es un modelo generativo de texto: no razona, no responde preguntas ni ejecuta herramientas.
- Sesgos: no se documentan sesgos específicos, pero la voz está entrenada sobre un hablante concreto y puede no representar diversidad de acentos.
- Licencia MIT declarada por el upstream, lo que permite uso comercial; conviene verificar la trazabilidad de la licencia en el repositorio de Rhasspy antes de redistribuir.
- Sin benchmarks publicados: no hay métricas objetivas de naturalidad (MOS) ni de inteligibilidad disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-joe-medium-espeak
- Versión sucesora v2: https://huggingface.co/Phoonnx/vits-en_us-joe-medium-espeak-v2
- Upstream Rhasspy piper-voices (en_US/joe/medium): https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/joe/medium
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
