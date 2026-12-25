# Phoonnx/pipertts_pt-PT_voice4

## Resumen

`Phoonnx/pipertts_pt-PT_voice4` es un modelo de síntesis de voz (text-to-speech) para portugués europeo desarrollado por TigreGotico Lda y publicado bajo el identificador de Phoonnx en Hugging Face. Implementa la arquitectura Piper VITS exportada a ONNX, lo que permite inferencia en CPU sin necesidad de GPU, y produce audio mono a 22050 Hz con una única voz sintética.

El modelo resuelve la generación de voz en portugués de Portugal a partir de texto plano, usando fonemas IPA generados con espeak-ng a través de piper-phonemize. Su relevancia práctica radica en que es un modelo ligero (repositorio de 0,1 GB) orientado a despliegue en entornos con recursos limitados, y en que mantiene la puntuación de cláusula (`, . ! ? : ;`) durante la síntesis en versiones recientes de phoonnx (1.96.1a1 y posteriores).

Fue entrenado sobre el conjunto de datos `TigreGotico/tuga-tts-train-synthetic-voice4`, compuesto por 1349 clips sintéticos de una sola voz. La licencia CC BY-NC 4.0 restringe el uso comercial, lo que condiciona su aplicabilidad en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Piper), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (exportación ONNX para CPU) |
| Idiomas soportados | portugués (pt, portugués europeo) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | ONNX (`tuga-tts-train-synthetic-voice4.onnx` y `.onnx.json`) |

Datos adicionales de la model card: frecuencia de muestreo de 22050 Hz, 1 altavoz, entrada de texto en fonemas espeak (alfabeto IPA), puntuación de cláusula soportada (`, . ! ? : ;`), código de entrenamiento Piper con sello de versión 1.0.0, fonemizador espeak-ng mediante piper-phonemize (versión no registrada), modelo base no registrado, checkpoint de entrenamiento no incluido en el repositorio.

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) en la implementación Piper, exportada a ONNX para ejecución en CPU. La entrada es texto convertido a fonemas IPA mediante espeak-ng a través de piper-phonemize, con soporte de puntuación de cláusula. La salida es audio mono a 22050 Hz. El repositorio no incluye checkpoint de entrenamiento ni registra modelo base.

El entrenamiento se realizó por TigreGotico Lda sobre el dataset `TigreGotico/tuga-tts-train-synthetic-voice4`, compuesto por 1349 clips sintéticos de una sola voz. No se documenta número de tokens, composición detallada del dataset, ni uso de RLHF o DPO, algo esperable en un modelo TTS basado en VITS.

## Capacidades

- Síntesis de voz (text-to-speech) en portugués europeo a partir de texto plano.
- Producción de audio mono a 22050 Hz con una única voz sintética.
- Fonemización mediante espeak-ng en alfabeto IPA.
- Soporte de puntuación de cláusula (`, . ! ? : ;`) en versiones de phoonnx 1.96.1a1 y posteriores.
- Inferencia en CPU mediante ONNX, sin requerir GPU.
- Integración con la librería phoonnx mediante `TTSVoice.load`, o ejecución directa con onnxruntime.
- Preprocesado opcional con text2spoken (normalización de números, fechas, horas, dinero, unidades y abreviaturas) y bifonia (diacríticos para vocales abiertas/cerradas en homógrafos) fuera de phoonnx.
- No dispone de tool calling, capacidades de agente, visión, audio de entrada ni razonamiento multi-paso, por ser un modelo TTS.

## Casos de uso

- Síntesis de voz en aplicaciones de lectura en voz alta en portugués europeo: el modelo convierte texto plano en audio a 22050 Hz ejecutándose en CPU, adecuado para dispositivos sin GPU.
- Asistentes de voz en portugués de Portugal en entornos con recursos limitados: al ser ONNX y de tamaño reducido (repositorio de 0,1 GB), puede desplegarse en servidores modestos o sistemas embebidos.
- Generación de avisos y anuncios automatizados (transporte, comercio, administración pública): la síntesis de frases cortas funciona en CPU con latencia baja, aunque no se publican cifras de latencia en la información disponible.
- Prototipado rápido de interfaces de voz: la carga mediante phoonnx o onnxruntime permite integrar el modelo en unos pocos pasos de código para pruebas de concepto.
- Producción de contenido de accesibilidad: lectura de textos para personas con discapacidad visual en portugués europeo, integrada en pipelines de conversión de documentos.
- Evaluación de voces sintéticas en investigación sobre TTS: el modelo sirve como referencia reproducible de una voz concreta entrenada sobre clips sintéticos, dentro de experimentos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Repositorio de 0,1 GB, lo que implica una huella de disco reducida.
- No se publican requisitos de VRAM concretos, ya que el modelo está diseñado para ejecución en CPU.
- Compatibilidad con GPU no documentada en la información disponible.
- Despliegue mediante la librería phoonnx (con instalación `pip install --pre phoonnx` y espeak-ng), o directamente con onnxruntime, numpy y huggingface_hub.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: uso comercial no permitido sin autorización expresa.
- Una sola voz sintética; no hay soporte multimodal de altavoces.
- Dependencia de espeak-ng; si se usa la variante espyak en lugar de espeak-ng, algunas palabras pueden pronunciarse incorrectamente, según advertir la model card.
- phoonnx 1.96.1a1 y posteriores conservan la puntuación de cláusula; versiones anteriores pueden no hacerlo.
- La voz no está listada en el índice de voces de phoonnx, por lo que debe cargarse explícitamente por ficheros.
- Al usar el código alternativo sin phoonnx, el texto se procesa como una sola pieza y no se segmenta en frases, lo que puede degradar la calidad en textos largos; además, los bloques `[[...]]` no se interpretan como fonemas.
- Entrenado sobre clips sintéticos (1349 clips de una voz), lo que puede limitar la naturalidad y la generalización a dominios no cubiertos por el dataset.
- El modelo base no está registrado y no se incluye checkpoint de entrenamiento, lo que dificulta la reproducción exacta.
- No se documentan sesgos concretos ni tasas de alucinación/artefactos; al tratarse de un TTS, el riesgo principal es la pronunciación incorrecta de palabras, abreviaturas y números si no se aplica normalización adecuada.
- No hay benchmarks publicados, por lo que no es posible comparar objetivamente su calidad frente a otras voces.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/pipertts_pt-PT_voice4
- Dataset de entrenamiento: https://huggingface.co/datasets/TigreGotico/tuga-tts-train-synthetic-voice4
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio text2spoken: https://github.com/TigreGotico/text2spoken
- Repositorio bifonia: https://github.com/TigreGotico/bifonia
- Sitio de TigreGotico: https://tigregotico.pt
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
