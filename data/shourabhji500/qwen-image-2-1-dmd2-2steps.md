# Shourabhji500/Qwen-Image-2.1-DMD2-2steps

## Resumen

Qwen-Image-2.1-DMD2-2steps es un adaptador LoRA de destilación para el modelo de difusión Qwen-Image-2.1, desarrollado por el usuario Shourabhji500 (la model card referencia el repositorio original de linoyts). Su función es reducir el coste de inferencia del modelo base: convierte el muestreo de 20 pasos en una ejecución de 2 pasos mediante DMD2 (Distribution Matching Distillation), manteniendo la calidad de edición por instrucción y de texto-a-imagen cerca del modelo profesor completo.

El adaptador es de rango 32 y se aplica exclusivamente a las proyecciones de atención (`to_q`, `to_k`, `to_v`, `to_out.0`), lo que preserva con mayor fidelidad la imagen de entrada en tareas de edición. Está pensado para pipelines interactivos y en tiempo real, donde la latencia de 20 pasos resulta prohibitiva. El repositorio ocupa 0,1 GB y se distribuye en formato safetensors para la librería diffusers.

La relevancia actual reside en la creciente demanda de generación y edición de imágenes de baja latencia: un LoRA de 2 pasos sobre un modelo de imagen de última generación permite multiplicar por diez el throughput sin reentrenar el modelo base. La licencia es la Qwen Research License, de uso exclusivamente no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusión Qwen-Image-2.1 (transformer de difusión con atención) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no declara parámetros en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; condicionamiento por prompt e imágenes) |
| Tipos de cuantizacion | no disponible (pesos LoRA en safetensors; el modelo base admite bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License (qwen-research), solo uso no comercial |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors`, `pytorch_lora_weights_v1_5.safetensors`) |
| Rango LoRA | 32 (alpha 32) |
| Módulos adaptados | atención únicamente (`to_q`, `to_k`, `to_v`, `to_out.0`) |
| Pasos de inferencia | 2 (sigmas fijas `[1.0, 0.5]`) |
| CFG en inferencia | 1.0 (sin CFG; guía del profesor integrada) |
| Modelo base | Qwen/Qwen-Image-2.1 |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se entrena con DMD2 (Distribution Matching Distillation), una técnica de destilación on-policy que iguala la distribución del estudiante con la del profesor sin emplear pérdidas de regresión ni GAN. El profesor es Qwen-Image-2.1 con guía CFG, y el estudiante aprende a replicar su salida en dos pasos. El LoRA es de rango 32 con alpha 32 y se limita a las proyecciones de atención; según la model card, esta restricción a atención (frente a adaptar también los bloques feed-forward) mantiene mayor fidelidad al condicionamiento y preserva mejor la imagen de entrada en edición.

El entrenamiento se realizó sobre imágenes multi-aspecto (~1 MP) durante 2000 pasos en una única GPU H100. El adaptador se entrena con un schedule de sigmas fijo `[1.0, 0.5]`, por lo que en inferencia debe configurarse el scheduler `FlowMatchEulerDiscreteScheduler` con `use_dynamic_shifting=False`, `shift=1.0` y `shift_terminal=None` para que los nodos se usen exactamente como se entrenaron. La versión V1.5 (2026-10-30) mejora la adherencia al prompt y la fidelidad de edición. El adaptador conserva la capacidad multi-referencia del modelo base, que acepta una lista de imágenes de condición referidas en el prompt como "Picture 1", "Picture 2", etc.

## Capacidades

- Edición de imágenes por instrucción en 2 pasos (sketch-to-photo, cambio de peinado, expresión, restauración fotográfica).
- Generación texto-a-imagen en 2 pasos omitiendo el argumento `image`.
- Composición multi-referencia: acepta una lista de imágenes de condición referenciadas en el prompt.
- Inferencia sin CFG (`true_cfg_scale=1.0`), con la guía del profesor integrada en el estudiante.
- Reducción de 20 pasos a 2 pasos, con mejora estimada de latencia de un orden de magnitud.
- Compatibilidad con el pipeline `QwenImage21Pipeline` de diffusers (rama dev).
- No se documentan capacidades de tool calling, agentes ni audio (no aplica a un modelo de imagen).

## Casos de uso

- Edición interactiva en tiempo real: con 2 pasos por generación, el adaptador permite previsualizaciones instantáneas mientras el usuario ajusta el prompt, algo inviable con los 20 pasos del modelo base.
- Herramientas de retoque fotográfico: restauración y cambio de estilo (claymation, sketch-to-photo) con fidelidad a la imagen de entrada gracias a la adaptación solo en atención.
- Generación de imágenes en producción de alta concurrencia: el menor número de pasos reduce el coste por imagen en GPUs de inferencia, útil para servicios con muchas peticiones.
- Composición multi-referencia: combinar elementos de varias imágenes (por ejemplo, colocar un objeto de "Picture 1" en un fondo de "Picture 2") en una sola pasada de 2 pasos.
- Prototipado rápido de pipelines de imagen: permite iterar sobre prompts y estilos con latencia baja antes de lanzar la generación final con el modelo completo.
- Investigación en destilación de modelos de difusión: sirve como referencia reproducible de DMD2 con LoRA de atención sobre un modelo de imagen reciente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye comparaciones cualitativas (imágenes de edición a 2 pasos frente a 20 pasos del modelo base) sin métricas numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del modelo base Qwen-Image-2.1, que la model card ejecuta en bfloat16 sobre CUDA. El adaptador LoRA en sí ocupa 0,1 GB.
- GPU recomendadas: el entrenamiento se realizó en una única H100; para inferencia se recomienda una GPU con memoria suficiente para el modelo base en bfloat16 (A100, H100 o equivalentes).
- GPU de consumo: no se confirma que quepa en GPUs de consumo; no disponible.
- Opciones de despliegue: diffusers con `QwenImage21Pipeline` (requiere build de la rama dev `qwenimage21-lora-training`, no disponible en PyPI). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no se publican cifras; la ventaja declarada es pasar de 20 pasos a 2 pasos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-2.1-DMD2-2steps (este) | LoRA de destilación DMD2 | 2 | Qwen Research (no comercial) | Hugging Face, diffusers dev |
| Qwen-Image-2.1 (base) | Modelo de difusión completo | 20 | Qwen Research (no comercial) | Hugging Face, diffusers |
| Otras destilaciones few-step de Qwen-Image | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia Qwen Research License: uso exclusivamente no comercial, de investigación y evaluación. El uso comercial requiere una licencia separada de Qwen.
- Al ser un derivado del modelo base, hereda sus sesgos y riesgos de alucinación visual (artefactos, incoherencias en la edición).
- La destilación a 2 pasos puede degradar la adherencia fina al prompt o los detalles frente al modelo de 20 pasos; la model card solo ofrece comparaciones cualitativas.
- Requiere configuración exacta del scheduler (`use_dynamic_shifting=False`, `shift=1.0`, `shift_terminal=None`) y sigmas fijas `[1.0, 0.5]`; otros ajustes pueden romper la calidad.
- Depende de una build de diffusers no publicada en PyPI (rama dev), lo que complica el despliegue en producción.
- No se documentan idiomas soportados ni cuantizaciones; el adaptador está pensado para bfloat16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Shourabhji500/Qwen-Image-2.1-DMD2-2steps
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Repositorio diffusers (rama dev): https://github.com/huggingface/diffusers/tree/qwenimage21-lora-training
