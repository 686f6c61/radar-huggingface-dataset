# transcribe-srt/gigaam-multilingual-v2-rnnt-streaming-int8

## Resumen

`gigaam-multilingual-v2-rnnt-streaming-int8` es una exportación ONNX en streaming del modelo oficial GigaAM-Multilingual-v2 de SberDevices / Sber AI, preparada por el autor `transcribe-srt`. No se trata de una release oficial de GigaAM: es un bundle derivado del checkpoint oficial con cabecera RNN-T end-to-end, cuantización INT8 del paso de encoder y grafos de streaming con cachés de estado, pensado para ejecución en CPU con ONNX Runtime.

El modelo resuelve transcripción automática de voz (ASR) multilingüe en modo streaming, con una ventana de contexto futuro de 640 ms y condicionamiento por idioma mediante un vector de idioma. Cubre 21 idiomas, con foco en ruso y lenguas de su entorno (kazajo, kirguís, uzbeco, tártaro, bashkir, etc.) además de inglés, español, francés, alemán, italiano, neerlandés, polaco, portugués, rumano y otros.

Es relevante ahora porque ofrece una alternativa compacta (~770 MiB en nueve ficheros) para ASR en tiempo real en entornos sin GPU, con licencia MIT heredada del modelo base y verificación de integridad mediante SHA-256. El bundle no incluye aplicación de inferencia: requiere un runtime de streaming compatible con el manifiesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (Transducer) con cabecera end-to-end y condicionamiento por idioma; grafos ONNX de streaming con cachés de encoder |
| Parametros totales | No disponible (el bundle ocupa 807.192.165 bytes, ~770 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto futuro de 160, 320 o 640 ms (los grafos exportados usan 640 ms) |
| Tipos de cuantizacion | INT8 en el paso de encoder (`stream_step.int8.onnx`); el exportador también genera una variante FP32 no publicada |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | ONNX (con sidecar `.onnx.data` externo), manifiesto JSON/YAML, tokenizador SentencePiece (`tokenizer.model`) y vocabulario |

## Arquitectura y entrenamiento

El modelo base `ai-sage/GigaAM-Multilingual-v2` es un sistema ASR end-to-end con arquitectura RNN-T (Transducer), desarrollado por SberDevices / Sber AI. Emplea una cabecera end-to-end y condicionamiento por idioma mediante un vector de idioma que el runtime de streaming selecciona de forma automática o explícita. La exportación de `transcribe-srt` genera grafos de streaming con estado: un frontend log-mel en streaming (`stream_frontend.onnx`), un paso de encoder cuantizado a INT8 (`stream_step.int8.onnx` más su sidecar de inicializadores externos de ~779 MB) y la cabecera RNN-T compuesta por decoder (`e2e_decoder.onnx`), joint (`e2e_joint.onnx`), tokenizador y vocabulario.

La cuantización INT8 se realizó con la herramienta propia `transcribe-srt-quantizer`, escrita en Rust (Rust 1.95+), directamente desde el checkpoint oficial, sin exportaciones ONNX de terceros. El bundle publicado contiene únicamente los nueve ficheros INT8 de runtime; el exportador también produce un paso de encoder FP32 y un JSON de procedencia que no se incluyen en el repositorio. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Transcripción automática de voz multilingüe en streaming con latencia controlada por el contexto futuro (640 ms en esta exportación).
- Reconocimiento en 21 idiomas, con especial cobertura de ruso y lenguas de Eurasia (kazajo, kirguís, uzbeco, tártaro, bashkir, etc.) además de inglés, español, francés, alemán, italiano, neerlandés, polaco, portugués y rumano.
- Condicionamiento explícito o automático de idioma mediante vector de idioma.
- Estado persistente entre fragmentos de audio mediante cachés de encoder, adecuado para audio continuo.
- Ejecución en CPU con ONNX Runtime gracias a la cuantización INT8 del encoder.
- No dispone de tool calling, capacidades de agente, visión ni audio generativo: es exclusivamente ASR.

## Casos de uso

- Subtitulado en tiempo real de vídeo o streaming: el bundle mantiene estado entre fragmentos y produce transcripciones incrementales con 640 ms de contexto futuro, suficiente para generar subtítulos con latencia baja en CPU.
- Transcripción de reuniones y llamadas en entornos sin GPU: el tamaño de ~770 MiB y la cuantización INT8 permiten desplegar el modelo en servidores modestos o portátiles.
- Atención al cliente con transcripción en vivo: el condicionamiento por idioma permite fijar el idioma de la conversación y evitar errores de detección en intervenciones cortas.
- Procesado por lotes de archivos de audio multilingües: el soporte de 21 idiomas cubre catálogos con contenido mixto (ruso, inglés, español, lenguas túrquicas) sin cambiar de modelo.
- Integración en pipelines de transcripción offline con verificación de integridad: los SHA-256 incluidos permiten validar los ficheros antes de desplegar en producción.
- Aplicaciones de accesibilidad (subtítulos para personas con discapacidad auditiva) en dispositivos de bajo consumo, aprovechando la ejecución CPU-only de ONNX Runtime.
- Investigación en ASR multilingüe de bajo coste: el bundle reproducible (con instrucciones de exportación) sirve como base para experimentos de cuantización y streaming.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU; el bundle ocupa ~770 MiB en disco y requiere RAM adicional para las cachés de streaming y el sidecar de inicializadores (~779 MB).
- GPU recomendadas: no disponibles; el bundle está orientado a ONNX Runtime en CPU.
- Cabe en consumer GPU: no se especifica; al ser un modelo de ~770 MiB en INT8, podría ejecutarse en GPU con ONNX Runtime, pero no hay datos publicados de rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime con un runtime de streaming que entienda el manifiesto (`multilingual_v2_rnnt_dynamic.streaming.json`/`.yaml`); no es compatible con scripts de serving estándar de GigaAM ni con exportaciones ONNX genéricas por lotes.
- Latencia y throughput estimados: no disponibles. La latencia mínima está acotada por el contexto futuro de 640 ms configurado en los grafos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gigaam-multilingual-v2-rnnt-streaming-int8 | No disponible (~770 MiB en disco) | 640 ms de contexto futuro | No disponible | MIT | Hugging Face, 0 descargas |
| ai-sage/GigaAM-Multilingual-v2 (base) | No disponible | No disponible | No disponible | MIT | Hugging Face (oficial) |
| GigaAM-v4 (mencionado en la model card) | No disponible | No disponible | No disponible | No disponible | No disponible en la información |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas para realizar una comparativa cuantitativa.

## Limitaciones y advertencias

- No es una release oficial de GigaAM ni está afiliada, patrocinada o avalada por SberDevices / Sber AI.
- La cuantización INT8 sacrifica algo de precisión a cambio de tamaño y velocidad en CPU.
- La detección automática de idioma es una sugerencia, no una garantía; conviene fijar un idioma explícito en audio mixto o fragmentos cortos.
- El bundle es más grande (~770 MiB) y consume más RAM que GigaAM-v4.
- Los nueve ficheros forman una unidad: deben mantenerse juntos con los nombres sin cambios; el sidecar `.onnx.data` es obligatorio.
- No incluye aplicación de inferencia; requiere un runtime de streaming compatible con el manifiesto, no scripts de serving estándar de GigaAM.
- No se registraron hashes del snapshot de origen; la verificación debe hacerse contra `SHA256SUMS`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No hay datos publicados de benchmarks, sesgos conocidos ni evaluación de alucinaciones para esta exportación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/transcribe-srt/gigaam-multilingual-v2-rnnt-streaming-int8
- Modelo base oficial: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Repositorio del exportador/cuantizador: https://github.com/zxkr/transcribe-srt
- Documentación de exportación: https://github.com/zxkr/transcribe-srt/blob/main/docs/MODEL-EXPORT.md
