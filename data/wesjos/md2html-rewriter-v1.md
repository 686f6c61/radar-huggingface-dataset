# wesjos/MD2HTML-rewriter-v1

## Resumen

MD2HTML-rewriter-v1 es un ajuste fino de Qwen/Qwen3.5-4B, desarrollado por el usuario wesjos, que convierte una respuesta en texto plano de un asistente en una única tarjeta HTML semántica. La entrada es la pregunta del usuario más la respuesta en texto plano; la salida es un fragmento `<div class="ai-view">…</div>` que preserva hechos, números, fórmulas, tablas, listas y código sin añadir ni eliminar información. El modelo tiene 4.539.265.536 parámetros y se distribuye en safetensors en bf16, con una licencia Apache-2.0 heredada del modelo base.

El entrenamiento se realizó en dos etapas: un ajuste fino completo (SFT) sobre 2.464 filas y una posterior etapa de RL con GRPO usando LoRA r16 sobre base cuantizada en 4 bits. El modelo está orientado a pipelines de renderizado de respuestas de asistentes conversacionales, con soporte para chino e inglés. Su relevancia actual radica en que permite separar la generación de contenido de su presentación visual, aplicando un postprocesado estructurado sobre respuestas ya generadas por otro modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con torre de texto y torre de visión; solo se ajustó la torre de texto) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó un límite de secuencia de 8192 tokens) |
| Tipos de cuantizacion | bf16 en los pesos publicados; convertible a GGUF mediante `convert_hf_to_gguf.py` (arquitectura `qwen35`) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, 3 shards) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-4B, con clase `Qwen3_5ForConditionalGeneration`, tokenizer y tokens especiales sin cambios (`len=248077`, `<|im_end|>`=248046). Solo se ajustó la torre de texto; la torre de visión es la original del modelo base, byte a byte idéntica (297 tensores). La capa `mtp.*` del modelo base (15 tensores) no se incluye en la distribución, y transformers 5.x carga 723/723 parámetros sin ella.

El entrenamiento consta de dos etapas. La primera es un ajuste fino completo (SFT) sobre 2.464 filas con límite de secuencia de 8192, batch global de 32, learning rate 1e-5 con decaimiento coseno hasta 1e-6, weight decay 0.1 y optimizador Adafactor; se seleccionó el checkpoint del paso 60 (época 0.78, val loss 0.0368, train ≈ 0.021). La segunda etapa es GRPO con LoRA r16, α32 y base en 4 bits, group size 4, batch 4, lr 1e-5 coseno, β 0.04, T=1.0, top_p 0.95 y máximo de 3072 tokens de finalización; se detuvo en el paso 390 de 500 y se fusionaron los pesos del checkpoint 350. Las recompensas provienen de StartLux-Decision-v1.1-9B (escala 0-4, peso igual): una mide la retención de información entre la respuesta original y el texto plano de la tarjeta renderizada, y otra evalúa la estética de una captura de página completa de 940 px. Las medias de recompensa en ventana pasaron de 1.467 (pasos 1-50) a un pico de 1.569 (251-300) y 1.499 (351-390), con KL estable en 0.003-0.004.

## Capacidades

- Re-renderizado de texto plano a HTML semántico: emite un fragmento `<div class="ai-view">…</div>` a partir de una pregunta y una respuesta en texto plano.
- Preservación de contenido: mantiene hechos, números, fórmulas, tablas, listas y bloques de código sin añadir ni eliminar información.
- Generación directa de marcado: el template de chat fija `enable_thinking` a False por defecto, de modo que el modelo emite HTML directamente.
- Soporte bilingüe: chino e inglés, con datos de entrenamiento que cubren matemáticas, código, QA general e instrucciones en ambos idiomas.
- Compatibilidad con el pipeline `image-text-to-text` de transformers y con la interfaz conversacional de Qwen3.5.
- Compatibilidad con endpoints y conversión a GGUF/llama.cpp para despliegue local.
- No se documentan capacidades de tool calling, uso de agentes ni razonamiento multi-paso específicas para este ajuste.

## Casos de uso

- Renderizado de respuestas de asistentes conversacionales: tras generar una respuesta en texto plano con un modelo de chat, se pasa la pregunta y la respuesta a MD2HTML-rewriter-v1 para obtener una tarjeta HTML lista para insertar en una interfaz web, separando generación de contenido y presentación.
- Postprocesado en pipelines de chat multi-turno: el modelo conserva tablas, listas y bloques de código de la respuesta original, lo que permite mostrar respuestas técnicas (por ejemplo, explicaciones de código o resultados matemáticos) en un formato legible sin reescribir el contenido.
- Generación de documentación técnica en HTML: a partir de una explicación en texto plano sobre un tema (por ejemplo, "qué es GNU"), el modelo produce una tarjeta con secciones, llamadas de atención y resúmenes listos para un sitio estático.
- Integración en sistemas de atención al cliente: las respuestas del asistente se renderizan como tarjetas consistentes con el estilo visual de la marca, aplicando CSS propio sobre las clases `.ai-view`, `.card`, `.callout` y `.summary`.
- Evaluación de calidad de respuestas: la recompensa de retención de información del entrenamiento sugiere que el modelo puede usarse para comprobar que el contenido de una respuesta se conserva íntegro al transformarlo a otro formato.
- Conversión de contenido educativo bilingüe (chino/inglés): respuestas sobre matemáticas o programación se transforman en tarjetas HTML para plataformas de aprendizaje.
- Despliegue local mediante llama.cpp: al ser convertible a GGUF, puede ejecutarse en entornos sin GPU para tareas de postprocesado por lotes.

## Benchmarks y rendimiento

Evaluación en validación retenida con 16 prompts estratificados (gsm8k 4, code 4, lima 4, zh 4); línea base = checkpoint SFT-60.

| Protocolo | SFT-60 base | MD2HTML-rewriter-v1 | Δ |
|---|---|---|---|
| Greedy (T=0), score /8 | 6.267 (gate 15/16) | 6.249 (gate 16/16) | −0.018 (no significativo) |
| Muestreo T=1.0, G=4 (64 muestras), normalizado 0-2 | 1.400 | 1.440 | +0.040, t pareada=0.70, IC 95% [−0.083, +0.163] (no significativo) |

El autor indica que la etapa de RL produjo mejoras pequeñas y no estadísticamente significativas en esta validación reducida; la única mejora clara es la corrección de una tarjeta con `<div>` desbalanceado (gate de formato de 15/16 a 16/16). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB para los pesos (4.539 M de parámetros × 2 bytes) más memoria para el contexto y activaciones; el tamaño del repositorio es de 9,1 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 con contexto largo; RTX 4090 (24 GB) suficiente para bf16 con margen.
- GPU de consumo: cabe en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits; en bf16 requiere al menos 10-12 GB de VRAM.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), endpoints compatibles, y llama.cpp/GGUF tras conversión con `convert_hf_to_gguf.py` (arquitectura `qwen35`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MD2HTML-rewriter-v1 | 4.539 M | no disponible (entrenado con límite de 8192) | score 6.249/8 en validación propia (16 prompts) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | 4.539 M (base) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| SFT-60 checkpoint (base de este modelo) | 4.539 M | no disponible | score 6.267/8 en validación propia | Apache-2.0 | no distribuido |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (reescritura de texto a HTML) en la información proporcionada.

## Limitaciones y advertencias

- Solo se entrenó la torre de texto (SFT + GRPO); la torre de visión es la original de Qwen/Qwen3.5-4B y no se ha ajustado para la tarea.
- El modelo emite solo marcado HTML; no incluye CSS, por lo que el usuario debe aportar estilos para `.ai-view`, `.card`, `.callout` y `.summary`.
- Idiomas limitados a chino e inglés; no se documenta soporte para otros idiomas.
- Las mejoras de la etapa de RL no son estadísticamente significativas en la validación retenida; el autor lo describe como una línea base v1, no como una mejora grande de calidad.
- Riesgo de alucinación no evaluado explícitamente en la información disponible; la recompensa de retención de información se orienta a preservar contenido, pero no hay garantía formal.
- La capa `mtp.*` del modelo base no se incluye en la distribución, lo que puede afectar a cargadores que la esperen.
- Licencia Apache-2.0 heredada de Qwen/Qwen3.5-4B; no se documentan restricciones adicionales para uso comercial.
- El tamaño reducido de la validación (16 prompts) limita la fiabilidad estadística de las métricas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/MD2HTML-rewriter-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Demo (imágenes): https://huggingface.co/wesjos/MD2HTML-rewriter-v1/resolve/main/demo/en_gnu.png
- Demo (imágenes): https://huggingface.co/wesjos/MD2HTML-rewriter-v1/resolve/main/demo/zh_minecraft.png
