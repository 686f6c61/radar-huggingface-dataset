# onnx-community/whisper-base-ar-quran-ONNX

## Resumen

`onnx-community/whisper-base-ar-quran-ONNX` es la exportación a formato ONNX del modelo `tarteel-ai/whisper-base-ar-quran`, un fine-tuning de Whisper Base de OpenAI especializado en reconocimiento automático de habla (ASR) para recitación del Corán en árabe. Lo publica la organización `onnx-community`, que se encarga de generar artefactos listos para ejecución en navegador y dispositivos edge; los pesos originales proceden de Tarteel AI.

El modelo se distribuye en dos precisiones (FP32 y QUInt8) y está formateado para funcionar con Transformers.js (WebGPU y WASM) y ONNX Runtime, lo que permite transcripción de audio en árabe coránico de forma totalmente offline tanto en navegadores como en hardware limitado. Su relevancia radica en que cubre un nicho concreto —ASR de recitación coránica— con un despliegue ligero (el repositorio ocupa 0,5 GB y la variante cuantizada pesa alrededor de 98 MB en total).

Al estar basado en Whisper Base, hereda la arquitectura encoder-decoder transformer de ese modelo y su ventana de contexto de audio de 30 segundos, aunque en esta ficha no se dispone de datos detallados sobre el entrenamiento específico del fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Base) exportado a ONNX |
| Parametros totales | No disponible (Whisper Base: ~74 millones; no confirmado en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper Base procesa ventanas de audio de 30 segundos; no confirmado explicitamente en la informacion) |
| Tipos de cuantizacion | FP32 y QUInt8 (q8) |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `encoder_model_quantized.onnx`, `decoder_model_merged.onnx`, `decoder_model_merged_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo es un export ONNX de `tarteel-ai/whisper-base-ar-quran`, que a su vez deriva de OpenAI Whisper Base. La arquitectura es la de Whisper: un encoder que procesa la señal de audio y un decoder autorregresivo que genera los tokens de texto, con el decoder fusionado (`decoder_model_merged.onnx`) para incluir la gestión de la caché KV.

La exportación se realizó con `optimum-cli` y la cuantización con `onnxruntime` en modo QUInt8 con subgraph quantization habilitado. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni otras innovaciones técnicas del fine-tuning original.

Los artefactos incluidos son: `encoder_model.onnx` (78,6 MB, FP32), `encoder_model_quantized.onnx` (22,1 MB, QUInt8), `decoder_model_merged.onnx` (300,0 MB, FP32) y `decoder_model_merged_quantized.onnx` (75,7 MB, QUInt8).

## Capacidades

- Reconocimiento automático de habla (ASR) en árabe, específicamente recitación coránica.
- Transcripción offline en navegador mediante Transformers.js (WebGPU o WASM).
- Ejecución en dispositivos edge mediante ONNX Runtime con pesos cuantizados QUInt8.
- No se documentan capacidades de generación de texto general, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No se documenta multimilingüismo: solo el tag `ar` aparece en la información disponible.

## Casos de uso

- Aplicaciones web de transcripción coránica offline: integración con Transformers.js usando el backend WASM o WebGPU permite transcribir grabaciones de recitación directamente en el navegador sin enviar audio a un servidor, con la variante q8 reduciendo la descarga a unos 98 MB.
- Verificación de recitación en aplicaciones educativas: uso del modelo para convertir la recitación del usuario en texto y compararla con el texto esperado, aprovechando que está especializado en árabe coránico.
- Herramientas de accesibilidad en dispositivos móviles o de bajo consumo: la variante QUInt8 está pensada para CPU edge/browser, lo que permite ejecutarla en hardware sin GPU.
- Pipelines de indexación de archivos de audio coránico: transcripción por lotes con ONNX Runtime en Node.js para generar transcripciones o subtítulos de grabaciones.
- Prototipado local de ASR para desarrolladores: el modelo sirve como base para construir demos de reconocimiento de voz árabe con solo una dependencia JavaScript (`@huggingface/transformers`).
- Integración en aplicaciones electrónicas religiosas (por ejemplo, lectores o guías de recitación) que necesiten funcionar sin conexión y con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 0,5 GB. La variante cuantizada QUInt8 suma aproximadamente 22,1 MB (encoder) + 75,7 MB (decoder) ≈ 98 MB en disco y memoria; la FP32 ocupa alrededor de 379 MB.
- GPU recomendadas: no se especifican en la información proporcionada; el backend WebGPU puede ejecutarse en GPUs de navegadores modernos.
- Compatibilidad con GPU de consumo: las variantes cuantizadas están pensadas para WASM/CPU edge y encajan holgadamente en cualquier equipo de consumo; no hay datos de VRAM mínimos documentados.
- Opciones de despliegue: Transformers.js (WebGPU o WASM) en navegador y Node.js, y ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `onnx-community/whisper-base-ar-quran-ONNX` | Whisper Base (ONNX) | ar | Apache 2.0 | ONNX (FP32, QUInt8) | Hugging Face (0 descargas, 0 likes en la informacion) |
| `tarteel-ai/whisper-base-ar-quran` | Whisper Base | ar | No confirmada en la informacion | Pesos originales | Hugging Face (modelo base) |
| `mlx-community/whisper-base-ar-quran-mlx` | Whisper Base (MLX) | ar | No confirmada en la informacion | MLX (Apple Silicon) | Hugging Face |
| Whisper Base original (OpenAI) | Whisper Base | Multilingue | MIT (segun informacion publica general) | PyTorch/safetensors | Hugging Face |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en árabe coránico; su rendimiento fuera de ese dominio (árabe conversacional, otros idiomas) no está documentado y probablemente sea limitado.
- No hay datos de benchmarks ni de evaluación publicados en la información proporcionada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 24 de diciembre de 2026; es una exportación reciente sin validación comunitaria visible.
- Riesgo de alucinación: como todo modelo Whisper, puede generar transcripciones plausibles aunque el audio no contenga habla; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `tarteel-ai/whisper-base-ar-quran`, cuya licencia no figura en la información proporcionada.
- La ventana de audio de Whisper Base está limitada (30 segundos por segmento); los audios más largos requieren segmentación externa.
- Para producción en navegador, la elección entre WebGPU y WASM y la precisión (FP32 frente a QUInt8) afecta a la precisión de transcripción; no se han publicado métricas comparativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onnx-community/whisper-base-ar-quran-ONNX
- Modelo base: https://huggingface.co/tarteel-ai/whisper-base-ar-quran
- Exportación para Apple Silicon: https://huggingface.co/mlx-community/whisper-base-ar-quran-mlx
- Dataset estándar de benchmark: https://huggingface.co/datasets/open-islamic-ai/benchmark-standard
