# netprojects/Inkling-2-Mini-MLX-4-8bit

## Resumen

Inkling-2-Mini-MLX-4-8bit es una conversión a MLX del modelo Inkling 2 Mini de Thinking Machines, pensada para ejecutarse en Apple Silicon. El modelo original es un mixture-of-experts con bucles de atención: 26,4B parámetros totales, unos 3,4B activos por token, 24 capas de las que las doce centrales se ejecutan tres veces (48 pasadas de capa por token), entrada de texto e imagen y hasta 1M tokens de contexto.

Esta build concreta mantiene los expertos enrutados exactamente como los publicó Thinking Machines: 4-bit NVFP4 en las capas 0–19 y 8-bit MXFP8 en las capas 20–23, reempaquetados a los formatos nativos nvfp4 y mxfp8 de MLX sin alterar valores. Atención, embeddings, capa de salida y codificador de visión permanecen en bf16. El resultado ocupa 19,5 GB más 0,64 GB del borrador de decodificación especulativa DSpark.

Es relevante porque permite ejecutar localmente en Macs de 64 GB o más un modelo de 26,4B con contexto de hasta 1M tokens y visión, manteniendo el 98,4% de coincidencia en el siguiente token respecto a la implementación de referencia en Transformers. Funciona con MLX-VLM 0.8.1 o superior directamente desde PyPI, con soporte de tool calling incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con torre de visión y bucle de capas (inkling2_loop) |
| Parametros totales | 26,4B |
| Parametros activos | ~3,4B por token (MoE) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | Routed experts en 4-bit NVFP4 (capas 0–19) y 8-bit MXFP8 (capas 20–23); atención, embeddings, capa de salida y visión en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 19,5 GB + 0,64 GB de borrador DSpark (mtp.safetensors) |

## Arquitectura y entrenamiento

Inkling 2 Mini es un modelo de mezcla de expertos con atención en bucle: 24 capas en las que las doce centrales se ejecutan tres veces, lo que da 48 pasadas de capa por token. El modelo base lo desarrolla Thinking Machines y esta conversión es obra de netprojects, que conserva la cuantización original de los expertos (NVFP4 y MXFP8) y repacks los tensores en formatos nativos de MLX. Incluye el codificador de visión para entrada image-text-to-text y un borrador de decodificación especulativa DSpark (mtp.safetensors) que acelera la decodificación.

No se han proporcionado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información disponible. La model card menciona que el modelo base tiene implementación en Transformers y que la última actualización de pesos de este repositorio (21 de noviembre de 2026) renombró los tensores de la puerta del bucle para que coincidieran con los usados por MLX-VLM, sin cambiar los valores.

## Capacidades

- Generación de texto con razonamiento configurable mediante `reasoning_effort`, con niveles `none`, `minimal`, `low`, `medium` (por defecto), `high`, `xhigh`, `max` o un valor numérico entre 0,0 y 0,99.
- Comprensión de imágenes (image-text-to-text): análisis de capturas de pantalla, errores de terminal, documentos visuales, etc.
- Tool calling y function calling, incluido en MLX-VLM 0.8.1 o superior.
- Conversación multi-turno con contexto de hasta 1M tokens.
- Decodificación especulativa opcional con el borrador DSpark (output greedy igual al del modelo salvo empates cercanos).
- Compatibilidad con LM Studio y MLX-VLM.
- Matemáticas y resolución de problemas: 47/50 en GSM8K con 50 preguntas según la model card.

## Casos de uso

- Análisis de imágenes en local: el modelo puede recibir capturas de pantalla o fotografías y responder preguntas sobre su contenido gracias al codificador de visión integrado, sin enviar datos a la nube.
- Asistente de código en el Mac: el soporte de tool calling y la ventana de hasta 1M tokens permiten integrarlo en flujos de edición y revisión de código con contexto extenso.
- Atención al cliente: la ventana de 1M tokens hace posible gestionar conversaciones muy largas con historial completo sin truncar.
- Procesamiento de documentos largos en local: análisis de informes, expedientes o transcripciones de gran extensión en un Mac de 64 GB o más.
- Investigación y pruebas de modelos MoE con bucle: útil para研究者 que quieran experimentar con decodificación especulativa DSpark y comparar cuantizaciones en Apple Silicon.
- Automatización de tareas multi-paso con agentes: el modelo admite razonamiento encadenado y llamadas a herramientas, adecuado para pipelines locales de automatización.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Coincidencia de siguiente token vs. implementación Transformers | 98,4% |
| Divergencia KL vs. implementación Transformers | 0,0018 |
| GSM8K (50 preguntas) | 47/50 |
| Memoria máxima con prompt de 8K tokens | 27,8 GB |
| Velocidad de decodificación (M5 Max, prompt 1K) | 64 tok/s con inkling2-mlx v0.2.9; 36 tok/s con MLX-VLM 0.8.5 |
| Velocidad de decodificación (M5 Max, prompt 16K) | 58 tok/s con inkling2-mlx; 40 tok/s con MLX-VLM |

## Requisitos de hardware

- Memoria unificada estimada: 27,8 GB de pico con un prompt de 8K tokens; se recomienda Mac de 64 GB o más según la model card (la descarga ocupa como máximo ~60% de la memoria del equipo).
- GPU recomendadas: Apple Silicon (se reportan mediciones en M5 Max); no está pensado para GPUs NVIDIA/AMD directamente, ya que usa MLX.
- No cabe en Macs de 16/24/32 GB; para esos equipos existen builds 2-bit, 2.5-bit, 3-bit y 4-bit de la serie LayerFit.
- Opciones de despliegue: MLX-VLM 0.8.1+, LM Studio, librería inkling2-mlx (v0.2.9) con kernels de decode/prefill propios y borrador DFlash2.
- Latencia y throughput: 64 tok/s en M5 Max con prompt de 1K con inkling2-mlx, 36 tok/s con MLX-VLM estándar; 58 frente a 40 tok/s con 16K de prompt.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX-4-8bit (este) | 26,4B (~3,4B activos) | Hasta 1M | 4/8-bit (experts) | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-LayerFit-MLX-4bit | 26,4B (~3,4B activos) | Hasta 1M | 4-bit | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (original) | 26,4B (~3,4B activos) | Hasta 1M | bf16 + NVFP4/MXFP8 | Apache 2.0 | Hugging Face |

No se han encontrado en la información disponible modelos comparables de otros desarrolladores con arquitectura de bucle similar; las alternativas más cercanas son otras builds del mismo modelo base.

## Limitaciones y advertencias

- El modelo puede razonar en exceso incluso con `reasoning_effort=none` y quedarse en bucles de razonamiento largos; la model card recomienda fijar siempre `max_tokens`.
- Restringido a Apple Silicon: no es ejecutable en GPUs NVIDIA/AMD sin reconversión.
- Requiere Macs de 64 GB o más para esta build concreta.
- La cuantización, aunque lossless respecto al formato original, no está verificada oficialmente por Thinking Machines; las métricas (coincidencia 98,4%, KL 0,0018) son del autor de la conversión.
- Hubo un renombrado de tensores el 21 de noviembre de 2026; si se descargó la build antes de esa fecha, hay que volver a descargarla.
- Existe riesgo de alucinación inherente a los LLM; no se han publicado datos específicos de sesgos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base por si añaden restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Builds alternativas: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit, https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit, https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit, https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
