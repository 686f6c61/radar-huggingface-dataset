# Suarify/kuih-tts-yeeling-rojak-2mb-v0.1

## Resumen

kuih-tts-yeeling-rojak-2mb-v0.1 es un modelo de síntesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, con una voz femenina malasia a 24 kHz orientada a Singlish, bahasa malasio, mandarín y frases mezcladas (code-switching, o "rojak"). Surge como versión comprimida del modelo kuih-tts-9m-yeeling-0.3, reduciendo el tamaño del grafo ONNX en un 78,4 % (de 9.270.946 a 1.998.285 bytes) para operar dentro de un presupuesto de 2 MB.

El problema que resuelve es específico: la síntesis de habla en contextos multilingües informales del sudeste asiático, donde oraciones que mezclan inglés, malayo y mandarín son la norma. La mayoría de motores TTS convencionales están entrenados para un único idioma o no manejan bien la alternancia de código; este modelo conserva las reglas locales de pronunciación y el tokenizador del modelo de 9m para mantener esa capacidad.

Es relevante ahora por su tamaño extremadamente reducido (por debajo de 2 MB solo el ONNX de voz) que permite embeber TTS en entornos con restricciones fuertes de almacenamiento, y por publicarse bajo Apache-2.0, lo que habilita uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (grafo ONNX con bloques de decoder, red compacta de timing, pitch y energía y proyección acústica) |
| Parametros totales | No disponible (el identificador "2mb" referencia el tamaño del ONNX, no el número de parámetros) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Empaquetado mixto de baja precisión ("mixed low-bit packing") según la model card; resto no disponible |
| Idiomas soportados | Inglés (en), malayo (ms) y mandarín (zh); incluye mezcla de códigos Singlish y "rojak" |
| Licencia | Apache-2.0 (con posibles fuentes de terceros bajo CC BY-SA 4.0 y CC BY 4.0) |
| Formato de pesos | ONNX (acompañado de runtime en Python y recursos de procesamiento de texto) |

Otra información disponible: frecuencia de muestreo de 24 kHz, voz femenina malasia, librería `onnx`, pipeline `text-to-speech`, tamaño del repositorio de 0,0 GB.

## Arquitectura y entrenamiento

La model card describe un grafo ONNX que mantiene los bloques originales del decoder del modelo de 9m, junto con una red compacta de timing, pitch y energía y una proyección acústica recalibrada contra el modelo de referencia. El almacenamiento se reduce mediante empaquetado mixto de baja precisión. La entrada se pasa como `input_ids` (int64, forma `[1,T]`) junto con `speed`, `pitch` y `range` (float32, forma `[1]`), y la salida es una forma de onda float32 `[1,N]`. Se mantiene el tokenizador y la pasada local de pronunciación del modelo de 9m, lo que preserva las reglas lingüísticas locales.

No se publican detalles sobre datos de entrenamiento (número de tokens, composición del dataset ni si hubo RLHF/DPO). Lo que sí se aporta son mediciones de fidelidad frente al modelo 9m sobre 60 enunciados de validación retenidos: diferencia media absoluta de duración del 1,66 % (peor caso 7,09 %), 0/60 enunciados truncados, MAE de pitch en voz sonora de 6,76 Hz, MAE de energía de 0,435 y pérdida comparativa del predictor de 0,28894 (promediada sobre 4.012 tokens y cuatro posiciones). La propia model card advierte que esta pérdida mide acuerdo entre los grafos de 2m y 9m y no la naturalidad percibida.

## Capacidades

- Síntesis de voz femenina malasia a 24 kHz.
- Soporte de inglés (incluida la variedad Singlish), bahasa malasio y mandarín.
- Manejo de alternancia de código ("code-switching"): frases que mezclan los tres idiomas en una misma oración.
- Controles de síntesis ajustables: `speed`, `pitch` y `range` (por defecto `pitch +1` semitono; `range 0.8` para lectura más calmada; `speed 1.1` para lectura más rápida).
- Control de tono en mandarín mediante las reglas y controles de tono heredados del modelo 9m.
- Tokens de LPC/área no aplicable: el modelo no realiza comprensión de texto ni generación semántica; es exclusivamente TTS.
- No se documentan capacidades de razonamiento, tool calling, agentes, visión ni audio de entrada (ASR).

## Casos de uso

- Atención al cliente en Malasia y Singapur: generar avisos y respuestas habladas que mezclan inglés, malayo y mandarín sin reescribir la frase, aprovechando el manejo de code-switching propio del modelo.
- Anuncios y avisos en transporte público: despliegue embebido en dispositivos con espacio limitado gracias a que el ONNX de voz ocupa menos de 2 MB, con audio 24 kHz adecuado para megafonía.
- Lectura de notificaciones y recordatorios en asistentes locales: integración en aplicaciones de escritorio o móvil mediante runtime Python, con controles de velocidad y tono para adaptar la prosodia.
- Prototipado y doblaje de contenido informal: generar locuciones para vídeos cortos o pódcasts en registro coloquial "rojak" sin necesidad de voces grabadas.
- Sistemas de accesibilidad en dispositivos de bajo recurso: incluir una voz multilingüe local sin dependencias de servicios en la nube, sujeta al presupuesto de almacenamiento del dispositivo.
- Evaluación e investigación de TTS multilingüe: punto de partida para experimentos sobre compresión extrema de modelos de voz, con métricas de fidelidad publicadas frente a un modelo de 9m.
- Generación de datasets de voz sintética para entrenar modelos de ASR en contexto malasio multilingüe (con las cautelas de calidad descritas más abajo).

## Benchmarks y rendimiento

Los únicos datos publicados son comprobaciones puntuales con reconocimiento automático de habla (faster-ASR small en CPU, int8, beam 5, sin transcripción previa), sobre una frase corta por categoría. No son benchmarks estandarizados.

| Muestra | Métrica | kuih-tts-9m-yeeling-0.3 | kuih-tts-yeeling-rojak-2mb-v0.1 |
|---|---|---|---|
| Singlish | WER | 2/6 (33,3 %) | 2/6 (33,3 %) |
| BM | WER | 2/8 (25,0 %) | 0/8 (0,0 %) |
| Mandarín | CER | 1/15 (6,7 %) | 0/15 (0,0 %) |
| Rojak | MER | 6/14 (42,9 %) | 6/14 (42,9 %) |

Métricas de compresión y fidelidad respecto al modelo 9m:

| Medida | Valor |
|---|---|
| Bytes ONNX (modelo 9m) | 9.270.946 |
| Bytes ONNX (modelo 2mb) | 1.998.285 |
| Reducción de tamaño | 78,4 % |
| Diferencia media absoluta de duración | 1,66 % |
| Peor diferencia de duración | 7,09 % |
| Enunciados truncados | 0/60 frente a 0/60 |
| Pérdida comparativa del predictor | 0,28894 |
| MAE de pitch sonoro (2m frente a 9m) | 6,76 Hz |
| MAE de energía | 0,435 |

Advertencia de la propia model card: el reconocimiento automático falló en "meh" y "lah" en ambos modelos y transcribió palabras malayas como caracteres chinos en la muestra mezclada; las puntuaciones dependen del comportamiento del ASR y no demuestran mayor inteligibilidad ni tonos correctos en mandarín. No se han publicado resultados en benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) porque el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM para inferencia: no se especifica. El ONNX de voz ocupa aproximadamente 2 MB (1.998.285 bytes); la memoria total depende del runtime Python, los recursos de procesamiento de texto y la memoria de trabajo de la inferencia, que la model card indica como adicionales y no cuantifica.
- GPU recomendadas: no hay recomendaciones explícitas en la información disponible. El ejemplo de ejecución y la comprobación ASR se realizan en CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del grafo, pero no se publican medidas de VRAM.
- Opciones de despliegue: Python con `requirements.txt` y el modelo spaCy `en_core_web_sm`; ejecución mediante `synth.py` (por ejemplo `python synth.py "Already close meh? Can wait lah." test.wav`). Integración directa alimentando `input_ids` (int64 `[1,T]`) y controles `speed`, `pitch`, `range` (float32 `[1]`). No se documentan despliegues en vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Code-switching | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yeeling-rojak-2mb-v0.1 | ONNX de 1.998.285 bytes | en, ms, zh | Sí (Singlish, rojak) | Apache-2.0 | Hugging Face y GitHub (suarify/kuih-tts) |
| kuih-tts-9m-yeeling-0.3 | ONNX de 9.270.946 bytes | en, ms, zh | Sí | Apache-2.0 según repositorio | Modelo de referencia del mismo autor |
| Otros modelos TTS multilingües malayos o de Singlish | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la información proporcionada |

No se dispone de comparaciones con otros motores TTS de terceros en la información suministrada. El único comparable directo documentado es la variante 9m del mismo autor, sobre la que se miden todas las cifras de la tabla anterior.

## Limitaciones y advertencias

- La propia model card recomienda escuchar los finales de pregunta, la textura de consonantes y los tonos en mandarín antes de desplegar: la recalibración de la proyección acústica tras la compresión puede alterarlos.
- Las métricas de fidelidad (1,66 % de diferencia media de duración, MAE de pitch de 6,76 Hz) miden el acuerdo entre los grafos de 2m y 9m, no la naturalidad percibida.
- Las comprobaciones ASR muestran errores en partículas coloquiales ("meh", "lah") y transcripción errónea de palabras malayas en caracteres chinos en la muestra mezclada; no demuestran inteligibilidad mejorada ni tonos correctos en mandarín.
- La etiqueta de licencia LGPL: no establece garantías; el modelo se entrega "AS IS" sin garantía ni responsabilidad por parte de Suarify.
- Apache-2.0 no cubre fuentes de terceros declaradas en el frontmatter o en la sección de licencias (por ejemplo, Wiktionary o léxicos hokkien bajo CC BY-SA 4.0, y fuentes cantonés bajo CC BY 4.0); hay que revisar `LICENSE` y `NOTICE` en el repositorio GitHub para uso comercial.
- El presupuesto de 2 MB solo cubre el ONNX de voz; el runtime Python, los recursos de procesamiento de texto y la memoria de ejecución (incluido spaCy `en_core_web_sm`) son adicionales.
- No se publican datos sobre sesgos, composición del dataset de entrenamiento ni límite de longitud de texto que el modelo puede sintetizar.
- El repositorio tiene 0 descargas y 0 likes, y el modelo es muy reciente (creado el 20 de diciembre de 2026): carece de validación externa por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-2mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio (en el repositorio):
  - https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-2mb-v0.1/resolve/main/samples/LengLui_Singlish_AB.wav
  - https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-2mb-v0.1/resolve/main/samples/LengLui_BM_AB.wav
  - https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-2mb-v0.1/resolve/main/samples/LengLui_Mandarin_AB.wav
  - https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-2mb-v0.1/resolve/main/samples/LengLui_Rojak_AB.wav
- Mediciones de validación y transcripciones ASR mencionadas en la model card: `validation.json` y `asr.json` (rutas relativas del repositorio)
- Paper: no disponible
- Demo adicional: no disponible
