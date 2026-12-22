# yaleh/wesep-bsrnn-ecapa-onnx

## Resumen

WeSep BSRNN + ECAPA ONNX es una conversión no oficial a ONNX del modelo de extracción de hablante objetivo `bsrnn_ecapa_vox1` del proyecto WeSep. Dado un audio mezcla y una grabación de referencia del hablante objetivo, el modelo devuelve la forma de onda del hablante objetivo, integrando en un único grafo el frontend de características fbank, el codificador de hablante ECAPA, el separador BSRNN y la ISTFT.

El paquete está pensado para inferencia en entornos JavaScript/Node.js mediante `onnxruntime-node` (validado con la versión 1.20.1 en Node.js >= 22), con verificación de integridad SHA-256 de todos los ficheros antes de crear la sesión de inferencia. El repositorio ocupa aproximadamente 0,1 GB y el grafo `model.onnx` pesa 115.077.333 bytes, con opset 17 y audio de entrada a 16 kHz mono en Float32.

Su relevancia radica en que permite desplegar extracción de hablante objetivo en aplicaciones web o de escritorio sin depender de Python, con un contrato de entrada/salida estricto y errores estructurados en caso de fallo. La licencia es `other` de forma deliberada: los materiales de publicación y scripts de conversión son Apache-2.0, pero la redistribución del checkpoint VoxCeleb1 no está confirmada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BSRNN (separador) + ECAPA (codificador de hablante) + frontend fbank + ISTFT, exportado como grafo ONNX único |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; mezcla máxima de 60 s (N <= 60 s x 16000) y referencia de 3-10 s |
| Tipos de cuantizacion | no disponible (pesos en Float32) |
| Idiomas soportados | en |
| Licencia | `other` (`wesep-model-weights-unconfirmed-owner-risk-accepted`); materiales de publicación Apache-2.0 |
| Formato de pesos | ONNX (opset 17), fichero `model.onnx` de 115.077.333 bytes |

## Arquitectura y entrenamiento

El modelo es una tubería completa de extracción de hablante objetivo con referencia explícita. La entrada `mixture` (Float32[1, N], 16 kHz mono, hasta 60 s) y la entrada `reference` (Float32[1, M], 16 kHz mono, 3-10 s) alimentan un frontend de características fbank, un codificador de hablante ECAPA que produce el embedding del hablante objetivo y un separador BSRNN que extrae la señal objetivo. La salida `target` (Float32[1, N]) tiene la misma longitud que la mezcla y se entrega sin normalización de pico. Los ejes dinámicos son `mixture_len`, `reference_len` y `target_len`.

El checkpoint de origen es `avg_model.pt` (SHA-256 `3d0502171eab31b7cf25835f35d1969b415bb95f2ac52e2c5e2a743ebd8f90e5`), distribuido en ModelScope bajo `wenet/wesep_pretrained_models` (revisión `b77ec86561b647a08717d4c27c9e0c971d694252`), correspondiente a la revisión fuente `4c899c49c300a83f9cfd0d06a4acde7894abae0c` (`wesep_2024`). La exportación se realizó en modo `full`, incluyendo frontend, codificador, separador e ISTFT en un solo grafo. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Extracción de hablante objetivo con referencia explícita: separa la voz del hablante indicado por la grabación de referencia a partir de una mezcla.
- Separación de habla y mejora de habla, según las etiquetas del repositorio (`speech-separation`, `speech-enhancement`).
- Procesamiento de audio a audio en un único grafo ONNX, sin dependencias de Python en inferencia.
- Entrada de mezcla de hasta 60 s y referencia de 3-10 s a 16 kHz mono Float32.
- Verificación de integridad del paquete mediante manifiesto `sha256sums` antes de crear la sesión.
- Errores estructurados y fail-closed (`ModelIntegrityError`, `UnsupportedModelError`, `InvalidAudioError`, `ReferenceLengthError`, `InputTooLongError`, `InferenceError`), sin truncado silencioso ni caída a la mezcla original.
- Soporte de hilos configurable (`threads`) en el runtime `wesep-js`.
- No se declara soporte de tool calling, agentes, visión, audio de salida distinto de la forma de onda extraída ni modo de razonamiento.

## Casos de uso

- Extracción de voz en reuniones y grabaciones multiparte: dada una mezcla de varias voces y un clip de referencia de un participante, el modelo devuelve la pista aislada de ese hablante, útil para transcripción posterior por hablante.
- Preprocesado para sistemas de reconocimiento automático del habla (ASR): aislar la voz objetivo antes de enviar el audio a un ASR reduce la confusión entre hablantes en entornos con solapamiento.
- Edición y postproducción de audio en aplicaciones web: el paquete ONNX puede ejecutarse en Node.js con `onnxruntime-node`, lo que permite integrar la separación en herramientas de escritorio o servicios locales sin pila Python.
- Limpieza de grabaciones de voz en atención al cliente: con una referencia de 3-10 s del agente, se extrae su voz de grabaciones con ruido o con clientes hablando de fondo.
- Procesado por lotes en servidores: la mezcla de hasta 60 s por invocación permite segmentar llamadas largas y procesar cada tramo con el mismo contrato de entrada/salida.
- Sistemas de verificación y análisis forense de audio: aislar la voz de un hablante concreto para análisis posteriores de huella de voz o comparación biométrica.
- Integración en pipelines de datos: el manifiesto `sha256sums` y los errores estructurados facilitan la validación automática de integridad y el manejo de fallos en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que la tarea es de audio. La model card sí reporta una evaluación de paridad numérica frente a la inferencia Python de WeSep sobre un conjunto privado congelado, con umbrales pre-registrados (`maxAbsDiff` <= 1e-4, `meanAbsDiff` <= 1e-6, `sisdrDelta` <= 0,1 dB):

| Bucket | Muestras | max abs diff | mean abs diff | SI-SDR delta (dB) | Orden cambiado | Pasa |
|---|---:|---:|---:|---:|---|---|
| Referencia 3 s | 2 | 8,20e-08 | 2,59e-09 | -5,00e-07 | no | sí |
| Referencia 5 s | 2 | 3,17e-08 | 1,17e-09 | 0,00 | no | sí |
| Referencia 10 s | 2 | 3,73e-08 | 1,74e-09 | 1,00e-06 | no | sí |
| Entrada larga (55-60 s) | 3 | 5,18e-06 | 2,46e-08 | -9,00e-06 | no | sí |

Resultado global: pasa. El conjunto de muestras es privado y no se redistribuye.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el grafo ONNX ocupa 115.077.333 bytes en Float32, por lo que el peso en memoria es del orden de cientos de MB incluyendo activaciones.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no se especifica; el tamaño del grafo (unos 115 MB) sugiere que es viable en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: `onnxruntime-node` 1.20.1 (Node.js >= 22) mediante el paquete `wesep-js`, que se distribuye por separado. El runtime web (`onnxruntime-web`) no está declarado por la model card y debe validarse por separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa de la misma categoría (extracción de hablante objetivo con referencia explícita) se pueden citar:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeSep BSRNN + ECAPA ONNX (este) | no disponible | mezcla máx. 60 s, referencia 3-10 s | paridad numérica con WeSep Python (ver tabla) | `other` (Apache-2.0 en materiales de publicación) | Hugging Face, ONNX |
| WeSep BSRNN + ECAPA (original, PyTorch) | no disponible | no disponible | referencia de la conversión | no disponible | ModelScope (`wenet/wesep_pretrained_models`) |
| Otros modelos de extracción de hablante objetivo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia: `license: other` es deliberado. La redistribución exacta del checkpoint VoxCeleb1 no está confirmada; el propietario del proyecto registró una aceptación explícita del riesgo para la publicación pública, tratando los pesos con atribución VoxCeleb1 CC BY 4.0. Esto no constituye una licencia concedida por el editor del checkpoint ni una opinión legal. Revisar `THIRD_PARTY_NOTICES` y el registro de firma del propietario antes de uso comercial.
- No es una publicación oficial de WeSep y no está afiliada, patrocinada ni respaldada por los autores de WeSep, WeNet, WeSpeaker, ModelScope ni VoxCeleb.
- El paquete no remuestrea: la entrada debe ser 16 kHz mono Float32; cualquier otra frecuencia o número de canales provoca error.
- La referencia debe tener entre 3 y 10 s y la mezcla no puede superar 60 s; el runtime no trunca silenciosamente y falla de forma cerrada.
- La salida es cruda y no está normalizada en pico; si el pico excede `[-1, 1]`, el llamador debe aplicar ganancia o limitación antes de escribir un WAV.
- Idioma declarado: inglés (`en`); no hay evidencia de rendimiento en otros idiomas.
- El soporte en navegador (`onnxruntime-web`) no está reclamado por la model card y debe validarse por separado.
- El conjunto de evaluación de paridad numérica es privado y no se redistribuye; no hay benchmarks públicos de calidad de separación (SI-SDR absoluto) en la información disponible.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser un modelo de separación de audio, el riesgo principal es de artefactos o separación incompleta, no de generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/yaleh/wesep-bsrnn-ecapa-onnx
- Avisos de terceros: https://huggingface.co/yaleh/wesep-bsrnn-ecapa-onnx/blob/main/THIRD_PARTY_NOTICES
- Paper ECAPA-TDNN (arXiv:2005.07143 no citado; citados en tags): https://arxiv.org/abs/1706.08612 y https://arxiv.org/abs/1806.05622
- Checkpoint de origen en ModelScope: `wenet/wesep_pretrained_models`, revisión `b77ec86561b647a08717d4c27c9e0c971d694252`
- Runtime `wesep-js`: se distribuye por separado; no se proporciona URL en la información disponible.
