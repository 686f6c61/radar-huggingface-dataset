# Valeriy-P/gigaam-v4-onnx

## Resumen

GigaAM v4 ONNX es una exportación a ONNX del modelo de reconocimiento automático del habla (ASR) en ruso ai-sage/GigaAM-v4, en su variante end-to-end RNN-T (`v4_rnnt`, 238 millones de parámetros), desarrollado originalmente por SberDevices (equipo de GigaChat). La conversión la ha realizado el autor Valeriy-P para integrarla en Hex RU, una aplicación Android de dictado que ejecuta la inferencia localmente con ONNX Runtime.

El paquete contiene tres grafos ONNX (encoder, decoder y joint) más el vocabulario y la configuración, con un total de 242,3 MiB. El encoder está cuantizado dinámicamente a int8 en sus operaciones MatMul, mientras que decoder y joint permanecen en fp32. El modelo transcribe voz en ruso generando mayúsculas y puntuación, sin necesidad de conexión a red ni de servidores externos.

Su relevancia radica en que demuestra que un modelo ASR de 238M parámetros puede ejecutarse en un teléfono Android con un tamaño reducido (menos de 250 MiB) manteniendo la calidad del checkpoint original, ya que no se ha hecho fine-tuning ni sustitución de pesos. La licencia MIT del modelo base se mantiene.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RNN-T end-to-end (encoder, decoder y joint) exportado a ONNX, opset 20 |
| Parámetros totales | 238 millones (checkpoint `v4_rnnt`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de entrada con `subsampling_factor` 4; `max_tokens_per_step` 10) |
| Tipos de cuantización | Encoder: int8 dinámico (QUInt8) en MatMul; decoder y joint en fp32 |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.onnx`, `joint.onnx`), más `vocab.txt` y `config.json` |

## Arquitectura y entrenamiento

El modelo es un sistema ASR end-to-end basado en RNN-T (Recurrent Neural Network Transducer) con tres componentes: un encoder que procesa las características de audio (`audio_signal` f32 de forma `[B, 64, T]` y `length` i64 `[B]`) y produce representaciones de 768 dimensiones con factor de submuestreo 4; un decoder recurrente con estado oculto y de celda de 320 dimensiones (`h.1`/`c.1`); y una red joint que combina encoder y decoder para emitir una distribución sobre 1025 tokens (1024 piezas SentencePiece más `<blk>`).

La exportación se realizó con `torch.onnx.export(..., dynamo=True, opset_version=20)` a partir del checkpoint `v4_rnnt` de ai-sage/GigaAM-v4 sin sustituir ningún tensor. Posteriormente, el encoder se cuantizó con `onnxruntime.quantization.quantize_dynamic(weight_type=QUInt8, op_types_to_quantize=["MatMul"], per_channel=True)`, convirtiendo las MatMul de atención y feed-forward en `DynamicQuantizeLinear` + `MatMulInteger`, mientras que las capas convolucionales permanecen en fp32. El proceso es determinista: ejecutado sobre v4, GigaAM-Dev y GigaAM-Dev 10K, el `encoder.int8.onnx` resultante es idéntico byte a byte.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. El modelo no ha sido fine-tuned para esta exportación.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso con salida de texto en mayúsculas y con puntuación.
- Transcripción end-to-end mediante decodificación greedy (port en Kotlin del `GigaamV2Rnnt` de onnx-asr).
- Ejecución local en dispositivos Android mediante ONNX Runtime (con XNNPACK).
- Procesamiento de audio a 16 kHz con características de 64 dimensiones.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.
- Soporte multilingüe limitado al ruso.

## Casos de uso

- Dictado en aplicaciones Android: el modelo se integra en Hex RU para convertir voz en texto con puntuación directamente en el teléfono, sin conexión, gracias a su tamaño de 242 MiB y a la inferencia con ONNX Runtime.
- Transcripción de notas de voz en dispositivos móviles: al ejecutarse localmente, permite transcribir grabaciones de audio en ruso sin enviar datos a la nube, útil en escenarios de privacidad.
- Asistentes de voz offline: el modelo puede alimentar pipelines de comandos por voz en aplicaciones Android donde no hay conectividad.
- Accesibilidad: subtitulado o dictado para usuarios con dificultades motoras en aplicaciones rusas, aprovechando la salida con mayúsculas y puntuación.
- Procesamiento de audio en el borde (edge computing): su reducido tamaño y cuantización int8 lo hacen adecuado para dispositivos con recursos limitados.
- Integración en pipelines de transcripción por lotes en servidores con CPU: al ser ONNX, puede ejecutarse con ONNX Runtime en entornos sin GPU para transcribir audio en ruso.
- Validación y comparación de motores ASR: el paquete sirve como referencia para comparar la salida de ONNX Runtime frente a PyTorch o GGUF (se validó con cinco clips de prueba).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación documentada consiste en cinco clips cortos en ruso con términos de desarrollador (audio sintetizado a 16 kHz), en los que el modelo PyTorch, este ONNX int8 a través de onnx-asr y el GGUF Q8_0 de handy-computer produjeron el mismo texto (5/5). No se ha verificado la ejecución en teléfono, audio largo o ruidoso, ni nada más allá de esos cinco clips.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete completo ocupa 242,3 MiB en disco, por lo que la memoria necesaria en inferencia es del orden de unos cientos de MiB.
- GPU recomendadas: no disponible; el modelo está orientado a ejecución en CPU (Android con ONNX Runtime y XNNPACK).
- Cabe en GPU de consumo: sí, por tamaño, aunque el caso de uso principal es móvil/CPU.
- Opciones de despliegue: ONNX Runtime (Android, XNNPACK), onnx-asr (Ilya Stupakov), y el port en Kotlin de `GigaamV2Rnnt` incluido en Hex RU. También existe una versión GGUF de handy-computer para transcribe.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM v4 ONNX (este) | 238M | No disponible | Validación cualitativa en 5 clips | MIT | Hugging Face (Valeriy-P) |
| ai-sage/GigaAM-v4 (original) | 238M | No disponible | Checkpoint base | MIT | Hugging Face (ai-sage) |
| istupakov/gigaam-v4-onnx | 238M | No disponible | Misma estructura int8 | MIT | Hugging Face |
| handy-computer/gigaam-v4-e2e-rnnt-gguf | 238M | No disponible | Referencia Q8_0 | MIT | Hugging Face |

Los tres modelos derivados comparten el mismo encoder y checkpoint base; las diferencias están en el formato (ONNX int8, ONNX de istupakov, GGUF) y en el ecosistema de ejecución (ONNX Runtime, onnx-asr, transcribe.cpp).

## Limitaciones y advertencias

- Solo soporta ruso; no hay capacidades multilingües.
- Riesgo de alucinación en ASR: no se han evaluado audio largo, ruidoso o fuera de dominio; la validación se limita a cinco clips sintéticos.
- No se ha verificado la ejecución en teléfono real (ONNX Runtime for Android, XNNPACK).
- La cuantización int8 del encoder puede degradar la precisión en comparación con el checkpoint fp32 original, aunque la validación cualitativa no mostró diferencias en los cinco clips.
- El preprocesador de características no está incluido en el repositorio; debe obtenerse de onnx-asr (`gigaam_v4.onnx`, 44 KB).
- La licencia MIT permite uso comercial, pero el modelo base es de SberDevices y se recomienda revisar la atribución.
- No hay datos de benchmarks cuantitativos (WER, etc.) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Valeriy-P/gigaam-v4-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio Hex RU: https://github.com/pecherskiy-v/hex
- onnx-asr (Ilya Stupakov): https://github.com/istupakov/onnx-asr
- GigaAM (salute-developers): https://github.com/salute-developers/GigaAM
- GGUF de referencia: https://huggingface.co/handy-computer/gigaam-v4-e2e-rnnt-gguf
- ONNX alternativo: https://huggingface.co/istupakov/gigaam-v4-onnx
- Fine-tunes relacionados: https://huggingface.co/Valeriy-P/gigaam-dev-onnx y https://huggingface.co/Valeriy-P/gigaam-dev-10k-onnx
