# schsu/breeze-asr-25-coreai-fp16

## Resumen

Breeze-ASR-25 Core AI FP16 es una conversión comunitaria del modelo de reconocimiento automático del habla MediaTek-Research/Breeze-ASR-25, desarrollado originalmente por MediaTek Research. El modelo base deriva de Whisper large-v2 y está especializado en transcripción de audio en chino mandarín. Esta versión concreta, publicada por el usuario schsu, exporta el modelo al formato Apple Core AI en precisión FP16 para su ejecución nativa en Apple Silicon bajo macOS.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: un bundle `.aimodel` de aproximadamente 2,9 GiB pensado para integrarse en la aplicación TypelessCoreAI 1.1.0. El paquete incluye los ficheros de tokenizador sin modificar de la revisión upstream `cffe7ccb404d025296a00758d0a33468bec3a9d0` y mantiene la licencia Apache 2.0 del modelo original.

El repositorio tiene un tamaño total de 9,3 GB (incluyendo artefactos auxiliares) y registra un uso muy bajo (39 descargas, 0 likes), lo que indica que es un experimento de conversión más que una distribución de referencia. Para cualquier uso en producción conviene remitirse al modelo base original de MediaTek Research, salvo que el objetivo sea específicamente la inferencia en macOS con Core AI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder basado en Whisper large-v2 (modelo base MediaTek-Research/Breeze-ASR-25) |
| Parámetros totales | no disponible (Whisper large-v2 tiene aproximadamente 1550 M, dato no confirmado en la información proporcionada para este artefacto) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como ventana de tokens; la aplicación TypelessCoreAI admite grabaciones de hasta 30 segundos |
| Tipos de cuantización | FP16 (única precisión del bundle Core AI) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Apple Core AI `.aimodel` (bundle FP16); tokenizador en JSON |

## Arquitectura y entrenamiento

El modelo subyacente es Breeze-ASR-25 de MediaTek Research, construido sobre la arquitectura Whisper large-v2: un transformer encoder-decoder con atención completa diseñado para transcripción de voz a texto. Esta conversión concreta no modifica los pesos ni el entrenamiento, sino que exporta el modelo a un bundle Core AI en FP16 para ejecución en Apple Silicon. Los ficheros de tokenizador se copian sin cambios desde la revisión upstream indicada.

No se dispone en la información proporcionada de detalles sobre el número de horas de audio de entrenamiento, la composición del dataset, ni si el modelo base aplicó técnicas de ajuste fino supervisado o RLHF. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia conversión a Core AI. Para conocer el proceso de entrenamiento del modelo original debe consultarse la model card de MediaTek-Research/Breeze-ASR-25.

## Capacidades

- Reconocimiento automático del habla (ASR) en chino mandarín, con salida de transcripción textual.
- Procesamiento de grabaciones de audio de hasta 30 segundos según la configuración actual de la aplicación TypelessCoreAI.
- Inferencia nativa en Apple Silicon mediante el runtime Core AI de Apple, con pesos en FP16.
- Integración con la aplicación TypelessCoreAI 1.1.0 para dictado y transcripción en macOS.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales adicionales (visión, audio más allá de la transcripción) ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al chino según la etiqueta de idioma del repositorio.

## Casos de uso

- Dictado por voz en macOS: el bundle se integra en TypelessCoreAI 1.1.0 para transcribir grabaciones cortas en chino directamente en el dispositivo, sin enviar audio a servidores externos.
- Transcripción de notas de voz: con el límite de 30 segundos por grabación, resulta adecuado para mensajes de voz, recordatorios y notas breves en entornos de trabajo con Apple Silicon.
- Prototipado de aplicaciones de voz en macOS: sirve como artefacto de referencia para desarrolladores que quieran evaluar el runtime Core AI con un modelo ASR real antes de construir sus propios pipelines.
- Investigación sobre despliegue local de ASR: permite medir latencia y consumo en chips Apple comparando la ejecución Core AI FP16 frente a otras alternativas (MLX, llama.cpp con Whisper, etc.).
- Automatización de accesibilidad: transcripción local de audio para personas con dificultades auditivas en contextos donde la privacidad del audio es prioritaria.
- Validación de conversiones de modelos: el repositorio incluye sumas de verificación SHA256 y un registro de exportación, lo que lo convierte en un ejemplo útil para estudiar el proceso de conversión de Whisper a Core AI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en memoria unificada de Apple Silicon. El bundle Core AI ocupa aproximadamente 2,9 GiB en disco.
- Hardware recomendado: equipos Apple Silicon (M1 o posterior) con macOS 27 o superior, requisito indicado por la aplicación TypelessCoreAI 1.1.0.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, ya que el formato `.aimodel` está pensado para el runtime Core AI de Apple y no para CUDA.
- Opciones de despliegue: exclusivamente mediante TypelessCoreAI 1.1.0 con el runtime Core AI; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. La restricción de 30 segundos por grabación sugiere un diseño orientado a clips cortos más que a transcripción de audio largo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| schsu/breeze-asr-25-coreai-fp16 | Whisper large-v2 (Core AI FP16) | zh | `.aimodel` | Apache 2.0 | Hugging Face (39 descargas) |
| MediaTek-Research/Breeze-ASR-25 | Whisper large-v2 | zh | safetensors (formato original) | Apache 2.0 | Hugging Face (modelo base) |
| openai/whisper-large-v2 | Whisper large-v2 | multilingüe | safetensors, GGUF vía conversión | Apache 2.0 | Hugging Face, ecosistema amplio |

Las cifras de parámetros, contexto y rendimiento de los modelos comparados no se detallan en la información proporcionada; para una comparación cuantitativa debe consultarse la documentación de cada modelo base.

## Limitaciones y advertencias

- Artefacto de conversión, no un modelo nuevo: cualquier mejora o corrección debe provenir del modelo base de MediaTek Research.
- Idioma limitado al chino; no se garantiza un comportamiento correcto en castellano u otras lenguas.
- Límite práctico de 30 segundos por grabación en la configuración actual de TypelessCoreAI, lo que restringe su uso para audio largo.
- Dependencia estricta de macOS 27 o superior y de Apple Silicon; no es portable a otros entornos sin reconversión.
- Uso muy bajo y sin validación comunitaria (0 likes, 39 descargas), por lo que no hay evidencia pública de robustez en producción.
- Riesgo de alucinación y errores de transcripción inherentes a los modelos Whisper, especialmente con audio ruidoso o acentos marcados; no se documentan mitigaciones específicas.
- Posibles sesgos del modelo base derivados de sus datos de entrenamiento, no auditados en esta conversión.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y las condiciones del modelo base y del runtime Core AI de Apple antes de desplegar.
- El repositorio de 9,3 GB incluye artefactos adicionales; solo el bundle `.aimodel` y los ficheros del tokenizador son necesarios para la inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/schsu/breeze-asr-25-coreai-fp16
- Modelo base: https://huggingface.co/MediaTek-Research/Breeze-ASR-25
- Aplicación TypelessCoreAI: https://github.com/rock74710/TypelessCoreAI
- Registro de exportación y validación: https://github.com/rock74710/TypelessCoreAI/blob/main/docs/explain/2026-11-30-breeze-core-ai-validation.html
