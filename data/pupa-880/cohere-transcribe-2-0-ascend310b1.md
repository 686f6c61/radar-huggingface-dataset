# pupa-880/cohere-transcribe-2.0-ascend310b1

## Resumen

Cohere Transcribe 2.0 Ascend310B1 es un paquete de inferencia precompilado del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0, adaptado por el usuario pupa-880 para ejecutarse sobre el acelerador Huawei Ascend 310B1 con CANN 8.5.0. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión del modelo base a formato `.om` (modelo offline de Ascend) con artefactos separados por etapas del encoder y del decoder, más una cabeza de timestamps implementada en NumPy puro.

El modelo base es un sistema ASR de aproximadamente 2B parámetros con arquitectura FastConformer (encoder) y decoder GQA, orientado a transcripción multilingüe con marcas de tiempo a nivel de palabra. Esta versión concreta resuelve el problema de desplegar dicho modelo en hardware Ascend de gama baja (OrangePi AIpro con 20 TOPS), donde no existe soporte nativo de PyTorch para el chip y es necesario compilar a `.om`.

La relevancia actual reside en que permite ejecutar ASR multilingüe de calidad casi idéntica a FP32 sobre hardware de borde con 5.31 GiB de memoria NPU y velocidades de 2.0x a 2.6x tiempo real, incluyendo timestamps nativos de 10 ms. El repositorio pesa 4.4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder, 6 etapas de 8 capas) + decoder GQA (8 capas) + cabeza de timestamps NumPy |
| Parametros totales | ~2B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (force_fp16); no se documentan otras |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.om` (Ascend offline model); `.npz` para la cabeza de alineamiento |
| Tamano del repo | 4.4 GB |
| Memoria NPU requerida | 5.31 GiB (4072.3 MB pesos + 1360.4 MB workspace compartido) |
| Version CANN | 8.5.0 |
| SoC objetivo | Ascend 310B1 (probado en OrangePi AIpro 20T, HDK 25.2.0) |

## Arquitectura y entrenamiento

El paquete replica la arquitectura del modelo base Cohere Transcribe 2.0: un encoder FastConformer dividido en seis etapas de ocho capas cada una (`enc_p0` a `enc_p5`), con cross-KV del decoder precalculado y taps de timestamp en las capas 8 y 24. El decoder es un transformer de 8 capas con atención GQA y KV-cache in-place en dispositivo (D2D) con orden seq-first, empaquetado como `dec_step.om`. La cabeza de timestamps nativa opera a 10 ms y 80 ms y está implementada en NumPy puro (`alignment_head.npz`), fuera del grafo NPU.

Para garantizar estabilidad numérica en FP16 se aplicaron dos técnicas: Scaled-RMSNorm y BatchNorm1d plegado en FP64, lo que elimina el desbordamiento que se producía al convertir de BF16 a FP16 (pico residual documentado de 8633). No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO). La innovación principal de este paquete es la compilación reproducible a `.om` con workspace único compartido entre los siete modelos, más la preservación bit-exacta de resultados entre ejecuciones.

## Capacidades

- Reconocimiento automatico del habla multilingüe en 14 idiomas (ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh).
- Generación de timestamps nativos a nivel de palabra con resolución de 10 ms y 80 ms.
- Transcripción determinista bit-exacta en ejecuciones repetidas.
- Inferencia en tiempo real (2.0x–2.6x) sobre Ascend 310B1.
- Ejecución en hardware de borde de bajo consumo (OrangePi AIpro 20T).
- Precisión verificada: coincidencia token-exacta del 100% frente a PyTorch FP32 en muestras FLEURS `en` y `zh`, y carácter-exacta del 100% en `ja`.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas en tiempo real: el modelo procesa audio a 2.0x–2.6x tiempo real en un OrangePi AIpro, lo que permite transcribir streams de micrófono con latencia contenida y timestamps de palabra para alinear notas.
- Subtitulado automático multilingüe: los timestamps nativos de 10 ms permiten generar ficheros SRT/VTT con sincronización precisa en cualquiera de los 14 idiomas soportados, sin necesidad de un alineador externo.
- Procesamiento de vídeo en el borde: el caso medido de un vídeo chino de 5 minutos a 2.21x demuestra viabilidad para indexar archivos audiovisuales en dispositivos sin GPU dedicada.
- Despliegue en entornos con restricciones de consumo energético: al ejecutarse sobre Ascend 310B1 con 5.31 GiB de NPU, encaja en cajas industriales o dispositivos IoT donde una GPU NVIDIA no es viable.
- Transcripción de centros de llamadas con soberanía de datos: al ser Apache 2.0 y ejecutarse en hardware local, permite mantener el audio dentro de la infraestructura propia sin enviarlo a la nube.
- Investigación en ASR de bajo nivel: el repositorio de reproducibilidad (export_onnx.py, compile_om.sh) permite recompilar para otros SoC Ascend y estudiar el pipeline FastConformer+GQA en hardware no NVIDIA.
- Generación de corpus anotados con timestamps: la cabeza de alineamiento en NumPy facilita extraer alineaciones palabra-audio para entrenar o evaluar otros sistemas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Velocidad en 310B1 | 2.0x–2.6x tiempo real (incluyendo timestamps nativos de 10 ms) |
| Vídeo chino de 5 min | 2.21x tiempo real |
| Latencia por token | 53.5–54.6 ms/token |
| Precisión vs PyTorch FP32 (FLEURS en) | 100% token-exacto |
| Precisión vs PyTorch FP32 (FLEURS zh) | 100% token-exacto |
| Precisión vs PyTorch FP32 (ja) | 100% carácter-exacto |
| Determinismo | bit-exacto en repeticiones |
| Memoria NPU | 5.31 GiB |

No se han publicado resultados de benchmarks estándar (WER en LibriSpeech, Common Voice, etc.) en la información disponible.

## Requisitos de hardware

- NPU: Huawei Ascend 310B1 con CANN 8.5.0 (probado en OrangePi AIpro 20T con HDK 25.2.0).
- Memoria NPU: 5.31 GiB (4072.3 MB de pesos + 1360.4 MB de workspace compartido entre los 7 modelos `.om`).
- GPU: no aplica; los binarios `.om` son específicos de Ascend. Para otros chips Ascend es necesario recompilar con `export_onnx.py` y `compile_om.sh` ajustando `SOC_VERSION`.
- No cabe en GPU de consumo (RTX 4090, etc.) en este formato; para esas GPUs habría que usar el modelo base CohereLabs/cohere-transcribe-2.0 en PyTorch/ONNX.
- Despliegue: ACL (Ascend Computing Language) mediante `acl_cohere.py`; requiere `source /usr/local/Ascend/ascend-toolkit/set_env.sh`.
- Throughput/latencia: 53.5–54.6 ms/token y 2.0x–2.6x tiempo real según la métrica del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Hardware |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-ascend310b1 (este) | ~2B | no disponible | 14 | Apache 2.0 | Ascend 310B1 |
| CohereLabs/cohere-transcribe-2.0 (base) | ~2B | no disponible | 14 | Apache 2.0 | GPU/CPU (PyTorch) |
| Whisper large-v3 | ~1.55B | 30 s de audio | ~99 | MIT | GPU/CPU |
| NVIDIA Parakeet-TDT | ~0.6B | no disponible | principalmente en | CC-BY-4.0 | GPU NVIDIA |

La comparación con Whisper large-v3 y Parakeet-TDT se ofrece como referencia de categoría; no se dispone de datos de WER comparativos en la información proporcionada. La ventaja diferencial de este paquete es la ejecución sobre Ascend 310B1, algo que ninguno de los alternativos soporta de forma nativa.

## Limitaciones y advertencias

- Los binarios `.om` están compilados exclusivamente para `soc_version=Ascend310B1` con CANN 8.5.0; no funcionan en otras NPU Ascend ni en GPU sin recompilación.
- El paquete depende de la cadena de herramientas CANN y del HDK 25.2.0; versiones distintas pueden romper la compatibilidad.
- No se documentan sesgos conocidos del modelo base en la información disponible; al ser un derivado de Cohere Transcribe 2.0, hereda los sesgos de su dataset de entrenamiento (no detallado).
- Riesgo de alucinación inherente a los sistemas ASR en audio con ruido, acentos no representados o idiomas con pocos datos; no se aportan métricas de WER para cuantificarlo.
- La cobertura lingüística se limita a los 14 idiomas listados; no se garantiza calidad en otros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de las dependencias CANN para uso comercial.
- La cabeza de timestamps en NumPy puro se ejecuta en CPU, lo que puede convertirse en cuello de botella en despliegues de muy alta concurrencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pupa-880/cohere-transcribe-2.0-ascend310b1
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio de código y reproducibilidad: https://github.com/pupa880/orangepi-ascend310b-asr/tree/main/cohere-transcribe-2
