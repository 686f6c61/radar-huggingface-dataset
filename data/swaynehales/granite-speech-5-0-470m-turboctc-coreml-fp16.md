# swaynehales/granite-speech-5.0-470m-turboctc-coreml-fp16

## Resumen

Granite Speech 5.0 470M TurboCTC CoreML fp16 es una conversión no oficial a formato Core ML del modelo de reconocimiento automático del habla (ASR) `ibm-granite/granite-speech-5.0-470m-turboctc` de IBM, publicada por el usuario swaynehales. El objetivo es ejecutar ASR multilingüe en local sobre Macs con Apple Silicon, sin depender de servicios en la nube ni de frameworks de Python en tiempo de inferencia. Se distribuye como un paquete Core ML (`GraniteSpeech.mlpackage`) con pesos en fp16 sin compresión, pensado para macOS 15 o superior.

El modelo base es un sistema CTC de 470 millones de parámetros construido sobre 16 bloques conformer, con una cabeza BPE multilingüe de 16.384 tokens y un factor de subsampling temporal de 8× (de 100 Hz a 12,5 Hz). La conversión mantiene la precisión fp16 sobre los pesos originales en bf16 y expone una interfaz de forma fija: entrada de features log-mel apiladas de forma `[1, 16384, 320]` y salida de IDs de token `[1, 4096]` por argmax dentro del grafo.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa práctica para ASR on-device en el ecosistema Apple; por otro, sirve como caso de estudio de conversión Core ML con licencia Apache 2.0, con trazabilidad de cambios y verificación numérica frente a la implementación oficial de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer CTC (16 bloques conformer, subsampling temporal 8×, block attention de 128 frames, self-conditioned CTC) |
| Parametros totales | 470M (modelo base); pesos fp16 en el paquete Core ML |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 327,68 s de audio por inferencia (16.384 frames de features a 50 fps); salida de 4.096 frames a 80 ms |
| Tipos de cuantizacion | fp16 sin compresión de pesos (activa en fp16); no se distribuyen variantes int8/int4 |
| Idiomas soportados | multilingüe: inglés, francés, alemán, español, portugués, italiano y japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML ML Program (`.mlpackage`), pesos en `weight.bin` fp16; tokenizer y configs en JSON |
| Libreria | coreml |
| Tamano del repo | 1,0 GB |
| Modelo base | ibm-granite/granite-speech-5.0-470m-turboctc (revision 91dcb06) |
| Unidades de computo recomendadas | CPU y GPU (`cpu-gpu`); Neural Engine no medido |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento del habla end-to-end basado en CTC, no un modelo generativo autorregresivo. La arquitectura consta de 16 bloques conformer que procesan features log-mel con deltas, con un subsampling temporal de 8× que reduce la tasa de frames de 100 Hz a 12,5 Hz, y atención por bloques sobre ventanas de 128 frames. La cabeza de salida es una proyección sobre un vocabulario BPE multilingüe de 16.384 tokens, y el entrenamiento emplea self-conditioned CTC desde la capa intermedia, una técnica que añade supervisión auxiliar en profundidades intermedias para estabilizar el entrenamiento CTC profundo.

La conversión a Core ML no reentrena ni modifica los pesos: parte del state dict oficial en bf16, lo almacena en fp16 y traza una reimplementación en PyTorch con operaciones explícitas que se carga de forma estricta. Según la model card, esa reimplementación coincide con la inferencia oficial de transformers sin máscara de atención con una diferencia máxima absoluta en logits de 8,0e-5 a 1,24e-3 en tres clips de prueba (11 s de habla, 30 s de habla y 5 s de silencio) y un 100 % de acuerdo a nivel de frame. La herramienta de conversión es `convert_granite_coreml.py` del repositorio Granite-MLX (commit 7ad6b19), ejecutada sin modificaciones con coremltools 9.0 y torch 2.7.0. No se documentan en esta información los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos detalles deben consultarse en la model card de IBM.

## Capacidades

- Reconocimiento automático del habla multilingüe en siete idiomas: inglés, francés, alemán, español, portugués, italiano y japonés.
- Puntuación y capitalización nativas en la salida, según la model card del autor.
- Salida CTC por frame con argmax dentro del grafo Core ML, lo que simplifica el postprocesado en el cliente.
- Ejecución on-device en Apple Silicon con Core ML, sin dependencia de Python en tiempo de inferencia (el frontend de features sí debe calcularse aparte).
- Entrada de audio de hasta 327,68 s por inferencia con padding a cero.
- Compatibilidad con el reconocedor Core ML de Granite-MLX mediante el esquema `coreml_config.json`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No soporta visión, audio generativo ni modo thinking.

## Casos de uso

- Transcripción de reuniones en local: el modelo acepta hasta 327,68 s de audio por inferencia, suficiente para la mayoría de intervenciones y bloques de reunión, y se ejecuta en CPU/GPU de Apple Silicon sin enviar audio a la nube.
- Subtitulado de vídeo en macOS: la salida por frame a 80 ms permite alinear subtítulos con precisión de decenas de milisegundos y aplicar puntuación y capitalización nativas sin postprocesado adicional.
- Dictado por voz en aplicaciones nativas de macOS: al ser un `.mlpackage` con entrada y salida de forma fija, se integra en apps Swift mediante Core ML y el `GraniteFeatureExtractor` de Granite-MLX para el frontend de features.
- Transcripción multilingüe de atención al cliente: cubre inglés, francés, alemán, español, portugués, italiano y japonés, útil para entornos de soporte con clientes de varios países.
- Archivado y búsqueda de audio en dispositivos personales: al no requerir conexión, encaja en flujos de indexación de notas de voz o grabaciones locales con requisitos de privacidad.
- Prototipado de ASR en el ecosistema Apple: sirve como base para comparar latencia y precisión frente a otros backends (whisper.cpp, MLX) en un mismo Mac, dado que el paquete es autónomo y verificable por SHA-256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la verificación numérica de la conversión frente a la inferencia oficial de transformers (diferencia máxima absoluta en logits de 8,0e-5 a 1,24e-3 y 100 % de acuerdo por frame en tres clips), no métricas de WER/CER por idioma ni comparativas con otros sistemas ASR.

## Requisitos de hardware

- VRAM/espacio en disco: el paquete ocupa aproximadamente 1,0 GB (pesos fp16 de 1.008.734.720 bytes más metadatos); la memoria en ejecución no se detalla en la información disponible.
- Plataforma: macOS 15 o superior, con Core ML ML Program.
- GPU recomendadas: Apple Silicon (la conversión se validó en un Apple M2 Max); no se documentan pruebas en GPUs NVIDIA ni AMD.
- Cabe en hardware de consumo Apple Silicon; no aplica a GPUs de consumo tipo RTX por el formato Core ML.
- Unidades de cómputo recomendadas: CPU y GPU (`cpu-gpu`); la colocación en Neural Engine no fue medida.
- Opciones de despliegue: Core ML nativo; integración con Granite-MLX (reconocedor Core ML); el frontend de features debe calcularse con el processor de Hugging Face en Python o con `GraniteFeatureExtractor` en Swift.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio maximo | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Granite Speech 5.0 470M TurboCTC CoreML fp16 (esta ficha) | 470M | 327,68 s por inferencia | 7 idiomas | Apache 2.0 | Core ML fp16 |
| ibm-granite/granite-speech-5.0-470m-turboctc | 470M | no disponible en esta ficha | 7 idiomas | Apache 2.0 | safetensors (bf16) |
| ibm-granite/granite-speech-5.0-470m-turboctc-nc | 470M | no disponible en esta ficha | inglés | CC-BY-NC-SA-4.0 | safetensors |
| Whisper (variantes pequeñas/medianas) | no disponible en esta ficha | no disponible en esta ficha | multilingüe | MIT (según variante) | múltiples |

La comparación con Whisper u otros ASR queda limitada porque la información proporcionada no incluye sus especificaciones ni métricas de WER en esta ficha; se indica como referencia cualitativa y no como comparación numérica.

## Limitaciones y advertencias

- Conversión no oficial: IBM no ha revisado ni respaldado este paquete; todos los créditos del modelo pertenecen a IBM Granite.
- El grafo Core ML usa forma fija y no incluye máscara de atención, por lo que el comportamiento puede diferir ligeramente de la inferencia oficial de transformers (la model card reporta diferencias de logits de hasta 1,24e-3).
- El frontend de features (log-mel + deltas) no está en el grafo: debe calcularse con el processor de Hugging Face o con `GraniteFeatureExtractor`; un frontend distinto puede degradar la precisión.
- Entrada limitada a 327,68 s por inferencia con padding a cero; audios más largos requieren segmentación manual.
- No es un modelo generativo: no soporta tool calling, agentes, visión ni razonamiento; su uso fuera de ASR no está previsto.
- La model card no reporta métricas de sesgo, WER por idioma ni robustez ante ruido o acentos; no hay datos para evaluar sesgos conocidos.
- Riesgo de alucinación en el sentido de errores de transcripción (sustituciones, omisiones) inherente a CTC; no se documenta una evaluación específica.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar el aviso de licencia y las notas de cambios (sección 4); el paquete incluye `LICENSE` y `MODIFICATIONS.md` a tal efecto.
- No confundir con `ibm-granite/granite-speech-5.0-470m-turboctc-nc`, que es inglés y tiene licencia CC-BY-NC-SA-4.0 (no comercial); no se usó en esta conversión.
- La colocación en Neural Engine no se midió; el rendimiento en ese hardware es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swaynehales/granite-speech-5.0-470m-turboctc-coreml-fp16
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Model card del modelo base (revision fijada): https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc/blob/91dcb0605daf65f88dbb04fef015c423241d941d/README.md
- Repositorio Granite-MLX: https://github.com/kylehowells/Granite-MLX
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
