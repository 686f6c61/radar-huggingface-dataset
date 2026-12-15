# Valeriy-P/gigaam-dev-onnx

## Resumen

GigaAM-Dev ONNX es un paquete de inferencia en formato ONNX del modelo de reconocimiento automático del habla (ASR) GigaAM-Dev, un ajuste fino de la cabeza RNN-T del modelo GigaAM v4 desarrollado por ai-sage. El fine-tune original es obra de alesha-pro y esta conversión a ONNX la firma Valeriy-P. El objetivo es concreto: dictado en ruso en el que los términos de IT e inteligencia artificial, nombres de modelos y herramientas de línea de comandos se transcriben en alfabeto latino ("Claude Code", "GitHub Actions", "vLLM") en lugar de como cirílico deformado.

El modelo sigue la arquitectura RNN-T end-to-end de GigaAM v4 (encoder acústico con proyección acústica, red de predicción LSTM y red conjunta) y se distribuye como tres grafos ONNX: encoder cuantizado a int8 en sus MatMul, y decoder y joint en fp32. El repositorio ocupa 242,3 MiB y está pensado para ejecutarse en Android mediante ONNX Runtime dentro de la aplicación Hex RU, con decodificación greedy portada a Kotlin.

Su relevancia radica en que cubre un nicho poco atendido: dictado técnico en ruso con preservación de terminología en latín, todo con licencia MIT y ejecutable en un teléfono. El encoder es byte a byte idéntico al de GigaAM v4 y GigaAM-Dev 10K, de modo que la app puede reutilizar archivos ya descargados y solo cambian el decoder y el joint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T end-to-end (encoder acústico + red de predicción LSTM + red conjunta), exportada a ONNX opset 20 |
| Parametros totales | No disponible en la información proporcionada (el fine-tune entrena 1.581.505 parámetros de 8 tensores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; el tamaño de ventana de audio no se especifica) |
| Tipos de cuantizacion | Encoder: int8 dinámico (QUInt8, per-channel, solo MatMul); decoder y joint: fp32 |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.onnx`, `joint.onnx`) más `vocab.txt` y `config.json` |

## Arquitectura y entrenamiento

El modelo es un sistema ASR RNN-T (Recurrent Neural Network Transducer) heredado de GigaAM v4. El encoder recibe `audio_signal` f32 de forma `[B, 64, T]` y `length` i64 `[B]`, y produce `encoded` f32 `[B, 768, T']` y `encoded_len` i32 `[B]`. La red de predicción (decoder) recibe el token anterior `x` i64 `[B, 1]` y los estados `h.1`/`c.1` f32 `[1, B, 320]`, y devuelve `dec` f32 `[B, 1, 320]` junto con los nuevos estados. La red conjunta combina `enc` f32 `[B, 768, 1]` y `dec` f32 `[B, 320, 1]` para producir `joint` f32 `[B, 1, 1, 1025]`. El vocabulario contiene 1024 piezas SentencePiece con `▁` para el espacio, más el token `<blk>` en la posición 1024. La configuración declara `features_size` 64, `subsampling_factor` 4 y `max_tokens_per_step` 10.

El fine-tune original de alesha-pro entrenó únicamente 8 tensores de la red de predicción y de las proyecciones de la red conjunta (`pred.embed.weight`, `pred.lstm.0.Wx`, `pred.lstm.0.Wh`, `pred.lstm.0.bias`, `joint.pred.weight`, `joint.pred.bias`, `joint.out.weight`, `joint.out.bias`), en total 1.581.505 parámetros, con pérdida RNN-T más regularización KL hacia la cabeza v4 congelada y escalado de deltas de pesos. El encoder acústico, la proyección acústica y el tokenizador SentencePiece permanecieron congelados. Los datos de entrenamiento son 100 % sintéticos: 18.016 enunciados (unas 21 horas) generados con Silero V5 CIS Base con 18 voces sintéticas, mezclando terminología IT/AI, inflexiones del ruso y habla cotidiana.

La conversión a ONNX se realizó con `torch.onnx.export(..., dynamo=True, opset_version=20)` y cuantización dinámica del encoder con `onnxruntime.quantization.quantize_dynamic(weight_type=QUInt8, op_types_to_quantize=["MatMul"], per_channel=True)`. El preprocesador de características no está incluido en el repositorio: se usa el `gigaam_v4.onnx` de 44 KB de onnx-asr, empaquetado en el APK de Hex RU. La decodificación es greedy, mediante un port a Kotlin de `GigaamV2Rnnt` de onnx-asr.

## Capacidades

- Reconocimiento automático del habla en ruso con salida de texto.
- Transcripción de terminología técnica de IT e IA en alfabeto latino (nombres de modelos, herramientas CLI, servicios) en lugar de transliteración cirílica.
- Decodificación RNN-T greedy con estados LSTM explícitos (`h`/`c`) para streaming por pasos.
- Ejecución en dispositivo (Android) con ONNX Runtime, sin dependencia de servidor.
- Manejo de vocabulario SentencePiece de 1024 piezas más token de blanco.
- No dispone de soporte de tool calling, agentes, visión, audio de entrada distinto al reconocimiento ni modo de razonamiento: es un modelo ASR puro.

## Casos de uso

- Dictado técnico en Android: la app Hex RU transcribe voz a texto en ruso manteniendo "Claude Code", "GitHub Actions" o "vLLM" en latín, adecuado porque el fine-tune se entrenó específicamente con terminología IT/AI sintética.
- Documentación de reuniones de desarrollo: transcribir notas de voz de ingenieros rusohablantes donde aparecen nombres de librerías y comandos, evitando correcciones manuales posteriores.
- Asistentes de voz para desarrolladores: integrar el modelo en un teclado o asistente que inserte comandos y rutas en el editor, aprovechando que el encoder int8 de 246 MB cabe en memoria de un móvil.
- Subtitulado de tutoriales técnicos en ruso: procesar audio de vídeos de programación con vocabulario especializado, usando los tres grafos ONNX en un pipeline local.
- Sistemas de búsqueda por voz en herramientas internas: indexar notas habladas sobre infraestructura donde los nombres de servicios deben quedar literales para búsquedas exactas.
- Aplicaciones de accesibilidad en ruso para entornos técnicos: dictado en movilidad para ingenieros que necesitan registrar incidencias con nombres de modelos y comandos.
- Evaluación comparativa de ASR en dominio técnico: servir como referencia de un modelo ajustado con datos sintéticos frente a GigaAM v4 estándar en pruebas de precisión sobre terminología latina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los benchmarks del fine-tune son trabajo de alesha-pro y remite a su tarjeta como descripción autoritativa, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM/almacenamiento: 242,3 MiB en disco para los tres grafos ONNX más vocabulario y configuración; el encoder int8 ocupa 246.693.030 bytes, el decoder 4.604.445 bytes y el joint 2.714.634 bytes.
- GPU recomendadas: no disponible; el modelo está orientado a CPU y a ejecución en Android con ONNX Runtime.
- Cabe en GPU de consumo y en móviles Android: el diseño int8 del encoder y los grafos pequeños de decoder y joint permiten ejecución en dispositivo.
- Opciones de despliegue: ONNX Runtime (incluido el port Kotlin de `GigaamV2Rnnt` usado en Hex RU), onnx-asr de Ilya Stupakov con el preprocesador `gigaam_v4.onnx` de 44 KB, y conversión desde los GGUF originales mediante `tools/gigaam-dev-onnx/convert.py --variant dev`.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-Dev ONNX (este) | No disponible (fine-tune de 1.581.505 parámetros sobre GigaAM v4) | No disponible | No disponible | MIT | Hugging Face, 242,3 MiB |
| GigaAM v4 ONNX (`Valeriy-P/gigaam-v4-onnx`) | No disponible | No disponible | No disponible | MIT (según repositorio) | Hugging Face; encoder idéntico byte a byte |
| GigaAM-Dev 10K ONNX (`Valeriy-P/gigaam-dev-10k-onnx`) | No disponible | No disponible | No disponible | MIT (según repositorio) | Hugging Face; encoder idéntico byte a byte |
| GigaAM-Dev GGUF (`alesha-pro/GigaAM-Dev-GGUF`) | No disponible | No disponible | No disponible | No disponible | Hugging Face, formato GGUF Q8_0 |

Los tres modelos ONNX comparten el mismo encoder int8 (SHA-256 `7d9a91d04c996e65f18faeaf3e8d9290b0a9e0fe1a75585b3741c3bdb687eed9`) y difieren solo en decoder y joint, lo que facilita el intercambio en la app Hex RU.

## Limitaciones y advertencias

- Solo soporta ruso; no hay capacidades multilingües declaradas.
- El entrenamiento es 100 % sintético (18.016 enunciados, ~21 horas, 18 voces de Silero V5 CIS Base), por lo que la generalización a acentos, ruido real y vocabulario fuera del dominio IT/AI puede degradarse.
- Riesgo de alucinación y errores de transcripción en audio con ruido o solapamiento de hablantes, propio de los modelos RNN-T con decodificación greedy.
- El fine-tune solo modificó 8 tensores; cualquier término técnico no representado en los datos sintéticos se transcribirá como lo haría GigaAM v4 estándar.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero la tarjeta autoritativa del fine-tune es la de alesha-pro y conviene verificarla antes de producción.
- El preprocesador de características no está en el repositorio: es obligatorio usar `gigaam_v4.onnx` de onnx-asr o el empaquetado en Hex RU.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente sin validación comunitaria extensa.
- No incluye benchmarks publicados en el repositorio; no hay evidencia numérica de mejora frente a GigaAM v4 en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Valeriy-P/gigaam-dev-onnx
- Modelo base GigaAM v4: https://huggingface.co/ai-sage/GigaAM-v4
- Fine-tune GGUF original: https://huggingface.co/alesha-pro/GigaAM-Dev-GGUF
- GigaAM v4 ONNX: https://huggingface.co/Valeriy-P/gigaam-v4-onnx
- GigaAM-Dev 10K ONNX: https://huggingface.co/Valeriy-P/gigaam-dev-10k-onnx
- Proyecto Hex RU: https://github.com/pecherskiy-v/hex
- onnx-asr: https://github.com/istupakov/onnx-asr
- Conversión ONNX de referencia de GigaAM v4: https://huggingface.co/istupakov/gigaam-v4-onnx
