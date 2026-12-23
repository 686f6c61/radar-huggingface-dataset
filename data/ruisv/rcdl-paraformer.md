# ruisv/rcdl-paraformer

## Resumen
`ruisv/rcdl-paraformer` es un paquete de modelos compilados de reconocimiento automático de voz (ASR) para el NPU de los SoC Rockchip RK3588 y RK3588S, derivado del modelo upstream Paraformer-large en chino de FunASR (`iic/speech_paraformer-large-contextual_asr_nat-zh-cn-16k-common-vocab8404`). No es un modelo nuevo: son los pesos de Paraformer-large exportados y compilados en tres etapas (encoder, predictor y decoder) en formato `.rknn` (para `librknnrt` 2.3.2) y `.rnpu` (para el runtime NPU propio de RCDL), en precisión fp16.

El objetivo es ejecutar ASR en placa sin dependencias de FunASR, sin exportación ONNX y sin `rknn-toolkit2` en tiempo de ejecución: basta el driver `rknpu` del kernel de la imagen de placa. El repositorio ocupa 1,9 GB e incluye dos ventanas de inferencia (24 s y 6 s) para ajustar la latencia según la duración de la locución.

Es relevante para desarrolladores de sistemas embebidos que necesitan transcripción de mandarín de baja latencia en dispositivos edge con NPU de 6 TOPS, con mediciones reales publicadas sobre RK3588S y licencia permisiva con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paraformer-large no autorregresivo (encoder SANM, predictor CIF y decoder), compilado para NPU Rockchip RK3588/RK3588S |
| Parametros totales | No disponible (tamaños de fichero: encoder 318,4 MB `.rknn` / 356,7 MB `.rnpu`; predictor 2,3 MB / 1,5 MB; decoder 118,3 MB / 135,8 MB en fp16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana fija de 24 s (400 tramas LFR, hasta 100 tokens) o ventana de 6 s (100 tramas, 40 tokens) con los ficheros `_t100` |
| Tipos de cuantizacion | fp16 (todas las etapas) |
| Idiomas soportados | Chino (zh), mandarín |
| Licencia | FunASR Model License (`funasr-model-license`), redistribuible incluso comercialmente con atribución |
| Formato de pesos | `.rknn` (runtime `librknnrt`) y `.rnpu` (runtime NPU de RCDL); vocabulario en `paraformer_tokens_8404.json` y estadísticas CMVN en `paraformer_am.mvn` |

## Arquitectura y entrenamiento
Paraformer-large es un modelo ASR no autorregresivo: un encoder SANM que transforma características acústicas en representaciones, un predictor CIF (continuous integrate-and-fire) que estima pesos por trama y genera los embeddings acústicos, y un decoder que produce logits sobre un vocabulario de 8404 tokens. El pipeline de entrada se ejecuta en CPU dentro de RCDL: Kaldi fbank, LFR 7/6, CMVN, integración CIF entre predictor y decoder, y decodificación argmax.

Los detalles de entrenamiento del modelo upstream (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La innovación de este repositorio es de despliegue, no de entrenamiento: compilación de las tres etapas a fp16 para el NPU de RK3588 con `rknn-toolkit2` 2.3.2 y con el compilador propio de RCDL, más una variante de ventana corta (`_t100`) que reduce la latencia en locuciones breves seleccionando dinámicamente la ventana más pequeña que cabe.

## Capacidades
- Reconocimiento automático de voz en mandarín (transcripción de audio de 16 kHz a texto).
- Ventana fija de hasta 24 s por llamada (400 tramas LFR, hasta 100 tokens) y ventana opcional de 6 s (100 tramas, 40 tokens) con los ficheros `_t100`.
- Ejecución íntegra en NPU de RK3588/RK3588S sin `librknnrt` en el caso de los ficheros `.rnpu`, usando solo el driver `rknpu` del kernel.
- Dos backends intercambiables mediante la variable de entorno `RCDL_OPEN_NPU=1`, que sustituye automáticamente cada ruta `.rknn` por su `.rnpu` homónimo.
- Sin soporte de tool calling, agentes, visión ni audio generativo: es un modelo ASR puro.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso
- Asistentes de voz en placa: con la ventana de 6 s, una locución de 2,7–3,9 s se transcribe en 109–136 ms con el runtime `.rnpu` y 153–178 ms con `librknnrt`, lo que permite un bucle de reconocimiento de comandos en tiempo real sobre un RK3588S.
- Transcripción de comandos cortos en dispositivos IoT: la ventana `_t100` evita pagar el coste de una ventana de 24 s para una orden de un segundo, reduciendo la latencia de extremo a extremo del asistente de voz de 1,84 s a 1,23 s (`.rknn`) y 1,02 s (`.rnpu`).
- Subtitulado o dictado offline en mandarín: el modelo procesa locuciones de hasta 24 s sin conexión a la nube, con el vocabulario de 8404 tokens incluido en el repositorio.
- Sistemas de atención al cliente en kioscos con SoC Rockchip: integración en pipelines C++17/Python de RCDL con NPU, RGA y VPU en un flujo sin copias.
- Verificación de calidad de TTS: el autor documenta que una frase sintetizada por `rcdl-matcha-tts` se transcribe de vuelta a su propio texto, útil como test de regresión de un pipeline de voz completo.
- Validación de pipelines de ASR en producción: las cuatro muestras de referencia de AISHELL-1 producen transcripciones idénticas carácter por carácter a las de FunASR, lo que sirve como prueba de conformidad al migrar de CPU a NPU.

## Benchmarks y rendimiento

| Prueba (RK3588S, fp16) | Ventana 24 s | Ventana 6 s |
|---|---|---|
| `.rknn`, librknnrt 2.3.2 | 605–656 ms | 153–178 ms |
| `.rnpu`, runtime de RCDL | 401–436 ms | 109–136 ms |

Mediciones adicionales publicadas en la model card:
- Una locución de 2,7–3,9 s a texto: 0,76 s, de los cuales 0,50 s corresponden al encoder.
- Con un solo núcleo NPU de RK3588S a frecuencias fijas: encoder 339,8 ms por llamada y decoder 51,8 ms.
- Las cuatro muestras de referencia de AISHELL-1 dan el mismo texto en ambas ventanas y coinciden con FunASR.
- En un clip de LibriSpeech en inglés de 5,9 s, la ventana de 6 s transcribió "we are" donde la de 24 s dio "we're" (la referencia dice "we are"), por efecto del relleno de ceros tras la locución.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER agregado) en la información disponible.

## Requisitos de hardware
- NPU: Rockchip RK3588 o RK3588S (el repositorio está compilado específicamente para esa plataforma; no hay builds para otras NPU).
- VRAM/RAM: no disponible como cifra de memoria; los ficheros suman 318,4 + 2,3 + 118,3 MB en `.rknn` y 356,7 + 1,5 + 135,8 MB en `.rnpu` para la ventana de 24 s, más 311,1 + 1,7 + 117,4 MB (`.rknn`) y 322,8 + 1,5 + 122,1 MB (`.rnpu`) para la de 6 s.
- No cabe en GPU de consumo tipo RTX 4090 ni en A100/H100: los formatos `.rknn` y `.rnpu` solo los carga el runtime de Rockchip o el de RCDL.
- Despliegue: librería RCDL (C++17/Python), clase `ParaformerAsr` y `ParaformerAsr.from_files`; requisitos de versión: RCDL 0.3.0 o superior para `.rnpu` y 0.9.0 o superior para la selección automática de ventana con los ficheros `_t100`.
- Software de placa: `librknnrt` 2.3.2 y driver NPU 0.9.8 para la ruta `.rknn`; solo el driver `rknpu` del kernel para la ruta `.rnpu`.
- Latencia y throughput: ver la tabla de benchmarks; el coste es fijo por ventana, de modo que una orden corta cuesta lo mismo que una frase larga salvo que se use la ventana de 6 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ruisv/rcdl-paraformer` | No disponible (3 etapas fp16, ~439 MB en `.rknn`) | 24 s o 6 s por llamada | FunASR Model License | Solo NPU RK3588/RK3588S |
| Paraformer-large upstream (`iic/speech_paraformer-large-contextual_asr_nat-zh-cn-16k-common-vocab8404`) | No disponible | No disponible en la información proporcionada | FunASR Model License | ModelScope, ejecutable con FunASR en CPU/GPU |
| `ruisv/rcdl-matcha-tts` | No disponible | No disponible | No disponible | NPU RK3588, tarea TTS (complementario, no comparable en ASR) |

No se dispone de datos de parámetros ni de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias
- Solo reconoce mandarín: el vocabulario de 8404 tokens y el entrenamiento upstream están orientados a chino; el ejemplo de LibriSpeech en inglés muestra transcripciones aproximadas.
- El encoder interpreta el relleno de ceros posterior a la locución como audio, por lo que una ventana más corta puede alterar la transcripción cuando el relleno era relevante.
- La ventana es fija: una orden de un segundo cuesta lo mismo que una frase de 24 s si no se usan los ficheros `_t100`.
- Una locución que agota los 40 tokens de la ventana corta se reprocesa en la ventana larga, lo que añade latencia en ese caso.
- Dependencia de hardware muy específica: los ficheros `.rknn` y `.rnpu` no son portables a otras NPU ni a GPU.
- Riesgo de alucinación y errores de transcripción propio de un modelo ASR; no se han publicado tasas de WER agregadas en la información disponible.
- Licencia FunASR Model License: permite uso, copia, modificación y redistribución, incluso comercial, siempre que se conserven la fuente, los autores y el nombre del modelo; conviene revisar el texto completo antes de su integración en producto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no figura en la tabla de benchmarks de RCDL: el soporte comunitario es mínimo.

## Enlaces
- Hugging Face: https://huggingface.co/ruisv/rcdl-paraformer
- Modelo upstream en ModelScope: https://modelscope.cn/models/iic/speech_paraformer-large-contextual_asr_nat-zh-cn-16k-common-vocab8404
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentación del runtime NPU de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Licencia FunASR: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
- Modelo TTS relacionado: https://huggingface.co/ruisv/rcdl-matcha-tts
