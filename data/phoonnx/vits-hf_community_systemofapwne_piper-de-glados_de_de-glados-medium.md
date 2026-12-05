# Phoonnx/vits-hf_community_systemofapwne_piper-de-glados_de_DE-glados-medium

## Resumen

El modelo `vits-hf_community_systemofapwne_piper-de-glados_de_DE-glados-medium` es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el usuario systemofapwne y empaquetado por Phoonnx para su librería ONNX homónima. Concretamente, se trata de una voz en alemán (de-DE) derivada del proyecto Piper, que reproduce el timbre de GLaDOS, el personaje de la saga de videojuegos Portal. El modelo se distribuye en formato ONNX y está pensado para su uso mediante la librería phoonnx, que gestiona la carga, la fonemización y la síntesis.

La relevancia de este modelo reside en su naturaleza ligera (el repositorio ocupa aproximadamente 0,1 GB) y en su integración con el ecosistema OVOS (Open Voice OS), lo que permite incorporarlo como plugin de TTS en asistentes de voz. Al estar empaquetado para phoonnx, el modelo abstrae la complejidad de la inferencia ONNX y ofrece una API en Python para generar audio WAV a partir de texto. La licencia MIT facilita su uso comercial y su modificación.

No obstante, la información pública disponible es limitada: no se especifican el número de parámetros, la longitud de contexto (concepto poco aplicable a TTS), los datos de entrenamiento ni los resultados de benchmarks. La model card se centra en el uso práctico y en las dependencias necesarias (espeak-ng, scriptconv) más que en los detalles técnicos del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX, presumiblemente FP32/FP16) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python y OVOS) |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. El modelo genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado, lo que simplifica el pipeline de inferencia. En este caso, la entrada de texto se convierte a fonemas mediante espeak-ng (o su port espyak) y se procesa con la librería scriptconv antes de alimentar el modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en TTS). La model card indica que el modelo original proviene de `systemofapwne/piper-de-glados/de/de_DE/glados/medium`, lo que sugiere que fue entrenado con el pipeline de Piper, probablemente sobre un corpus de voz en alemán con el timbre de GLaDOS. No se documentan innovaciones técnicas adicionales más allá del empaquetado para phoonnx.

## Capacidades

- Síntesis de voz en alemán (de-DE) a partir de texto escrito.
- Generación de audio en formato WAV mediante la API de phoonnx.
- Conversión de texto a fonemas IPA mediante espeak-ng o espyak.
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecución en Python mediante `TTSModelManager` y el objeto `voice`.
- Soporte de inferencia ONNX, lo que permite despliegue en CPU y GPU sin dependencias de frameworks de deep learning pesados.
- No se documentan capacidades de clonación de voz, control de emociones, multilingüismo ni tool calling (no aplicable a TTS).

## Casos de uso

- Asistentes de voz en OVOS: el modelo se integra como plugin de TTS en Open Voice OS, permitiendo que un asistente doméstico responda en alemán con la voz de GLaDOS. Es adecuado por su licencia MIT y su bajo peso (0,1 GB), que facilita el despliegue en dispositivos de recursos limitados.
- Síntesis de voz para aplicaciones de escritorio en Python: mediante la API de phoonnx, un desarrollador puede generar archivos WAV a partir de texto en alemán sin necesidad de gestionar directamente el modelo ONNX ni la fonemización.
- Prototipado de interfaces conversacionales: al ser un modelo ligero y de código abierto, sirve para validar flujos de TTS en alemán antes de invertir en modelos comerciales o de mayor tamaño.
- Generación de audio para videojuegos o mods: la voz de GLaDOS es un recurso atractivo para proyectos fan o educativos que necesiten una voz sintética característica en alemán, siempre que se respete la licencia MIT.
- Accesibilidad: conversión de texto a voz para lectores de pantalla o aplicaciones de asistencia en alemán, con la ventaja de un modelo pequeño que puede ejecutarse localmente sin conexión.
- Pruebas de integración en pipelines de CI/CD: el modelo puede cargarse en tests automatizados para verificar que la síntesis de voz funciona correctamente en un entorno controlado, gracias a su API sencilla y a su formato ONNX.
- Investigación en TTS: como ejemplo de empaquetado de un modelo VITS para phoonnx, puede servir para estudiar la integración de fonemizadores (espeak-ng vs espyak) y el impacto en la calidad de la síntesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Dado el tamaño del repositorio (0,1 GB), es probable que el modelo quepa en menos de 1 GB de memoria, pero no se confirma.
- GPU recomendadas: no disponible. Al ser un modelo ONNX ligero, probablemente funcione en CPU y en GPUs de consumo como GTX 1060 o superiores, pero no hay datos oficiales.
- ¿Cabe en GPU de consumo? Muy probablemente sí, dado el tamaño del repositorio, pero no se dispone de confirmación oficial.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, y phoonnx.js para navegador (según la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Tamaño | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-hf_community_systemofapwne_piper-de-glados_de_DE-glados-medium | VITS | de-DE | MIT | ONNX | 0,1 GB | Hugging Face (Phoonnx) |
| Piper voces estándar (p. ej. de_DE-thorsten-medium) | VITS | de-DE | MIT | ONNX | ~0,1 GB | Hugging Face (rhasspy/piper-voices) |
| Coqui TTS (modelos VITS multilingües) | VITS / otros | Multilingüe | MPL 2.0 / otras | Checkpoint PyTorch | Variable | GitHub / Hugging Face |
| MMS-TTS (Meta) | VITS | 1100+ idiomas | CC-BY-NC 4.0 | PyTorch | Variable | Hugging Face |

La comparativa se basa en características generales de modelos TTS de la misma familia (VITS) y tamaño similar. No se dispone de datos de rendimiento (MOS, latencia) para el modelo objeto de esta ficha, por lo que no se puede establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser una voz sintética basada en un personaje de ficción, puede no representar una voz humana realista.
- Riesgo de alucinación: en TTS, el equivalente es la pronunciación incorrecta de palabras, especialmente si se usa espyak en lugar de espeak-ng (la model card advierte que algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras).
- Limitaciones de contexto o idioma: el modelo solo soporta alemán (de-DE). No se ha entrenado para otros idiomas ni para cambios de voz.
- Restricciones de licencia: la licencia es MIT, lo que permite uso comercial y modificación, pero se recomienda revisar los términos del modelo upstream (`systemofapwne/piper-de-glados`) por si hubiera condiciones adicionales.
- Caveats para producción: depende de espeak-ng o espyak para la fonemización; sin ellos, el modelo no funciona. La calidad de la síntesis puede variar según la elección del fonemizador. No se dispone de información sobre latencia, throughput ni estabilidad en entornos de alta concurrencia.
- El modelo está empaquetado para phoonnx; no se garantiza su uso con otras librerías sin conversión adicional.

## Enlaces

- [Hugging Face: Phoonnx/vits-hf_community_systemofapwne_piper-de-glados_de_DE-glados-medium](https://huggingface.co/Phoonnx/vits-hf_community_systemofapwne_piper-de-glados_de_DE-glados-medium)
- [Modelo upstream: systemofapwne/piper-de-glados/de/de_DE/glados/medium](https://huggingface.co/systemofapwne/piper-de-glados/tree/main/de/de_DE/glados/medium)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [phoonnx.js](https://github.com/TigreGotico/phoonnx.js)
- [Demo de phoonnx.js](https://tigregotico.pt/demo)
- [Colección VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
