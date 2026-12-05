# Phoonnx/vits-de_de-thorsten-medium-espeak

## Resumen

vits-de_de-thorsten-medium-espeak es un modelo de síntesis de voz (text-to-speech) de la familia VITS, empaquetado por Phoonnx para su librería ONNX de TTS. El modelo original procede de Rhasspy, concretamente de la voz `de_DE/thorsten/medium` del repositorio piper-voices, y se ha reempaquetado para su uso con la librería phoonnx, que permite ejecutar la inferencia tanto en Python como dentro del ecosistema OVOS.

La arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) combina un codificador de texto, un prior variacional y un decodificador generativo con discriminadores adversariales, lo que permite generar audio de forma end-to-end a partir de fonemas. En este caso, la entrada de texto se convierte a fonemas mediante espeak-ng (alfabeto IPA), y el modelo está especializado en alemán de Alemania (de-DE).

El modelo tiene un tamaño de repositorio de 0,1 GB y está pensado para síntesis de voz ligera y desplegable en entornos con recursos limitados. Es relevante para desarrolladores que necesitan un motor TTS alemán de código abierto, con licencia MIT y formato ONNX, fácilmente integrable en asistentes de voz y aplicaciones locales. Cabe señalar que el autor indica que este repositorio ha sido sustituido por una versión reentrenada (`vits-de_de-thorsten-medium-espeak-v2`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con aprendizaje adversarial) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantización | no disponible (pesos ONNX) |
| Idiomas soportados | alemán (de-DE) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema de síntesis de voz end-to-end que integra un codificador de texto basado en fonemas, un prior variacional condicionado por texto y un decodificador generativo (normalmente basado en flujos y un decoder tipo HiFi-GAN) entrenado con pérdidas adversariales y de reconstrucción. La entrada de texto se procesa mediante espeak-ng para obtener fonemas en alfabeto IPA, que son la representación de entrada del modelo.

El modelo original fue desarrollado por Rhasspy como parte de piper-voices, en la variante `de_DE/thorsten/medium`, y posteriormente reempaquetado por Phoonnx para su librería ONNX. Según la model card, el autor upstream reentrenó esta voz sobre los modelos base de Piper 1.5, dando lugar a la versión v2 que sustituye a este repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO, ya que no se detalla en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en alemán (de-DE), con salida en formato WAV.
- Conversión de texto a fonemas IPA mediante espeak-ng (a través de la librería scriptconv).
- Ejecución de inferencia en Python mediante phoonnx y en el ecosistema OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (es un modelo TTS, no un LLM).
- No dispone de capacidades multimodales más allá del audio generado (no visión, no audio de entrada).
- Capacidad multilingüe limitada al alemán.

## Casos de uso

- Asistentes de voz locales en alemán: el modelo puede integrarse en OVOS mediante el plugin `ovos-tts-plugin-phoonnx` para convertir respuestas textuales en audio, gracias a su formato ONNX ligero y su licencia MIT.
- Lectura de textos y notificaciones en aplicaciones de escritorio: se puede usar phoonnx en Python para sintetizar frases en alemán y guardarlas como WAV, por ejemplo para alertas o accesibilidad.
- Sistemas de navegación o domótica con salida por voz: al ser un modelo pequeño (0,1 GB) y ejecutable en local, es adecuado para dispositivos con recursos limitados que necesiten anuncios hablados en alemán.
- Generación de audiolibros o contenido narrado de forma automatizada: el modelo permite sintetizar grandes volúmenes de texto en alemán por lotes, con la limitación de que la calidad es la de una voz "medium" de Piper.
- Pruebas y prototipado de pipelines TTS: sirve como voz de referencia para validar integraciones con phoonnx, scriptconv y OVOS antes de pasar a voces de mayor calidad.
- Aplicaciones web con TTS en el navegador: mediante phoonnx.js se puede ejecutar la síntesis en el cliente sin servidor, útil para demos o herramientas interactivas en alemán.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo ONNX de 0,1 GB, es previsible que quepa en memoria de CPU y en GPUs de gama baja, pero no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repositorio (0,1 GB) es plausible que funcione en CPU, pero no se especifica.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y phoonnx.js para navegador. Requiere espeak-ng instalado (o el extra `phoonnx[espeak]` con espyak).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamaño | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-de_de-thorsten-medium-espeak (este modelo) | VITS | de-DE | 0,1 GB | MIT | ONNX | Hugging Face (Phoonnx) |
| vits-de_de-thorsten-medium-espeak-v2 | VITS | de-DE | no disponible | MIT (según upstream) | ONNX | Hugging Face (Phoonnx) |
| rhasspy/piper-voices de_DE/thorsten/medium | VITS (Piper) | de-DE | no disponible | MIT | no disponible | Hugging Face (Rhasspy) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio ha sido sustituido por `Phoonnx/vits-de_de-thorsten-medium-espeak-v2`, según indica el propio autor; se recomienda usar la versión v2 para nuevos proyectos.
- El modelo solo soporta alemán (de-DE); no es multilingüe.
- La calidad de la voz es "medium" (voz Thorsten de Piper), inferior a modelos TTS de mayor tamaño o más recientes.
- La fonemización depende de espeak-ng; si se usa espyak en su lugar, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- No se dispone de información sobre sesgos, riesgo de alucinación (en TTS, errores de pronunciación o entonación) ni evaluación de calidad objetiva.
- Licencia MIT según la model card upstream, lo que permite uso comercial, pero se recomienda verificar la licencia del repositorio original de Rhasspy.
- No se especifican requisitos de hardware ni latencias, por lo que el rendimiento en producción debe validarse empíricamente.
- Al ser un modelo TTS, no debe evaluarse con métricas de LLM (MMLU, HumanEval, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-de_de-thorsten-medium-espeak
- Versión v2: https://huggingface.co/Phoonnx/vits-de_de-thorsten-medium-espeak-v2
- Upstream (Rhasspy piper-voices): https://huggingface.co/rhasspy/piper-voices/tree/main/de/de_DE/thorsten/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo de phoonnx.js: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
