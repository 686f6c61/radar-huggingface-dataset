# Phoonnx/vits-pl_pl-gosia-medium-espeak

## Resumen

vits-pl_pl-gosia-medium-espeak es un modelo de síntesis de voz (text-to-speech) de arquitectura VITS, empaquetado por Phoonnx para su librería ONNX de TTS. La voz original, gosia-medium, procede del proyecto Piper Voices de Rhasspy, un conjunto de voces neuronales ligeras pensadas para ejecutarse en hardware modesto. Phoonnx se limita a convertir los pesos originales al formato ONNX y a integrarlos en su ecosistema de inferencia, por lo que el modelo no introduce cambios en la arquitectura ni en los datos de entrenamiento.

El modelo sintetiza voz en polaco (pl-PL) a partir de fonemas espeak en alfabeto IPA, lo que lo hace dependiente de espeak-ng o de su port espyak para el front-end fonético. Su tamaño de repositorio es de 0,1 GB, coherente con las voces VITS de gama media de Piper, diseñadas para despliegue en tiempo real en CPU. Es relevante para proyectos de asistentes de voz en polaco que necesiten una voz femenina ligera y de licencia MIT.

Conviene señalar que el propio autor indica que este repositorio ha sido sustituido por una versión v2, reentrenada sobre los modelos base de Piper 1.5. La ficha describe, por tanto, un modelo con valor histórico o de compatibilidad, no la versión recomendada para nuevos despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | polaco (pl-PL) |
| Licencia | MIT |
| Formato de pesos | ONNX (empaquetado para la librería phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional condicionado por alineamiento monotónico, un decodificador generativo adversario y un discriminador multiperiodo. El resultado es un modelo que genera波形 de audio directamente desde fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue. La voz gosia-medium pertenece a la gama "medium" de Piper, que equilibra calidad y tamaño para inferencia en CPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de RLHF o DPO. La model card indica que la voz original fue reentrenada por el proyecto upstream sobre los modelos base de Piper 1.5, pero no detalla el proceso. El front-end textual delega en scriptconv, que normaliza el texto y lo convierte a fonemas espeak en IPA mediante EspeakPhonemizer.

## Capacidades

- Síntesis de voz en polaco (pl-PL) a partir de texto escrito.
- Generación de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Entrada basada en fonemas espeak en alfabeto IPA, lo que permite control fonético fino si se proporcionan fonemas directamente.
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador a través de phoonnx.js, con demo en vivo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en polaco para OVOS: el modelo se selecciona en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx` y proporciona respuestas habladas en tiempo real en un asistente doméstico, gracias a su tamaño reducido y su inferencia en CPU.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: la API de phoonnx permite sintetizar frases cortas a un archivo WAV que se reproduce inmediatamente, con latencia baja adecuada para avisos interactivos.
- Accesibilidad para personas con discapacidad visual: conversión de texto de pantalla a voz en polaco en aplicaciones de lectura, usando la voz femenina gosia-medium como alternativa ligera que no requiere GPU.
- Generación de audiolibros o pódcasts de bajo coste: síntesis por lotes de textos largos divididos en frases, aprovechando que el modelo no necesita contexto entre frases y puede ejecutarse en paralelo en CPU.
- Pruebas de integración continua de pipelines TTS: al ser un modelo ONNX pequeño (0,1 GB), se puede incluir en tests automatizados para validar el front-end fonético y la integración con scriptconv sin depender de servicios externos.
- Prototipado de interfaces conversacionales en polaco: desarrolladores que necesiten una voz de referencia rápida para maquetas de IVR o chatbots de voz pueden desplegarlo con `pip install --pre phoonnx` y espeak-ng en minutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es probable que quepa en memoria RAM de sistema sin GPU, pero no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible; el modelo está diseñado para inferencia en CPU según el enfoque de Piper.
- ¿Cabe en GPU de consumo? No se dispone de datos específicos, pero por tamaño es plausible en cualquier GPU con al menos 1 GB de memoria; no confirmado por el autor.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin OVOS `ovos-tts-plugin-phoonnx`; requiere espeak-ng instalado en el sistema o el extra `phoonnx[espeak]` con espyak.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-pl_pl-gosia-medium-espeak | VITS | pl-PL | MIT | ONNX | Obsoleto, sustituido por v2 |
| Phoonnx/vits-pl_pl-gosia-medium-espeak-v2 | VITS | pl-PL | MIT (upstream) | ONNX | Reentrenado sobre Piper 1.5, reemplaza a este |
| rhasspy/piper-voices pl_PL/gosia/medium | VITS | pl-PL | MIT | Piper (ONNX) | Fuente original upstream |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Modelo obsoleto: el autor indica explícitamente que este repositorio ha sido sustituido por `Phoonnx/vits-pl_pl-gosia-medium-espeak-v2`; no se recomienda para nuevos proyectos.
- Dependencia de espeak-ng: sin espeak-ng instalado, la fonemización puede ser incorrecta; el port espyak produce fonemas distintos que pueden provocar errores de pronunciación en algunas palabras.
- Solo polaco: no soporta otros idiomas ni cambio de voz; la voz es femenina (gosia) y no hay variantes masculinas en este repositorio.
- Riesgo de alucinación acústica: como todo modelo TTS, puede generar artefactos o pronunciaciones incorrectas en palabras desconocidas, siglas o nombres propios.
- Sin datos de sesgos: no se ha publicado información sobre sesgos de género, acento o prosodia en la model card.
- Licencia MIT declarada por el upstream, pero conviene verificar los términos de rhasspy/piper-voices para uso comercial, ya que la model card original es la fuente de la licencia.
- Sin soporte de contextos largos ni de marcas de prosodia avanzadas más allá de los fonemas IPA.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-pl_pl-gosia-medium-espeak
- Versión v2 que reemplaza a este modelo: https://huggingface.co/Phoonnx/vits-pl_pl-gosia-medium-espeak-v2
- Upstream Piper Voices (pl_PL/gosia/medium): https://huggingface.co/rhasspy/piper-voices/tree/main/pl/pl_PL/gosia/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
