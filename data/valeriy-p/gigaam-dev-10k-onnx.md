# Valeriy-P/gigaam-dev-10k-onnx

## Resumen

GigaAM-Dev 10K ONNX es una conversión a ONNX del fine-tune experimental GigaAM-Dev 10K de alesha-pro sobre GigaAM v4 E2E RNN-T de ai-sage, empaquetada por Valeriy-P para la aplicación de dictado en Android Hex RU. El modelo realiza reconocimiento automático del habla (ASR) en ruso con una recall reforzada de terminología técnica en alfabeto latino: nombres de librerías, paquetes y flags de CLI que un modelo genérico transcribiría erróneamente. Se entrenó con 10.000 grafías técnicas adicionales sobre la cabeza RNN-T del modelo base.

La conversión mantiene el encoder int8 (idéntico byte a byte al de GigaAM v4 y GigaAM-Dev) y deja decoder y joint en fp32, ya que son las únicas partes que el fine-tune modificó (8 tensores, 1.581.505 parámetros). El paquete completo ocupa 242,3 MiB y se ejecuta en el teléfono mediante ONNX Runtime con decodificación greedy portada a Kotlin.

Es relevante porque demuestra un flujo de trabajo reproducible de fine-tuning mínimo (solo la predicción y el joint, con regularización KL hacia la cabeza congelada) y de cuantización selectiva para ASR en dispositivos móviles, con licencia MIT y sin dependencias de nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (encoder acústico + prediction network LSTM + joint network) |
| Parametros totales | no disponible (repo de 242,3 MiB en ONNX; 1.581.505 parámetros entrenados en el fine-tune) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la entrada; features de 64 dimensiones, subsampling factor 4) |
| Tipos de cuantizacion | Encoder: int8 dinámico (QUInt8, per-channel, solo MatMul); decoder y joint: fp32 |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 20): `encoder.int8.onnx`, `decoder.onnx`, `joint.onnx`, más `vocab.txt` y `config.json` |

## Arquitectura y entrenamiento

El modelo sigue el layout RNN-T de GigaAM v4 tal como lo define onnx-asr: un encoder que recibe `audio_signal` f32 `[B, 64, T]` y `length` i64 `[B]` y produce `encoded` f32 `[B, 768, T']` y `encoded_len`; un decoder LSTM con estado `h.1`/`c.1` de dimensión 320; y un joint que combina encoder (768) y decoder (320) en una salida de 1025 clases (1024 piezas SentencePiece con `▁` para espacio, más `<blk>`). El vocabulario tiene 1024 tokens SentencePiece. El preprocesador de features no está incluido en el repo: Hex RU incluye el `gigaam_v4.onnx` de 44 KB de onnx-asr junto a los pesos.

El fine-tune de alesha-pro entrenó únicamente 8 tensores de la prediction network y las proyecciones del joint (`pred.embed.weight`, `pred.lstm.0.Wx`, `pred.lstm.0.Wh`, `pred.lstm.0.bias`, `joint.pred.weight`, `joint.pred.bias`, `joint.out.weight`, `joint.out.bias`), con pérdida RNN-T más regularización KL hacia la cabeza v4 congelada y escalado de delta de pesos. El encoder acústico, la proyección acústica y el tokenizador SentencePiece permanecieron congelados, de modo que el encoder exportado es byte-idéntico al de GigaAM v4 y GigaAM-Dev. La conversión se realizó desde dos GGUF Q8_0 fijados por revisión y SHA-256, verificando tensor a tensor que solo esos 8 tensores diferían, y exportando con `torch.onnx.export(..., dynamo=True, opset_version=20)`.

## Capacidades

- Reconocimiento automático del habla en ruso (transcripción de voz a texto).
- Mayor recall de terminología técnica en alfabeto latino: nombres de librerías, paquetes y flags de CLI.
- Cambio a alfabeto latino más agresivo que GigaAM-Dev en habla ordinaria (con el compromiso asociado).
- Decodificación greedy RNN-T con `max_tokens_per_step` 10 y factor de subsampling 4.
- Ejecución en dispositivo mediante ONNX Runtime (Android, con port Kotlin de `GigaamV2Rnnt` de onnx-asr).
- No dispone de tool calling, capacidades de agente, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Dictado de código en Android: el modelo transcribe nombres de funciones, paquetes y flags de CLI en latín con mayor fidelidad que un ASR genérico, integrándose en la app Hex RU como opción "GigaAM-Dev 10K — Experimental, more terms".
- Documentación técnica hablada: transcripción de notas de voz con referencias a APIs y comandos, reduciendo correcciones manuales de términos en inglés.
- Soporte a desarrolladores en movilidad: dictado de mensajes con identificadores de librerías y comandos de terminal directamente desde el teléfono.
- Automatización de issues y commits por voz: captura de descripciones técnicas con nombres de paquetes y flags para pegarlas en un tracker.
- Transcripción offline en ruso: procesamiento local sin nube gracias a ONNX Runtime y al paquete de 242,3 MiB, adecuado para entornos con privacidad estricta.
- Integración en pipelines de ASR con onnx-asr: uso del layout estándar (encoder/decoder/joint + vocab + config) para reutilizar el preprocesador y el decodificador existentes.
- Evaluación de fine-tunes mínimos: caso de referencia para reproducir el flujo de sustitución de 8 tensores y cuantización selectiva del encoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: alrededor de 242,3 MiB de pesos en disco; en ejecución, el encoder int8 más decoder y joint fp32 requieren del orden de unos cientos de MiB de memoria.
- GPU recomendadas: no aplica para el caso de uso principal (Android con ONNX Runtime en CPU); en servidor puede ejecutarse en CPU o en GPU con CUDA/TensorRT vía ONNX Runtime.
- Cabe en GPU de consumo y en móviles: el tamaño (242,3 MiB) permite ejecución en dispositivos Android de gama media; en GPU de consumo como RTX 4090 sobra capacidad.
- Opciones de despliegue: ONNX Runtime (Android, con el preprocesador `gigaam_v4.onnx` de onnx-asr), onnx-asr (Python), y la app Hex RU. No se proporcionan pesos GGUF en este repo (el fine-tune original está en alesha-pro/GigaAM-Dev-GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-Dev 10K ONNX (este) | no disponible (242,3 MiB ONNX) | no disponible | sin benchmarks publicados | MIT | Hugging Face, ONNX |
| GigaAM-Dev ONNX (Valeriy-P/gigaam-dev-onnx) | no disponible | no disponible | sin benchmarks publicados | MIT | Hugging Face, ONNX |
| GigaAM v4 ONNX (Valeriy-P/gigaam-v4-onnx) | no disponible | no disponible | sin benchmarks publicados | MIT | Hugging Face, ONNX |
| GigaAM v4 (ai-sage/GigaAM-v4) | no disponible | no disponible | sin benchmarks en la información disponible | MIT | Hugging Face, PyTorch |

La diferencia principal entre este modelo y GigaAM-Dev es que el fine-tune 10K añade 10.000 grafías técnicas y cambia a latín con más facilidad en habla ordinaria; frente a GigaAM v4, comparte encoder y tokenizador y solo difiere en los 8 tensores de decoder y joint.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como experimental y advierte de compromisos frente a GigaAM-Dev.
- Cambio a alfabeto latino más frecuente en habla ordinaria, lo que puede producir transliteraciones no deseadas en dictado general.
- Solo ruso: no soporta otros idiomas.
- Riesgo de alucinación y errores de transcripción en audio ruidoso o con acentos no representados en el entrenamiento; no se publican tasas de error (WER).
- El preprocesador de features no está incluido en el repo: requiere el `gigaam_v4.onnx` de onnx-asr para funcionar.
- Licencia MIT permite uso comercial, pero el modelo base y el fine-tune provienen de terceros (ai-sage y alesha-pro); conviene revisar sus condiciones.
- La model card del autor original es la descripción autoritativa; este repo es solo una conversión.
- No hay benchmarks publicados que permitan comparar el rendimiento real frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Valeriy-P/gigaam-dev-10k-onnx
- Modelo base GigaAM v4: https://huggingface.co/ai-sage/GigaAM-v4
- Fine-tune original GGUF: https://huggingface.co/alesha-pro/GigaAM-Dev-GGUF
- GigaAM v4 ONNX: https://huggingface.co/Valeriy-P/gigaam-v4-onnx
- GigaAM-Dev ONNX: https://huggingface.co/Valeriy-P/gigaam-dev-onnx
- onnx-asr (Ilya Stupakov): https://github.com/istupakov/onnx-asr
- istupakov/gigaam-v4-onnx: https://huggingface.co/istupakov/gigaam-v4-onnx
- Hex RU (app Android): https://github.com/pecherskiy-v/hex
