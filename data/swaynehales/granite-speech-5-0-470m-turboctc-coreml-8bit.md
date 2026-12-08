# swaynehales/granite-speech-5.0-470m-turboctc-coreml-8bit

## Resumen

Granite Speech 5.0 470M TurboCTC CoreML 8-bit es una conversión no oficial del modelo de reconocimiento automático del habla (ASR) de IBM Granite Speech 5.0 470M TurboCTC, publicada por el usuario swaynehales. El objetivo es ejecutar reconocimiento de voz multilingüe directamente en Macs con Apple Silicon mediante Core ML, sin depender de Python ni de frameworks de deep learning en tiempo de inferencia. El modelo base, desarrollado por IBM, cuenta con 470 millones de parámetros y fue entrenado con CTC sobre una arquitectura de conformer.

La relevancia de esta conversión radica en el formato: un programa Core ML de forma fija con pesos cuantizados a 8 bits mediante palettización uniforme, lo que reduce el tamaño del repositorio a 0,7 GB y permite inferencia en CPU y GPU de Apple. El modelo base cubre siete idiomas (inglés, francés, alemán, español, portugués, italiano y japonés) con puntuación y mayúsculas nativas, lo que lo hace útil para transcripción multilingüe en aplicaciones de escritorio.

Esta ficha describe tanto el modelo base de IBM como la conversión Core ML, señalando explícitamente las diferencias de comportamiento introducidas por el formato fijo y la cuantización. La licencia Apache 2.0 del modelo original se mantiene en la conversión, con los avisos de modificación exigidos por la sección 4 de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer CTC (16 bloques conformer, cabeza BPE multilingüe de 16.384 tokens) |
| Parametros totales | 470M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 frames de entrada (327,68 s de audio a 50 frames/s); atención por bloques sobre 128 frames |
| Tipos de cuantizacion | 8 bits, palettización uniforme por canal agrupado, group size 1, umbral de peso 2048; activaciones fp16 |
| Idiomas soportados | multilingüe: en, fr, de, es, pt, it, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML ML Program (`GraniteSpeech.mlpackage`), mínimo macOS 15; pesos en `weight.bin` (691.520.192 bytes) |

## Arquitectura y entrenamiento

El modelo base de IBM es un sistema ASR basado en CTC con 16 bloques conformer y una cabeza de clasificación BPE multilingüe de 16.384 tokens. Aplica un subsampling temporal de 8x (de 100 Hz a 12,5 Hz), atención por bloques sobre ventanas de 128 frames y CTC auto-condicionado desde la capa intermedia, lo que permite entrenar sin alineaciones explícitas y mejora la estabilidad del reconocimiento. La salida es una secuencia de tokens CTC por frame de salida de 80 ms.

La conversión Core ML reimplementa el grafo en PyTorch con operaciones explícitas y lo traza con coremltools 9.0 y torch 2.7.0. La entrada es un tensor `features` de forma fija `[1, 16384, 320]` (log-mel más delta, apilado de frames, rellenado con ceros), y la salida es `frame_ids` de forma `[1, 4096]` con el argmax CTC por frame calculado dentro del grafo. El frontend de extracción de características no está incluido en el grafo: debe calcularse con el procesador de Hugging Face en Python o con `GraniteFeatureExtractor` de Granite-MLX en Swift. La cuantización se aplicó con `quantize_granite_coreml.py` en modo palettización uniforme de 8 bits por canal agrupado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla multilingüe en siete idiomas: inglés, francés, alemán, español, portugués, italiano y japonés.
- Puntuación y mayúsculas nativas en la salida, sin postprocesado externo.
- Salida CTC por frame de 80 ms, adecuada para transcripción con marcas temporales.
- Inferencia en dispositivo en Apple Silicon mediante Core ML, sin dependencia de Python en tiempo de ejecución.
- Compatibilidad con el reconocedor Core ML de Granite-MLX a través del esquema `coreml_config.json`.
- Procesamiento de audio de hasta 327,68 segundos por invocación gracias a la forma fija de 16.384 frames.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones en Mac: el modelo procesa hasta 327,68 s de audio por invocación con puntuación nativa, lo que permite transcribir actas completas en local sin enviar audio a la nube.
- Subtitulado de vídeo multilingüe: la salida CTC por frame de 80 ms facilita la alineación temporal de subtítulos en siete idiomas, integrándose en herramientas de edición en macOS.
- Dictado por voz en aplicaciones de escritorio: al ejecutarse en Core ML sobre CPU y GPU de Apple Silicon, puede incorporarse en apps nativas con latencia baja y sin conexión.
- Atención al cliente con transcripción local: permite convertir llamadas o notas de voz en texto dentro de flujos de CRM en el dispositivo, cumpliendo requisitos de privacidad al no salir el audio del equipo.
- Investigación en ASR multilingüe: sirve como referencia cuantizada de 470M parámetros para comparar precisión y latencia frente a modelos más grandes en entornos Apple.
- Accesibilidad: transcripción en tiempo real de conversaciones para personas con discapacidad auditiva en aplicaciones de macOS, con soporte de siete idiomas y sin coste de API.
- Archivado y búsqueda de audio: transcripción por lotes de grabaciones locales para indexar contenido y habilitar búsqueda textual sobre archivos de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la conversión remite a la model card de IBM en la revisión fijada para datos de entrenamiento, uso previsto y benchmarks, pero no incluye cifras propias. Tampoco se han medido latencia ni throughput de la versión Core ML; únicamente se indica que las unidades de cómputo recomendadas son CPU y GPU (`cpu-gpu`) y que la colocación en Neural Engine no fue evaluada.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU dedicada; el peso cuantizado ocupa 691.520.192 bytes (aproximadamente 0,64 GiB) y las activaciones son fp16.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y posteriores) con macOS 15 o superior; el autor ejecutó la conversión en un Apple M2 Max.
- Cabe en GPU de consumo: el modelo está pensado para hardware Apple integrado; no se proporcionan requisitos para GPU NVIDIA o AMD.
- Opciones de despliegue: Core ML (`GraniteSpeech.mlpackage`) con el reconocedor de Granite-MLX; el frontend de features requiere el procesador de Hugging Face (Python) o `GraniteFeatureExtractor` (Swift).
- Latencia y throughput: no disponibles. La forma fija de entrada y la ausencia de máscara de atención implican que cada invocación procesa siempre 16.384 frames, independientemente de la duración real del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio maximo | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Granite Speech 5.0 470M TurboCTC CoreML 8-bit (esta ficha) | 470M | 327,68 s por invocacion | 7 idiomas | Apache 2.0 | Core ML 8-bit |
| ibm-granite/granite-speech-5.0-470m-turboctc (base) | 470M | no disponible | 7 idiomas | Apache 2.0 | safetensors (formato original de IBM) |
| ibm-granite/granite-speech-5.0-470m-turboctc-nc | 470M | no disponible | solo ingles | CC-BY-NC-SA-4.0 | no disponible |

La comparación con alternativas de otros fabricantes (Whisper, Parakeet, etc.) no está disponible en la información proporcionada. La diferencia principal frente al modelo base es el formato y la precisión: la conversión Core ML fija la forma de entrada y elimina la máscara de atención, lo que puede alterar ligeramente el comportamiento respecto a la inferencia original de IBM.

## Limitaciones y advertencias

- Conversión no oficial: IBM no ha revisado ni respaldado esta versión; los créditos del modelo pertenecen a IBM Granite.
- Comportamiento distinto al original: la forma fija sin máscara de atención puede producir diferencias en la inferencia frente a la implementación de IBM, especialmente con audios más cortos que la ventana máxima.
- Procesamiento siempre de 16.384 frames: el audio más corto se rellena con ceros, lo que puede afectar a la eficiencia y, potencialmente, a la salida en segmentos muy breves.
- Frontend externo: la extracción de log-mel y deltas no está en el grafo, por lo que un error en el procesador de features degrada directamente la transcripción.
- Riesgo de alucinación: como todo modelo CTC, puede generar tokens espurios en audio con ruido, silencios largos o habla no cubierta por los siete idiomas.
- Sesgos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado por IBM, hereda los sesgos de su dataset, no detallado en esta ficha.
- Cobertura lingüística limitada a siete idiomas; no se garantiza un rendimiento uniforme entre ellos.
- Restricciones de licencia: Apache 2.0 permite uso comercial y obras derivadas, pero exige incluir la licencia y avisos de cambios; no confundir con la variante `-nc`, bajo CC-BY-NC-SA-4.0 y solo inglés, que no se usó aquí.
- Dependencia de plataforma: requiere macOS 15 o superior y hardware Apple Silicon; no es desplegable en Linux ni en GPU NVIDIA sin reconversión.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión ni de latencia para esta conversión concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swaynehales/granite-speech-5.0-470m-turboctc-coreml-8bit
- Modelo base de IBM: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Revisión fijada del modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc/tree/91dcb0605daf65f88dbb04fef015c423241d941d
- Model card del modelo base en la revisión fijada: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc/blob/91dcb0605daf65f88dbb04fef015c423241d941d/README.md
- Repositorio Granite-MLX (scripts de conversión y reconocedor Core ML): https://github.com/kylehowells/Granite-MLX
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
