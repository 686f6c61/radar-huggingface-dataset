# strangelab/kokoro-82m-v1.0-q8f16-onnx-timed

## Resumen
strangelab/kokoro-82m-v1.0-q8f16-onnx-timed es una variante cuantizada del modelo de síntesis de voz Kokoro v1.0 (82 millones de parámetros), publicada por el usuario strangelab sobre el grafo base onnx-community/Kokoro-82M-v1.0-ONNX. Se trata de un grafo ONNX en cuantización Q8F16 que añade marcas temporales de fonemas (spans ordenados con inicio y fin) y está pensado para el lector continuo de pasajes largos de la librería kokoro-onnx 0.6.1. El repo ocupa unos 0,1 GB y el grafo pesa 86,03 MB, frente a los 114,12 MB del grafo INT8 oficial con marcas temporales, un ahorro del 24,6 %.

La propuesta resuelve dos problemas concretos: reducir el tamaño de descarga del modelo sin perder calidad de síntesis y exponer los recuentos de frames enteros que Kokoro utiliza internamente para unir ventanas de audio en lecturas continuas. En las pruebas del autor sobre Apple M4 (CPU), ocho lecturas en inglés generaron 5.084 spans de fonemas y el error de palabras medido por transcripción con Whisper fue de 54 sobre 880 palabras de referencia, prácticamente igual al del grafo oficial (52 errores).

Es relevante para desarrolladores que necesitan TTS offline, ligero y sin GPU en aplicaciones en tiempo real o accesibilidad, ajustando el consumo de disco y manteniendo el banco de voces v1.0 existente (28,21 MB). Su uso también ataca un artefacto de audio documentado en las pruebas del autor (un pico sostenido a 9,6 kHz presente en salidas INT8 de Python, ausente en este grafo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como tal en la información (grafo ONNX derivado de Kokoro v1.0, modelo TTS ligero de 82 M de parámetros) |
| Parametros totales | 82 M (heredados de Kokoro v1.0) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS por fonemas, no de contexto autoregresivo largo) |
| Tipos de cuantizacion | Q8F16 (grafo principal); comparado con INT8 oficial y FP32 en las pruebas del autor |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafo de 86,03 MB; banco de voces v1.0 externo `voices-v1.0.bin`) |

## Arquitectura y entrenamiento
El modelo es un grafo ONNX cuantizado en Q8F16 derivado de Kokoro-82M v1.0 y publicado por strangelab. No se documenta en la información disponible la arquitectura interna (por ejemplo, bloques de estilo, predicción de duración o decodificador del waveform) ni los datos de entrenamiento, tokens vistos o técnicas de alineamiento. Lo que sí está documentado es la naturaleza de la variante: expone los **recuentos de frames enteros** que Kokoro utiliza para generar la onda y que el lector Python de kokoro-onnx 0.6.1 aprovecha al unir ventanas de un pasaje largo en modo continuo. La variante Q8F16 pública ya existe como grafo de habla normal del mismo tamaño, y su versión con marcas temporales expone estimaciones fraccionarias antes del redondeo que el lector Python no consume.

La cuantización Q8F16 del autor se ajusta a cero para los datos de "tono" (síntesis de voz) tanto como para los datos de marcas temporales: las pruebas reproducen el grafo q8f16 origen en todas las muestras con entradas idénticas, según el autor. El grafo de marcas temporales pesa 86,03 MB, frente a 114,12 MB del grafo oficial timed INT8, con un banco de voces estándar de 28,21 MB (142,33 MB oficial vs 114,25 MB esta variante). No se detalla si hubo entrenamiento adicional; por las pruebas descritas, se trata de una cuantización/serialización del modelo base y no de un reentrenamiento.

## Capacidades
- Síntesis de voz (TTS) en inglés con el banco de voces v1.0 de Kokoro (26 voces en inglés en las pruebas de tono declaradas, 54 voces en el banco compacto opcional).
- Salida de audio a 24 kHz, en lecturas continuas de pasajes largos (probado con múltiples ventanas y uniones sin reinicios bruscos).
- Marcas temporales de fonemas: start/end por fonema, con 5.084 spans ordenados en ocho lecturas de pasajes.
- Modo continuo (`continuous=True`) en `reader.create_timed`, pensado para narrar textos largos sin cortar el habla.
- Inferencia offline en CPU (la medición se hizo en Apple M4 CPU), sin necesidad de GPU.
- Compatible con el banco de voces v1.0 existente y con un banco compacto opcional (103,72 MB en total).
- No hay tool calling, agentes, razonamiento ni visión: es un modelo puramente TTS.

## Casos de uso
- **Accesibilidad y lectores de pantalla**: narrar artículos o documentos largos de forma continua con marcas de fonema por si se necesita resaltar el texto a medida que se pronuncia; el modo `continuous=True` mantiene la prosodia entre ventanas.
- **Generación offline en dispositivos sin GPU**: agentes embebidos, Raspberry Pi o portátiles modestos en los que 86 MB de grafo y 28,21 MB de banco de voces encajan sin problemas de disco ni de memoria.
- **Producción de audio por lotes**: narrar catálogos de productos, guiones de video o avisos en pipelines con `soundfile` y `onnxruntime`, sin llamada a API externa.
- **Control de sincronización labial o subtitulado**: las marcas `start`/`end` por fonema permiten alinear subtítulos, resaltados u otras tareas de temporización en el audio generado.
- **Integración en asistentes de voz locales**: usado como capa de salida TTS en asistentes privados que procesan texto del usuario y devuelven audio sin enviar datos a la nube.
- **Prototipado de interfaces de accesibilidad**: pruebas con las 26 voces en inglés y selección de voz por estilo sin descargar modelos de cientos de MB.
- **Aplicaciones con presupuesto de descarga estricto**: el ahorro del 24,6 % en el grafo y el 19,8 % con banco de voces (114,25 vs 142,33 MB) reduce el ancho de banda inicial y el tiempo de arranque en clientes finales.

## Benchmarks y rendimiento
Los datos disponibles son los declarados por el autor en el model-index y la model card. En la tabla se adaptan al formato habitual; cabecera adaptada a métricas medidas (no son MMLU/HumanEval/GSM8K porque el modelo no es de lenguaje general).

| Medida (Apple M4 CPU; 4 pasajes, 2 voces) | Official timed INT8 | Esta variante Q8F16 |
|---|---:|---:|
| Grafo descargado (MB) | 114,12 | 86,03 |
| Grafo + banco de voces estándar (MB) | 142,33 | 114,25 |
| Errores de palabra Whisper sobre 880 palabras de referencia | 52 | 54 |
| Spans de fonemas ordenados (8 lecturas) | no disponible | 5.084 |
| Incremento de mediana de tiempo de síntesis por segundo de audio | referencia | +5,1 % |

| Comprobación de pico tonal (2 frases, 26 voces, kokoro-onnx 0.6.1, 24 kHz) | Valores |
|---|---|
| Salidas Python INT8 con pico sostenido a 9,6 kHz (de 52) | 40 |
| Salidas Q8F16 con pico sostenido a 9,6 kHz (de 52) | 2 |
| Salidas FP32 con pico sostenido a 9,6 kHz (de 52) | 4 |
| Frase "library": voces que superan ambos criterios (de 26, mínimo 20) | 18 (no cumple) |
| Frase "station": voces que superan ambos criterios (de 26, mínimo 20) | 14 (no cumple) |

No hay más datos de benchmarks oficiales en la información disponible. Conviene señalar que los valores no están verificados por un tercero (`verified: false`) y proceden de la model card del propio autor; la precisión de tiempos frente a anotaciones humanas no se midió.

## Requisitos de hardware
- **VRAM / memoria**: no hay cifra publicada. Dado que el grafo son 86,03 MB y las pruebas se hicieron en CPU (Apple M4), la huella de memoria es mínima; el banco de voces añade 28,21 MB (o 54 voces en el banco compacto, 103,72 MB en total con este grafo).
- **GPU recomendadas**: no se publican recomendaciones. Funciona en CPU; en GPU, cualquier tarjeta con ONNX Runtime es suficiente en términos de tamaño, pero no hay medidas de rendimiento específicas.
- **Cabida en consumer GPU**: por tamaño, cabe sobradamente en cualquier tarjeta consumer; el modelo se ejecuta de hecho en CPU.
- **Opciones de despliegue**: ONNX Runtime (1.32.0 en el ejemplo) con `kokoro-onnx` 0.6.1, más `soundfile` y `huggingface_hub`. No es directamente compatible con vLLM/TGI (es TTS, no LLM); no hay referencia a llama.cpp ni Ollama.
- **Latencia y throughput**: no publicados en cifras absolutas; se declara que la mediana de tiempo de síntesis por segundo de audio subió un 5,1 % respecto al grafo timed INT8 oficial.
- **Descarga orientativa**: `hf download strangelab/kokoro-82m-v1.0-q8f16-onnx-timed` más `voices-v1.0.bin` desde el release model-files-v1.1 de kokoro-onnx.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Grafo / tamaño | Notas |
|---|---|---:|---|---|---|
| strangelab/kokoro-82m-v1.0-q8f16-onnx-timed | 82 M | no disponible | apache-2.0 | 86,03 MB | Añade spans de fonemas, modo continuo en kokoro-onnx |
| onnx-community/Kokoro-82M-v1.0-ONNX (timed INT8 oficial) | 82 M | no disponible | apache-2.0 (heredada) | 114,12 MB | Referencia de la comparación: 52 errores vs 54; 142,33 MB con banco |
| Q8F16 público sin marcas temporales | 82 M | no disponible | apache-2.0 | mismo tamaño | Voz normal; no expone spans en el lector Python |
| Banco compacto strangelab/kokoro-82m-voices-v1.0-lossless | — | — | apache-2.0 | reduce el banco a 103,72 MB totales con este grafo | Alternativa al banco v1.0 de 54 voces |

No hay modelos comparables de la misma categoría (TTS ligero en ONNX) documentados en la información suministrada más allá de las variantes de Kokoro. Las métricas de calidad de voz (MOS, preferencia) no se han publicado en la información disponible.

## Limitaciones y advertencias
- **Idioma**: solo inglés (`language: en`); no se declara soporte multilingüe.
- **Precisión temporal**: las marcas son spans de fonemas generados por el propio grafo, consistentes con el audio sintetizado, pero la exactitud frente a anotaciones humanas no se ha medido.
- **Calidad**: la comparación con Whisper read-back no sustituye una evaluación perceptiva; no hay MOS ni datos de preferencia de oyentes.
- **Sin verificación externa**: todos los resultados del model-index son del autor (`verified: false`).
- **Regresión de tiempo**: la mediana de tiempo de síntesis por segundo de audio aumenta un 5,1 % frente al grafo oficial timed INT8.
- **Sesgos y alucinaciones**: no se documentan sesgos para un TTS; pero como todo TTS puede pronunciar de forma incorrecta nombres propios, siglas o números fuera de la distribución del vocabulario de fonemas.
- **Restricciones de licencia**: apache-2.0; conviene comprobar la licencia y las condiciones de las voces del banco v1.0, ya que la licencia del grafo no detalla automáticamente los derechos de uso de cada voz.
- **Caveat de producción**: es una cuantización derivada del modelo base; las muestras de audio se reproducen con identidad en pruebas internas, pero no existe auditoría independiente de calidad. Los criterios de tono del banco de voces no se cumplen para todas las voces (18/26 y 14/26 frente a un mínimo de 20), así que conviene validar por voz antes de desplegar.

## Enlaces
- Hugging Face: https://huggingface.co/strangelab/kokoro-82m-v1.0-q8f16-onnx-timed
- Modelo base ONNX: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Grafo fuente (carpeta ONNX del modelo base): https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/tree/1939ad2a8e416c0acfeecc08a694d14ef25f2231/onnx
- Modelos oficiales Python (kokoro-onnx): https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.1
- Banco de voces compacto: https://huggingface.co/strangelab/kokoro-82m-voices-v1.0-lossless
- Sección de mediciones y límites del autor: https://huggingface.co/strangelab/kokoro-82m-v1.0-q8f16-onnx-timed/blob/8f57e0c59bc002acb15c89783aef34497811b300/README.md
- Criterios de comprobación de tono: https://huggingface.co/strangelab/kokoro-82m-v1.0-q8f16-onnx-timed#checking-a-high-pitched-whine
