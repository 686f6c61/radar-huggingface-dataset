# REasad/sensevoice-small-drama-v6-onnx-int8

## Resumen

`sensevoice-small-drama-v6-onnx-int8` es un paquete de reconocimiento automático del habla (ASR) en chino e inglés orientado a CPU, publicado por el usuario REasad sobre el modelo base `iic/SenseVoiceSmall` de FunASR. Reúne en un único repositorio tres modelos exportados a ONNX en cuantización int8: el ASR SenseVoiceSmall ajustado para dominios de ficción y diálogo dramático, un detector de actividad de voz (FSMN-VAD) y un extractor de embeddings de hablante para diarización (CAM++).

El ajuste fino `v6` congela las primeras capas del encoder y entrena sobre 22.800 turnos de diálogo extraídos de series y dramas, validando con 1.200 turnos. Es relevante porque permite ejecutar un pipeline completo de transcripción + segmentación + diarización en CPU con tan solo 258 MB de pesos, lo que lo hace idóneo para entornos sin GPU o con presupuestos de memoria muy restringidos.

La licencia declarada es Apache 2.0, heredada de los componentes de partida, y el repositorio ocupa aproximadamente 0,3 GB. No se han publicado comparativas de rendimiento con otros modelos ni benchmarks de hardware en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-based ASR (SenseVoiceSmall, FunASR) + FSMN-VAD + CAM++ para diarizacion; exportado a ONNX (opset 17) |
| Parametros totales | 234,14 M aproximadamente en SenseVoiceSmall (12,71 M congelados + 221,29 M entrenables); FSMN-VAD y CAM++ con tamanos no detallados en parametros (0,49 MB y 27,27 MB en int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX quantizado); no se incluye variante FP16 en este repositorio |
| Idiomas soportados | Chino (zh) e ingles (en); el BPE del tokenizador cubre chino, japones, yue (cantonés), ingles y coreano |
| Licencia | Apache 2.0 (siguiendo las licencias upstream de SenseVoiceSmall, FSMN-VAD y CAM++) |
| Formato de pesos | ONNX cuantizado a int8 (`model.quant.onnx`), con BPE, tokens, `am.mvn`, `config.yaml` y `configuration.json` |

## Arquitectura y entrenamiento

El componente principal es SenseVoiceSmall de FunASR exportado a ONNX y cuantizado a int8. El ajuste `v6` congela las capas iniciales (hasta `encoders.2`, 12,71 M de parámetros) y entrena el resto (221,29 M) sobre un conjunto de 22.800 turnos de diálogo de series/dramas, con 1.200 turnos de validación. Se entrenó 4 épocas con `lr = 2e-5` durante 1.416,47 s. El mejor checkpoint (época 3, evaluado con 200 muestras de validación) alcanzó `train_loss = 5,0283`, CER del 6,83 % (frente al 9,75 % de `v5`), precisión de emoción del 60,5 % y coincidencia de puntuación final del 100 %.

Complementan al ASR dos componentes cuantizados a int8: FSMN-VAD (0,49 MB) para detección de voz y segmentación temporal, y CAM++ (27,27 MB) para extracción de embeddings de hablante con fines de diarización. La cuantización int8 reduce el paquete de 923,40 MB en FP32 a 258,10 MB. No se distribuye variante FP16 para GPU en este repositorio y no hay informes de paridad entre hardware para `v6` (solo se registró una ejecución anterior en un export antiguo).

## Capacidades

- Reconocimiento automático del habla en chino e inglés, optimizado para diálogo de series y doblaje.
- Detección de actividad de voz (VAD) mediante FSMN-VAD para segmentar audio.
- Diarización de hablantes mediante embeddings CAM++.
- Reconocimiento de emoción en el audio (etiqueta de emoción, con precisión de validación del 60,5 %).
- Coincidencia de puntuación final de frase (100 % en validación).
- Ejecución en CPU sin GPU gracias a la cuantización int8 y ONNX Runtime (`CPUExecutionProvider`).
- Compatible con el flujo estándar de `huggingface_hub.snapshot_download` y `onnxruntime.InferenceSession`.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modos de razonamiento extendido.

## Casos de uso

- Transcripción de series y dramas en chino e inglés: el ajuste sobre 22.800 turnos de diálogo mejora la cobertura de giros conversacionales y puntuación de cierre en comparación con `v5`.
- Doblaje y subtitulado: la combinación ASR + VAD + CAM++ permite generar transcripciones con marcas de hablante en un único pipeline ejecutado en CPU.
- Análisis de guiones y localización: la etiqueta de emoción y la coincidencia de puntuación final son útiles para preprocesar guiones antes de traducción o doblaje.
- Procesado offline de archivos de audio largos en servidores sin GPU, donde el paquete de 258 MB cabe en memoria y se ejecuta con ONNX Runtime en CPU.
- Integración en aplicaciones de escritorio o embebidas mediante `onnxruntime` y `huggingface_hub`, sin dependencias de CUDA.
- Generación de transcripciones con separación de hablantes para resúmenes de reuniones o entrevistas en entornos con recursos limitados.
- Prototipado rápido de investigación sobre ASR en dominio dramático con pesos ya cuantizados.

## Benchmarks y rendimiento

Tomados de `train_meta.json` en la validación del ajuste `v6` (200 muestras):

| Metrica | v5 | v6 (best epoch 3) |
|---|---|---|
| CER (%) | 9,75 | 6,83 |
| Precision de emocion (%) | 47,0 | 60,5 |
| Coincidencia puntuacion final (%) | No disponible | 100,0 |
| train_loss | No disponible | 5,0283 |

No se han publicado comparaciones con modelos de referencia externos ni resultados de throughput o latencia.

## Requisitos de hardware

- VRAM no aplica en este paquete: es una exportación int8 para CPU con ONNX Runtime.
- RAM estimada: aproximadamente 258 MB en disco y algo más en memoria al cargar las sesiones (SenseVoice 229,62 MB, CAM++ 27,27 MB, FSMN-VAD 0,49 MB).
- GPU no requerida; opciones de despliegue documentadas: `onnxruntime` con `CPUExecutionProvider` y descarga mediante `huggingface_hub.snapshot_download`.
- La model card sugiere `intra_op_num_threads = 2` e `inter_op_num_threads = 1` como punto de partida, ajustable segun el numero de nucleos.
- Latencia y throughput no disponibles: la model card indica que no se han registrado mediciones de paridad hardware para `v6`.
- Compatible con cualquier CPU x86/ARM con ONNX Runtime; no se incluye variante FP16 para GPU en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `REasad/sensevoice-small-drama-v6-onnx-int8` | 234,14 M aprox. (SenseVoiceSmall) + FSMN-VAD + CAM++ | No disponible | zh, en | Apache 2.0 | Tipo ONNX int8 en HF |
| `iic/SenseVoiceSmall` (base) | 234 M aprox. | No disponible | zh, en y otros (segun BPE) | Apache 2.0 (según upstream) | Peso original en HF/ModelScope |
| `FunAudioLLM/SenseVoiceSmall` | 234 M aprox. | No disponible | zh, en y otros | Apache 2.0 | Peso original en HF |
| Whisper small (OpenAI) | 244 M | 160 s segun version | Multilingue | MIT | Peso entrenado en HF |

No se dispone de comparativas de benchmark entre estas opciones en la informacion proporcionada; las diferencias se limitan a tamaño, licencia y empaquetado.

## Limitaciones y advertencias

- Sesgos no documentados en la model card; al entrenarse sobre 22.800 turnos de drama, puede comportarse de forma suboptima fuera de ese dominio.
- Riesgo de alucinacion inherente a modelos ASR cuando el audio tiene ruido o silencio prolongado; se recomienda comprobar la salida con VAD activado.
- Solo se declaran chino e ingles como idiomas objetivo; aunque el tokenizador BPE cubre japones, cantonés y coreano, no hay garantia de calidad en esos idiomas.
- Licencia Apache 2.0 heredada, pero la model card advierte explicitamente de revisar las licencias upstream de SenseVoiceSmall, FSMN-VAD y CAM++ antes de redistribucion comercial.
- No se incluye variante FP16 para GPU; para uso en acelerador habria que exportar de nuevo o cuantizar con otro esquema.
- No hay mediciones de paridad hardware ni benchmarks publicos para `v6`, lo que dificulta predecir latencia real en producción.
- El prefijo de cuantizacion int8 puede degradar la precision en audio limpio y voz fuera del dominio de drama; conviene validar con el dataset objetivo antes de desplegar.
- El tamano de contexto y la longitud maxima de audio aceptada no estan documentados en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/REasad/sensevoice-small-drama-v6-onnx-int8
- Modelo base SenseVoiceSmall (FunAudioLLM): https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Modelo base iic/SenseVoiceSmall (referencia de `base_model`): disponible en la cadena de derivacion del repositorio.
