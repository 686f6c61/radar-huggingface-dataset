# subtitleking/qwen3-asr-0.6b-onnx

## Resumen

`subtitleking/qwen3-asr-0.6b-onnx` es una conversión a ONNX del modelo de reconocimiento automático de voz Qwen3-ASR-0.6B, desarrollado originalmente por el equipo Qwen de Alibaba. La conversión la mantiene el autor `subtitleking` y está pensada para inferencia en navegador mediante ONNX Runtime Web sobre WebGPU, de modo que el audio no sale del dispositivo del usuario.

El modelo resuelve transcripción de voz a texto en mandarín y cantonés (y, según la model card, otros idiomas), con un checkpoint base de 0,6 mil millones de parámetros y ventanas de audio de 8 segundos en el codificador. Su relevancia radica en que permite ejecutar ASR de calidad en el cliente sin servidor, con un paquete de pesos de 867 MB cuantizado a 4 bits en el decodificador.

La conversión no modifica la arquitectura ni los pesos más allá del formato y la precisión numérica: los grafos se generan con un conversor propio (no por trazado) y se conserva la licencia Apache-2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador de tipo transformer (Qwen3-ASR), con codificador de audio y decodificador con caché KV |
| Parametros totales | 0,6 mil millones (checkpoint base Qwen3-ASR-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el codificador procesa ventanas de audio de 8 s |
| Tipos de cuantizacion | 4 bits GPTQ en decodificador y embeddings (capas 0 y 27 a 8 bits); codificador en fp16 |
| Idiomas soportados | chino (zh), cantonés (yue) y otros según la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con datos externos (`*.onnx_data`), 867 MB en total |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-ASR-0.6B: un codificador de audio que consume características log-mel al estilo Whisper (frecuencia de muestreo 16 kHz) y un decodificador autorregresivo con caché KV que genera los tokens de transcripción mediante decodificación greedy. En esta conversión, el codificador se exporta en fp16 (`audio_encoder_fp16.onnx`), mientras que los embeddings y el decodificador se cuantizan a 4 bits (`embed_tokens_q4.onnx`, `decoder_model_merged_q4.onnx`), con las capas 0 y 27 a 8 bits. Los nodos `MatMulNBits` de 4 y 8 bits usan `accuracy_level` 4.

Los grafos se escriben con un conversor propio del autor (no se trazan desde PyTorch), y todos los operadores tienen kernel en ONNX Runtime WebGPU. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original; esos datos corresponden a la model card de Qwen/Qwen3-ASR-0.6B, no incluida en la información proporcionada.

## Capacidades

- Reconocimiento automático de voz (ASR) en mandarín y cantonés, con soporte adicional de otros idiomas según la model card.
- Transcripción con ventanas de audio de 8 segundos en el codificador.
- Inferencia en navegador mediante ONNX Runtime Web sobre WebGPU, sin envío de audio a servidores.
- Decodificación greedy con caché KV en el decodificador.
- Integración con un alineador (el README menciona la entrada y decodificación temporal del aligner).
- Generación de subtítulos (caso de uso declarado por el autor en Wolfcaps).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Generación de subtítulos en el navegador: el modelo transcribe audio de vídeo localmente en WebGPU, de modo que el vídeo nunca abandona el dispositivo; es el caso de uso principal declarado por el autor en Wolfcaps.
- Herramientas de accesibilidad en cliente: transcripción en tiempo real o diferida de audio para personas con discapacidad auditiva, sin coste de servidor ni problemas de privacidad.
- Transcripción de reuniones y notas de voz en mandarín y cantonés: el paquete de 867 MB y la ejecución en WebGPU permiten procesar grabaciones cortas en el propio equipo.
- Aplicaciones web de subtitulado para creadores: integración en editores web que necesitan transcribir clips de 8 segundos o concatenar ventanas para vídeos más largos.
- Procesamiento de audio sensible (sanitario, legal, periodístico): al no salir el audio del dispositivo, se evitan requisitos de transferencia de datos a terceros.
- Prototipado e investigación en ASR multilingüe chino-cantonés: permite comparar resultados frente a la versión PyTorch con un formato portable y cuantizado.

## Benchmarks y rendimiento

Tasa de error por palabra (MER) reportada por el autor, en Chromium sobre WebGPU, comparada con el modelo original en PyTorch:

| Conjunto de prueba | ONNX WebGPU (%) | PyTorch original (%) |
|---|---|---|
| FLEURS mandarín | 2,15 | 2,22 |
| SpeechIO | 4,50 | 4,55 |
| FLEURS cantonés | 6,15 | 5,95 |
| Common Voice cantonés | 8,03 | 7,96 |

La cuantización a 4 bits introduce una degradación mínima (entre 0,07 y 0,20 puntos porcentuales según el conjunto). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete de pesos ocupa 867 MB, por lo que la huella en memoria es del orden de 1 GB o algo superior con buffers de activación.
- GPU recomendadas: no disponible; el autor valida en Chromium sobre WebGPU, lo que incluye GPUs integradas y dedicadas con soporte WebGPU.
- Compatibilidad con GPU de consumo: sí, por el tamaño del modelo (0,6B cuantizado a 4 bits) y la ejecución en WebGPU.
- Opciones de despliegue: ONNX Runtime Web (WebGPU) en navegador; los ficheros ONNX también pueden ejecutarse con ONNX Runtime en otros entornos, aunque no se documenta configuración para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reportan tasas de error, no tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| subtitleking/qwen3-asr-0.6b-onnx | 0,6B (4 bits) | Ventanas de audio de 8 s | zh, yue y otros | Apache-2.0 | ONNX en Hugging Face |
| Qwen/Qwen3-ASR-0.6B | 0,6B | Ventanas de audio de 8 s | zh, yue y otros | Apache-2.0 | PyTorch en Hugging Face |
| Whisper (variantes pequeñas) | 39M–244M | Ventanas de 30 s | Multilingüe amplio | MIT | Múltiples formatos |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con Whisper se ofrece como referencia de categoría; no se dispone de datos de benchmarks cruzados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado; como todo modelo ASR, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados.
- Limitaciones de idioma: el soporte está validado principalmente en mandarín y cantonés; el rendimiento en otros idiomas mencionados por la model card no está cuantificado.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; el autor pide citar el trabajo del equipo Qwen.
- Caveats para producción: el modelo está pensado para inferencia en navegador con WebGPU; `config.json` conserva el `model_type` original porque Transformers.js aún no tiene clase para él, lo que puede requerir configuración manual. La cuantización a 4 bits degrada ligeramente la precisión frente a PyTorch. El repositorio solo cambia formato y precisión, no valida el modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/subtitleking/qwen3-asr-0.6b-onnx
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Equipo Qwen (Alibaba): https://huggingface.co/Qwen
- Aplicación del autor (Wolfcaps): https://wolfcaps.com
- Demo de transcripción chino-cantonés: https://wolfcaps.com/chinese-speech-to-text
