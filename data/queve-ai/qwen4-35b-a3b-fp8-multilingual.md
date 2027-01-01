# queve-ai/Qwen4-35B-A3B-FP8-multilingual

## Resumen

Qwen4-35B-A3B-FP8-multilingual es una variante fusionada del modelo Qwen4-35B-A3B en cuantización FP8 de Qwen, a la que se ha incorporado la LoRA de corrección multilingüe LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA directamente en los pesos. El objetivo es disponer de un modelo que reduzca las mezclas de idiomas (palabras en chino o inglés intercaladas en respuestas en español) sin depender de que el motor de inferencia cargue LoRA sobre una arquitectura Mixture of Experts. El autor del repositorio, queve-ai, reconoce explícitamente que no es suyo el modelo base, ni la cuantización, ni la LoRA: solo realiza la fusión y la medición.

El modelo es multimodal (image-text-to-text), con una arquitectura MoE, 56.823.261.843 parámetros totales según los metadatos del Hub y 3.000 millones de parámetros activos (según la nomenclatura A3B). El contexto máximo declarado en los ejemplos de despliegue es de 131.072 tokens. Está pensado para despliegue en servidores con vLLM y ofrece soporte de tool calling, agentes, modo de razonamiento y decodificación especulativa mediante Multi-Token Prediction (MTP).

Es relevante ahora porque demuestra un flujo práctico de corrección de calidad lingüística en modelos MoE cuantizados: la fusión se limita a `lm_head`, que permanece en BF16 y no se recuantiza, de modo que no se degrada la cuantización FP8 del resto de capas. La medición publicada indica una reducción de respuestas con mezcla de idiomas en español del 68,8 % al 10,0 % sin razonamiento, aunque advierte de un empeoramiento en inglés con razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal image-text-to-text, tipo `qwen4_moe` |
| Parametros totales | 56.823.261.843 (metadatos del Hub); nomenclatura comercial 35B |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de vLLM; no confirmado como máximo del modelo) |
| Tipos de cuantizacion | FP8 en los pesos publicados; `lm_head` en BF16; KV cache en FP8 (opción de despliegue) |
| Idiomas soportados | es, en (medición del LoRA solo en español e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 archivos; `model-00032-of-00033.safetensors` modificado por la fusión) |

## Arquitectura y entrenamiento

La arquitectura es Qwen4 MoE multimodal, identificada en los tags como `qwen4_moe` y con pipeline `image-text-to-text`, lo que indica soporte de entrada de imagen y texto. Con 56.823 M de parámetros totales y 3 B activos, se trata de una arquitectura dispersa: en cada token se activa una fracción pequeña de expertos, lo que reduce el coste de inferencia frente a un modelo denso de tamaño similar. Incluye Multi-Token Prediction (MTP) para decodificación especulativa: el ejemplo de vLLM configura `num_speculative_tokens: 3` con `index_share_for_mtp_iteration`, y el autor indica que la fusión del LoRA no altera la aceptación de MTP.

El proceso de construcción no es un entrenamiento nuevo: se parte de `Qwen/Qwen4-35B-A3B-FP8` (revisión `96ea0a8503cae69ab63ba4710bce595e50d2998e`) y se fusiona la LoRA v3.2 `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (revisión `b34eb577a3a488f593a992c8f7a2f82cbf940a67`) mediante la fórmula `W + scale · (alpha / r) · B · A` con escala 1,0. La LoRA solo afecta a `lm_head`, que no está cuantizado; por tanto, no se recuantizó ningún peso. El único archivo modificado es `model-00032-of-00033.safetensors`. No se usaron datos propios: la fusión de LoRA no lo requiere. No se dispone de información sobre el dataset de entrenamiento original de Qwen4-35B-A3B, ni sobre si recibió RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento (el ejemplo de vLLM usa `--reasoning-parser qwen4`).
- Procesamiento multimodal image-text-to-text: entrada de imagen junto con texto.
- Tool calling y function calling nativos, con `--enable-auto-tool-choice` y `--tool-call-parser qwen4` en vLLM.
- Uso en agentes y tareas multi-paso: el autor reporta pruebas en NVFP4 donde se resolvieron 212 de 216 tareas de agente con la LoRA, frente a 208 sin ella.
- Multilingüe en español e inglés, con corrección específica de mezcla de idiomas en español.
- Decodificación especulativa MTP, con tres tokens especulativos configurados en el ejemplo oficial.
- Compatible con KV cache en FP8 y prefix caching en vLLM.

## Casos de uso

- Generación de texto en español para producto: la reducción de mezcla de idiomas del 68,8 % al 10,0 % en respuestas sin razonamiento lo hace adecuado para interfaces, asistentes y contenido en español donde una palabra en chino o inglés rompe la percepción de calidad.
- Asistentes conversacionales multi-turno: con 131.072 tokens de contexto configurados, se pueden mantener conversaciones largas con historial extenso y prefix caching para reducir coste de recomputación.
- Atención con imágenes y texto: el soporte de entrada de imagen permite flujos de tipo captura de pantalla más pregunta, o análisis de documentos escaneados acompañados de prompt en español.
- Automatización de agente con tool calling: el modelo está probado en 216 tareas de agente en NVFP4, por lo que encaja en pipelines donde el modelo elige herramientas y encadena llamadas.
- Servicio de inferencia en producción con vLLM y API compatible OpenAI: el repositorio incluye un comando completo de Docker con `vllm/vllm-openai`, parsers de razonamiento y tool calling y límites de memoria de GPU, lo que acelera el despliegue.
- Generación con prosa técnica en inglés sin razonamiento: aunque el LoRA está pensado para el español, la fusión no requiere cargar LoRA en MoE y mantiene un único artefacto de pesos, útil en entornos donde el motor no soporta adaptadores LoRA sobre MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican mediciones propias de mezcla de idiomas y de tareas de agente:

| Metrica | Sin LoRA | Con LoRA (estos pesos) | Notas |
|---|---|---|---|
| Respuestas en español con alguna palabra de otro idioma (sin razonamiento, presencia_penalty=0) | 68,8 % | 10,0 % | 80 respuestas por condición, texto libre, medido en FP8 |
| Respuestas en español con razonamiento (NVFP4) | 29,4 % | 7,7 % | Medido en NVFP4, no en FP8 |
| Respuestas en inglés con razonamiento (NVFP4) | 6,2 % | 11,5 % | El LoRA empeora el resultado |
| Tareas de agente resueltas (NVFP4) | 208 / 216 | 212 / 216 | Sin diferencia apreciable de calidad |

El autor señala que el inglés y las respuestas con razonamiento no se midieron en FP8, y que la calidad con y sin LoRA no se comparó en esta cuantización.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 60,2 GB (safetensors en FP8). El ejemplo oficial se ejecuta en una H100 de 94 GB con `--gpu-memory-utilization 0.94`, `--max-model-len 131072` y KV cache en FP8.
- La tabla de n-gramas del modelo (unos 20 GB) se mantiene en memoria del host, no de la GPU: se midieron 33,5 GB de memoria compartida en uso con NVFP4 sobre GB10. Para FP8, contar con al menos ~60-70 GB de RAM del host además de la VRAM.
- GPU recomendadas: H100 de 94 GB para la configuración de contexto completo y `max-num-seqs 512`. No hay datos publicados de ejecución en RTX 4090, A100 de 40 GB o consumer GPU en FP8 en la información disponibles; por el tamaño del repo (60,2 GB) no cabe en GPU consumer de 24 GB sin una cuantización adicional.
- Opciones de despliegue: vLLM (recomendado por el autor; se necesita una imagen con parsers `qwen4`, ya que la versión 0.35.0 no los incluye). También se menciona compatibilidad con `transformers` por la librería declarada, y endpoints compatibles por el tag del Hub.
- Latencia y throughput: no se publican valores de tokens por segundo. Se confirma que MTP con 3 tokens especulativos mantiene su tasa de aceptación tras la fusión, lo que preserva el beneficio de velocidad de la decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LoRA multilingüe fusionada | Licencia | Formato |
|---|---|---|---|---|---|
| queve-ai/Qwen4-35B-A3B-FP8-multilingual (este) | 56,8 B totales / 3 B activos | 131.072 tokens configurados | Sí (lm_head, escala 1,0) | Apache 2.0 | safetensors FP8 |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 56,8 B totales / 3 B activos | no disponible | No | Apache 2.0 | safetensors FP8 |
| queve-ai/Qwen4-35B-A3B-NVFP4-multilingual | no disponible | no disponible | Sí (misma LoRA, medida en NVFP4) | Apache 2.0 | NVFP4 (no especificado) |

La diferencia clave frente al base es la tasa de mezcla de idiomas en español (10,0 % frente a 68,8 % sin razonamiento). Frente a la variante NVFP4, el FP8 de este repositorio es más grande y pesado, pero ofrece una cuantización más cercana a precisión completa.

## Limitaciones y advertencias

- La corrección no es total: quedan un 10,0 % de respuestas en español con alguna palabra de otro idioma en la medición publicada.
- En inglés con razonamiento el LoRA empeora el resultado: 11,5 % frente a 6,2 % en NVFP4. El autor recomienda usar el modelo original si el uso principal es inglés con razonamiento.
- No se midieron inglés ni respuestas con razonamiento en FP8, solo en NVFP4; los datos de FP8 son exclusivamente de español sin razonamiento.
- No se comparó la calidad con y sin LoRA en FP8. En NVFP4 las tareas de agente mejoran ligeramente (212 frente a 208 de 216), pero no hay evidencia equivalente para FP8.
- Dejar `presence_penalty` a 0: con 1,5 la mezcla de idiomas aumenta (medido en NVFP4).
- Solo se optimizó y midió español e inglés; el comportamiento en otros idiomas depende de lo que declare el autor de la LoRA.
- Requiere una imagen de vLLM con parsers `qwen4`; la versión 0.35.0 no los incluye, y el tokenizer se toma del repo original con una revisión concreta.
- Se necesita RAM del host significativa (unos 20 GB para la tabla de n-gramas) además de la VRAM.
- Licencia Apache 2.0, sin restricciones comerciales declaradas; los cambios respecto al original se limitan a `lm_head` y a la página del repositorio.
- Riesgo de alucinación: no hay datos publicados específicos en la información disponibles; debe evaluarse en el dominio de uso antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/queve-ai/Qwen4-35B-A3B-FP8-multilingual
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante NVFP4 con la misma LoRA: https://huggingface.co/queve-ai/Qwen4-35B-A3B-NVFP4-multilingual
- Guía de motores y modelos del autor: https://queve-ai.github.io/engines-models/latest/
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
