# thanhtan2136/viegem-asr-onnx

## Resumen
VieGem-ASR ONNX es la exportación a formato ONNX (opset 18) del checkpoint `5CD-AI/VieGem-ASR`, un sistema de reconocimiento automático de voz (ASR) especializado en vietnamita con soporte para cambio de código vietnamita-inglés. Lo publica el usuario de Hugging Face `thanhtan2136` (Thanh Tân) y está pensado para servir reconocimiento de voz en tiempo real o por lotes sin dependencia de frameworks de Python pesados: todo el pipeline acústico (LogMel, encoder, reader y cabeza CTC) reside dentro del grafo.

El modelo no contiene decoder autorregresivo: recibe audio raw a 16 kHz mono y devuelve logits CTC por frame en una sola pasada. Esto lo hace adecuado para despliegues ligeros con un servidor en Go (QUAN-Transcribe) que expone una API compatible con OpenAI, además de SSE y WebSocket para streaming. El repo incluye variantes FP32, FP16 e INT8, un vocabulario de 21031 unidades y un modelo de lenguaje KenLM 4-gram opcional para decodificación con beam search.

Su relevancia radica en la escasez de modelos ASR open source de calidad para vietnamita en formato ONNX listo para producción, con licencia MIT y soporte de code-switching, lo que facilita la integración en aplicaciones de transcripción, subtitulado y asistentes de voz sin grandes infraestructuras.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder Conformer causal + reader transformer + cabeza CTC (sin decoder autorregresivo) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Chunks de 480 ms con 8 chunks de contexto izquierdo (aprox. 3,84 s de contexto) y sin look-ahead |
| Tipos de cuantización | FP32, FP16 e INT8 |
| Idiomas soportados | Vietnamita y cambio de código vietnamita-inglés |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 18); `vocab.json` y KenLM (`viegem_lm.bin`) como artefactos auxiliares |

## Arquitectura y entrenamiento
El grafo se compone de tres bloques. El encoder es una torre de audio tipo `gemma4_audio`, definida como un Conformer de 12 capas con dimensión oculta 1024 y atención causal por chunks (480 ms por chunk, 8 chunks de contexto izquierdo, sin look-ahead). El reader añade 6 capas de transformer pre-norm con d=768 y una única convolución causal depthwise (kernel 15). La cabeza final es una CTC sobre 21031 unidades: índice 0 para blank, 1 para unk y 2+i para el i-ésimo token del tokenizer de Gemma.

La salida son `logits (B, T, V)` en float32 y `logit_lens (B,)` en int64, que indican el número de frames válidos por ítem. El pipeline completo (LogMel, encoder, reader y CTC) se ejecuta en una sola pasada ONNX, sin decoding autoregresivo. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card reporta paridad con el checkpoint de PyTorch: los logits por ítem coinciden a 4e-5, no hay fuga de padding y una ventana de 10/15 chunks reproduce exactamente el argmax del chunk más reciente.

## Capacidades
- Reconocimiento automático de voz en vietnamita con audio de entrada a 16 kHz mono.
- Manejo de code-switching vietnamita-inglés dentro de la misma emisión.
- Salida a nivel de frame mediante logits CTC, apta para decodificación greedy o beam search con KenLM.
- Decodificación greedy integrada en el grafo (colapso de repeticiones, eliminación de blank y mapeo de unidades con `vocab.json`).
- Fusión opcional con un modelo de lenguaje KenLM 4-gram word-level para reducir el WER.
- Streaming en el servidor mediante recomputación por ventanas (no nativo dentro del grafo).
- API compatible con OpenAI para transcripciones (`/v1/audio/transcriptions`), además de SSE y WebSocket.
- No dispone de capacidades de texto generativo, razonamiento, visión ni tool calling.

## Casos de uso
- Subtitulado de vídeo y transcripción de reuniones en vietnamita: el modelo procesa audio de 16 kHz en una sola pasada y su cabeza CTC permite transcripción en streaming. La ventana causal con 8 chunks de contexto izquierdo (~3,84 s) mantiene coherencia local sin look-ahead.
- Atención al cliente con grabaciones mixtas vietnamita-inglés: soporta code-switching, lo que resulta habitual en sectores bilingües como comercio electrónico y soporte técnico en Vietnam.
- Integración en pipelines de datos para fine-tuning de modelos de lenguaje: transcripción masiva de audio en ONNX INT8 sobre CPU abarata la generación de datasets en vietnamita.
- Despliegue edge o en servidores modestos: el grafo INT8 cabe en CPU sin GPU, y el servidor Go (QUAN-Transcribe) evita el stack de Python, reduciendo footprint y latencia.
- Transcripción bancaria o de seguros con vocabulario específico: el KenLM 4-gram opcional permite ajustar el vocabulario al dominio y penalizar palabras desconocidas en la decodificación con beam search.
- Voicebots y asistentes de voz en streaming: la combinación de recomputación por ventanas en el servidor con WebSocket facilita transcripciones incrementales para agentes conversacionales.
- Búsqueda y archivado de llamadas: la decodificación greedy integrada hace viable la indexación batch de grandes volúmenes de audio sin entrenar ni gestionar pipelines adicionales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la paridad numérica frente al checkpoint original en PyTorch (diferencia máxima de 4e-5 en logits, coincidencia exacta del argmax por chunk). No hay WER, MMLU ni cifras comparativas con otros modelos ASR vietnamitas.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. El repo ocupa 2,6 GB y contiene FP32, FP16 e INT8; la model card no publica tamaño por variante. Como referencia, un checkpoint de tres grafos sumando 2,6 GB sugiere variantes del orden de 1,2 GB (FP32), 600 MB (FP16) y 300 MB (INT8), pero es una estimación no confirmada.
- GPU recomendadas: cualquier GPU CUDA con soporte del ExecutionProvider de ONNX Runtime; la model card no ofrece lista específica.
- GPU de consumo: previsiblemente cabe en GPUs consumer (RTX 30/40) por el reducido tamaño del grafo, aunque no hay confirmación oficial.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), servidor Go QUAN-Transcribe con API compatible con OpenAI, imágenes Docker `phamthanhtanlop92/quan-asr:latest-onnx` (CPU) y `latest-gpu-onnx` (CUDA), y manifiesto de backend para GPUStack (`deploy/gpustack-backend.yaml`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VieGem-ASR ONNX (este) | CTC, Conformer causal + transformer | vi, en (code-switching) | Chunks 480 ms, 8 de contexto | MIT | HF + Docker + Go server |
| 5CD-AI/VieGem-ASR | Modelo base original (no ONNX) | vi, en (code-switching) | Mismo encoder Conformer | no disponible | HF |
| Otros ASR vietnamitas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas publicadas de la misma tarea.

## Limitaciones y advertencias
- La decodificación greedy es inferior al beam search con KenLM; sin la fusión LM el WER puede ser notablemente mayor.
- Las variantes FP16 e INT8 sacrifican precisión frente a FP32; el servidor las selecciona automáticamente en función del backend y conviene validar el impacto en el dominio concreto.
- El streaming no es nativo: el grafo ejecuta por ventanas y el servidor se encarga de la recomputación, con la latencia y el solapamiento asociados.
- El modelo cubre vietnamita e inglés; no hay evidencia de soporte de otras lenguas ni de calidad garantizada en dialectos regionales.
- No se han publicado evaluaciones de sesgos, robustez ante ruido o desviaciones en audio telefónico (8 kHz) o de baja calidad.
- No se reportan benchmarks externos ni comparaciones con otros ASR vietnamitas, por lo que la calidad real frente a alternativas no está documentada.
- Tratamiento de datos personales en audio de clientes: aunque la licencia MIT permite uso comercial, quien despliegue el modelo es responsable del cumplimiento normativo sobre las grabaciones procesadas.
- El repo tiene 0 descargas y 0 likes al momento de la consulta; conviene revisar la actividad y posibles actualizaciones del autor.

## Enlaces
- Hugging Face: https://huggingface.co/thanhtan2136/viegem-asr-onnx
- Repositorio del servidor Go (QUAN-Transcribe): https://github.com/tanpham380/QUAN-Transcribe
- Imágenes Docker (CPU): https://hub.docker.com/r/phamthanhtanlop92/quan-asr
- Modelo base original: https://huggingface.co/5CD-AI/VieGem-ASR
