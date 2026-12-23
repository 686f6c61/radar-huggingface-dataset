# Prabha0018/Qwen3.5-27B-Claude-4.6-Opus-Reasoning-Distilled

## Resumen

Qwen3.5-27B-Claude-4.6-Opus-Reasoning-Distilled es un ajuste fino supervisado (SFT con LoRA) del modelo denso Qwen/Qwen3.5-27B de 27.781.427.952 parámetros, publicado por el usuario Prabha0018 y entrenado con la librería Unsloth 2026.3.3 sobre Transformers 5.2.0. Su objetivo es destilar cadenas de razonamiento (chain-of-thought) estructuradas procedentes de interacciones con Claude-4.6 Opus, de modo que el modelo planifique paso a paso dentro de etiquetas think antes de responder.

El problema que aborda es concreto: el Qwen3.5 base tiende a producir razonamiento transicional excesivo y repetitivo en consultas simples, y en entornos de agentes de código (Claude Code, OpenCode) el fallo de la plantilla Jinja oficial al no soportar el rol "developer" provoca cierres. Este ajuste corrige ambos puntos: adopta un patrón de razonamiento más compacto y soporta nativamente el rol developer sin parches de plantilla.

Es relevante ahora porque demuestra que un ajuste fino de bajo coste (entrenamiento autofinanciado, reproducible en Google Colab) puede mejorar de forma medible la autonomía y estabilidad de un modelo de 27B en tareas agénticas de varios minutos, manteniendo la licencia Apache 2.0 del modelo base y una modalidad declarada image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), modalidad image-text-to-text |
| Parametros totales | 27.781.427.952 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el autor menciona modelos cuantizados de Qwen3.5 en pruebas de la comunidad, sin detallar formatos) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 55,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-27B, un transformer denso de 27.781.427.952 parámetros con pipeline image-text-to-text. El ajuste se realizó mediante Supervised Fine-Tuning (SFT) con LoRA, sin RLHF ni DPO documentados, usando Unsloth 2026.3.3 y Transformers 5.2.0. El pipeline declarado es: modelo base Qwen3.5-27B, SFT + LoRA y modelo final solo texto en su variante de razonamiento destilada.

Los datos de entrenamiento provienen de dos conjuntos publicados en el Hub: nohurry/Opus-4.6-Reasoning-3000x-filtered y Jackrong/Qwen3.5-reasoning-700x. No se indica el número total de tokens ni la composición exacta del dataset. La innovación técnica destacable es la imitación estructural de las cadenas de razonamiento de Claude-4.6 Opus, que sustituye los bucles cognitivos redundantes del modelo base por un andamiaje explícito del tipo "Let me analyze this request carefully: 1..2..3...", reduciendo la verbosidad sin perder profundidad analítica. Además, el ajuste repara la plantilla Jinja para aceptar el rol "developer" y evita que el modo thinking se desactive silenciosamente.

## Capacidades

- Generación de texto con modo de razonamiento explícito (etiquetas think) y cadenas de pensamiento estructuradas.
- Razonamiento multi-paso con planificación numerada y verificación secuencial de consistencia.
- Soporte de tool calling / function calling, con rendimiento estable según las pruebas de la comunidad citadas.
- Uso en entornos de agentes: el autor reporta ejecuciones autónomas de más de 9 minutos sin intervención humana, esperando respuestas de herramientas, leyendo salidas y autocorrigiendo errores.
- Soporte nativo del rol "developer" en la plantilla de chat, compatible con Claude Code y OpenCode sin parches ChatML.
- Capacidades multimodales declaradas por el pipeline image-text-to-text del modelo base (la model card no detalla el alcance de visión en el ajuste).
- Capacidades multilingües limitadas a inglés y chino según los metadatos.

## Casos de uso

- Agentes de programación autónomos: integrado en Claude Code u OpenCode, el modelo mantiene el modo thinking activo y ejecuta bucles de edición-verificación durante varios minutos, autocorrigiendo errores sin reinicios manuales.
- Generación de código en pipelines de CI/CD: el soporte de tool calling permite invocar linters, ejecutar tests y leer resultados dentro de un flujo automatizado de revisión.
- Resolución de problemas matemáticos y lógicos: el andamiaje de razonamiento en cinco pasos (objetivo, descomposición, restricciones, plan, ejecución) es adecuado para problemas que requieren verificación intermedia.
- Asistentes de análisis técnico multi-turno: la reducción de razonamiento redundante respecto al base mejora la eficiencia en consultas simples sin sacrificar profundidad en las complejas.
- Automatización de documentación: el autor reporta que el modelo puede generar un README de forma autónoma como parte de una tarea agéntica.
- Evaluación comparativa de cuantizaciones: las pruebas de la comunidad lo señalan como la variante de 27B con tool calling estable frente a otras cuantizaciones de Qwen3.5, útil como referencia en estudios de cuantización.
- Reproducción educativa de ajuste fino: el repositorio de guía y el PDF permiten reproducir el pipeline completo en Google Colab con Unsloth.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye capturas de pruebas de tool calling realizadas por el usuario @Chris Klaus y pruebas de la comunidad por @sudoing en una RTX 3090, pero sin valores tabulados. Los datos cualitativos reportados son: ejecución autónoma de más de 9 minutos sin intervención, modo thinking confirmado en logs (thinking=1) y ausencia de bloqueos en entornos de agentes de código.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 27.781.427.952 parámetros en safetensors (55,6 GB en fp16/bf16), la inferencia en precisión completa requiere del orden de 56 GB de VRAM más overhead de contexto.
- GPU recomendadas: no especificadas por el autor; por tamaño, A100 80 GB o H100 para precisión completa, y GPUs de 24 GB (RTX 3090/4090) solo con cuantización.
- Cabe en GPU de consumo: sí, según la prueba de la comunidad ejecutada en una única RTX 3090, lo que implica el uso de cuantización (formato concreto no disponible).
- Opciones de despliegue: no se listan explícitamente; los pesos están en safetensors y el entrenamiento usó Unsloth/Transformers 5.2.0, por lo que la ruta natural es Transformers o vLLM; no hay confirmación de GGUF ni de soporte en llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-Claude-4.6-Opus-Reasoning-Distilled | 27.781.427.952 | No disponible | Sin benchmarks numericos; mejor autonomia agentica reportada que el base | apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3.5-27B (base) | 27.781.427.952 | No disponible | Referencia; segun el autor, se bloquea o congela en ejecuciones agenticas largas | apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3.5 (segun pruebas de la comunidad) | No disponible | No disponible | Tool calling inestable comparado con esta variante | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de otros desarrolladores de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3.5 y de datos de razonamiento de Claude, puede heredar sesgos de ambos.
- Riesgo de alucinación: no evaluado con benchmarks; el modo thinking explícito no elimina el riesgo en tareas factuales.
- Limitaciones de contexto e idioma: solo se declaran inglés y chino; no hay datos sobre el rendimiento en castellano ni sobre la longitud de contexto efectiva.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-27B y de los datasets de destilación (nohurry/Opus-4.6-Reasoning-3000x-filtered y Jackrong/Qwen3.5-reasoning-700x), cuyos términos no se detallan.
- Caveat de producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y las mejoras se apoyan en pruebas anecdóticas de la comunidad (un usuario en RTX 3090, otro en tool calling) sin evaluación reproducible publicada.
- La model card menciona que el ajuste es "text-only" en su variante de razonamiento, pese al pipeline image-text-to-text del Hub; la capacidad de visión efectiva no está confirmada.
- El tamaño del repo (55,6 GB) implica que el despliegue en GPU de consumo exige cuantización, con el posible impacto en tool calling que el propio autor señala para otras cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Prabha0018/Qwen3.5-27B-Claude-4.6-Opus-Reasoning-Distilled
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de destilación: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset de destilación: https://huggingface.co/datasets/Jackrong/Qwen3.5-reasoning-700x
- Repositorio de guía de ajuste fino: https://github.com/R6410418/Jackrong-llm-finetuning-guide.git
- Guía completa en PDF: https://github.com/R6410418/Jackrong-llm-finetuning-guide/blob/main/guidePDF/Qwopus3-5-27b-Colab_complete_guide_to_llm_finetuning.pdf
- Unsloth: https://unsloth.ai
