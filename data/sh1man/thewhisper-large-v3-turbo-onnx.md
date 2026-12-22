# Sh1man/thewhisper-large-v3-turbo-onnx

## Resumen

`Sh1man/thewhisper-large-v3-turbo-onnx` es una exportación a ONNX en precisión fp16 del modelo de reconocimiento automático del habla `TheStageAI/thewhisper-large-v3-turbo`, que a su vez deriva de `openai/whisper-large-v3-turbo`. El modelo original es un transformer encoder-decoder de la familia Whisper (arquitectura large-v3-turbo), especializado en transcripción de audio en ruso. Este repositorio no entrena pesos nuevos: únicamente convierte los pesos de TheStageAI a grafos ONNX optimizados para inferencia sin dependencias de `transformers` ni `optimum` en tiempo de ejecución.

La relevancia de esta conversión está en el rendimiento: según la model card, el encoder ejecutado con ONNX Runtime y el execution provider de TensorRT en fp16 es aproximadamente 2 veces más rápido que el modelo PyTorch fp16 (105 ms frente a 206 ms por lote de 8 en una RTX 5080). Los grafos están diseñados para un bucle greedy escrito a mano con caché KV explícita, lo que permite integrar el modelo en pipelines de producción ligeros.

El repositorio ocupa 1,6 GB e incluye el encoder, el decoder, el tokenizador, la configuración de generación y los filtros mel necesarios para preprocesar audio de 16 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (entrada log-mel de 128 x 3000) |
| Tipos de cuantizacion | fp16 (ONNX); no se documentan otras precisiones |
| Idiomas soportados | Ruso (ru) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (opset 17), tokenizer.json, mel_filters.npy |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo, un transformer encoder-decoder para reconocimiento automático del habla. La exportación divide el modelo en dos grafos: `encoder.onnx`, que procesa la entrada log-mel de 30 segundos (`[batch, 128, 3000]`) y produce las proyecciones K/V de atención cruzada de las capas del decoder (`cross_key_{i}`, `cross_value_{i}`, i = 0..3, forma `[batch, 20, 1500, 64]`), y `decoder.onnx`, que ejecuta un paso de decodificación con caché KV de autoatención y devuelve únicamente los logits de la última posición (`[batch, 51866]`).

La decodificación se realiza con un bucle greedy manual: prompt `<|startoftranscript|> <|ru|> <|transcribe|> <|notimestamps|>`, un token por paso realimentando `present_*` como `past_*`, aplicación de `suppress_tokens` en cada paso y `begin_suppress_tokens` en el primero, y parada en `<|endoftext|>`. No se documentan detalles del entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada; los pesos provienen de TheStageAI y, en última instancia, de OpenAI. La exportación se realizó con `torch.onnx` en opset 17.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso, con transcripción greedy sin marcas de tiempo (`<|notimestamps|>`).
- Procesamiento de clips de audio de hasta 30 segundos por ventana (entrada log-mel de 128 x 3000, n_fft 400, hop 160, 16 kHz).
- Inferencia por lotes (`batch` como dimensión dinámica en ambos grafos).
- Decodificación con caché KV explícita, apta para bucles de generación personalizados.
- No se documentan capacidades de traducción, identificación de idioma, tool calling, agentes, visión ni audio más allá de la transcripción en ruso.

## Casos de uso

- Transcripción de audio en ruso en producción: el modelo procesa clips de hasta 30 segundos y puede encadenarse por ventanas para audio más largo; el bucle greedy con caché KV explícita permite integrarlo sin `transformers` en servicios ligeros.
- Servicios de subtitulado y actas: al soportar lotes y ejecutarse en TensorRT fp16 con ~105 ms por lote de 8 en RTX 5080, es adecuado para transcripción casi en tiempo real de flujos de audio en ruso.
- Pipelines de voz a texto en aplicaciones de atención al cliente: la salida de logits por paso permite aplicar supresión de tokens y prompts de idioma/tarea fijos (`<|ru|>`, `<|transcribe|>`), útil para transcripción determinista de llamadas.
- Procesamiento por lotes de archivos de audio en backend: el grafo `encoder.onnx` acepta batches dinámicos, lo que facilita transcribir colecciones de clips cortos en GPU con TensorRT.
- Integración en sistemas embebidos o edge con ONNX Runtime: al no requerir `optimum` ni `transformers` en tiempo de ejecución, el despliegue se reduce a ONNX Runtime, el tokenizador y `mel_filters.npy`.
- Evaluación y benchmarking de aceleración: el repositorio sirve como referencia para comparar rendimiento de Whisper en TensorRT frente a PyTorch fp16 en hardware concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (WER, MMLU, etc.) en la información disponible. La model card incluye una comprobación de precisión frente al modelo fuente:

| Prueba | Resultado |
|---|---|
| Clips de voz en ruso (175 clips, 1–18 s) | 173/175 transcripciones idénticas byte a byte frente a `transformers` fp16 |
| CER medio frente al modelo fuente | 0,0002 |
| Latencia del encoder (RTX 5080, lote de 8) | 105 ms con TensorRT fp16 frente a 206 ms en PyTorch fp16 (~2x más rápido) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,6 GB en disco en fp16. La model card advierte que el encoder en CUDA EP consume varios GB más de VRAM que PyTorch y es más lento, por lo que recomienda TensorRT para el encoder.
- GPU recomendadas: la model card cita una RTX 5080 como referencia; por el uso de TensorRT EP, se orienta a GPU NVIDIA.
- Cabe en GPU de consumo: sí, según la referencia de RTX 5080; no se documentan pruebas en otras GPU de consumo.
- Opciones de despliegue: ONNX Runtime con TensorRT EP para el encoder y CUDA EP para el decoder (`arena_extend_strategy=kSameAsRequested` para reducir VRAM); bucle greedy manual con `tokenizers.Tokenizer.from_file`.
- Latencia y throughput: encoder ~105 ms por lote de 8 en RTX 5080 con TensorRT fp16; no se documenta latencia del decoder ni throughput completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sh1man/thewhisper-large-v3-turbo-onnx | no disponible | Audio de 30 s | 173/175 transcripciones idénticas al fuente; encoder 105 ms/lote 8 (RTX 5080) | CC BY 4.0 | ONNX en Hugging Face |
| TheStageAI/thewhisper-large-v3-turbo | no disponible | Audio de 30 s | Modelo fuente de la comparación (206 ms/lote 8 en PyTorch fp16) | CC BY 4.0 | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible | Audio de 30 s | Referencia base de la familia Whisper | no disponible en la información | Hugging Face |
| onnx-community/whisper-large-v3-turbo | no disponible | Audio de 30 s | Exportación ONNX de los pesos de OpenAI, distinta de esta según la model card | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Solo ruso: el prompt de decodificación fija `<|ru|>` y el modelo está etiquetado únicamente para `ru`; no se garantiza transcripción correcta en otros idiomas.
- Ventana de 30 segundos: los audios más largos requieren segmentación manual en ventanas.
- Sin marcas de tiempo: el prompt usa `<|notimestamps|>`, por lo que no se generan timestamps por defecto.
- Riesgo de alucinación: como todo modelo Whisper, puede producir transcripciones plausibles en segmentos con ruido o silencio; la model card no documenta mitigaciones específicas.
- Rendimiento dependiente del execution provider: el encoder en CUDA EP es más lento que PyTorch y consume más VRAM; sin TensorRT el rendimiento empeora.
- Restricciones de licencia: CC BY 4.0 exige atribución; los pesos son © TheStageAI (basados en OpenAI Whisper) y el repositorio solo los convierte a ONNX.
- Repositorio sin adopción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- No se documentan detalles de entrenamiento, número de parámetros ni benchmarks estándar de WER.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sh1man/thewhisper-large-v3-turbo-onnx
- Modelo base: https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
