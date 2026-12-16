# rockerBOO/heretic-ara-seed2-t116-Qwen-Image-2.1-PE-I2I-convrot-int8

## Resumen

Heretic Edit Prompt Enhancer (seed2-t116) INT8 es una versión cuantizada a 8 bits del modelo Qwen-Image-2.1-PE-I2I, un "prompt enhancer" multimodal de Qwen diseñado para reescribir instrucciones de edición de imagen. El usuario proporciona una imagen y una instrucción breve (por ejemplo, "haz que sea de noche") y el modelo genera un prompt de edición detallado que Qwen-Image-2.1 puede seguir para producir la imagen editada. La versión original ha sido modificada con la herramienta Heretic para eliminar rechazos (comportamiento "uncensored") y posteriormente comprimida a INT8 mediante cuantización ConvRot.

El modelo lo publica el usuario rockerBOO en Hugging Face, partiendo del modelo base Qwen/Qwen-Image-2.1-PE-I2I de Qwen. La cuantización reduce el tamaño del repositorio de 18,8 GB (BF16) a 11,9 GB (INT8), bajando el requisito de VRAM de aproximadamente 19 GB a unos 12 GB, lo que permite ejecutarlo en GPUs de consumo con soporte INT8 (RTX 20-series o posteriores). Está pensado para integrarse en ComfyUI como text encoder dentro de un flujo de edición de imagen.

Su relevancia radica en que hace accesible un modelo de reescritura de prompts para edición de imagen en hardware más modesto, manteniendo (según el autor) una calidad de reescritura cercana al modelo completo en un conjunto reducido de pruebas. No obstante, se trata de un modelo de investigación con licencia no comercial y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión + modelo de lenguaje con atención lineal y MLP); arquitectura exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 ConvRot (group size 256, escala por fila); embeddings, lm_head, norms, in_proj_a/b, conv1d y torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License Agreement (solo investigación y evaluación, no uso comercial) |
| Formato de pesos | safetensors (comfy_quant) |

## Arquitectura y entrenamiento

El modelo es una cuantización del modelo base rockerBOO/Qwen-Image-2.1-PE-I2I-heretic-ara-seed2-t116, que a su vez deriva de Qwen/Qwen-Image-2.1-PE-I2I. La arquitectura subyacente combina una torre de visión con un modelo de lenguaje que incluye capas de atención estándar (self_attn con proyecciones q/k/v/o) y capas de atención lineal (linear_attn con in_proj_qkv, in_proj_z y out_proj), además de bloques MLP con gate_proj, up_proj y down_proj. El pipeline declarado es image-text-to-text.

La cuantización se realizó con la herramienta convert_to_quant aplicando INT8 ConvRot con group size 256 y escala por fila, afectando a 200 tensores (todas las proyecciones de atención y MLP del modelo de lenguaje). ConvRot aplica una rotación de Hadamard antes de cuantizar para reducir valores atípicos (outliers), técnica descrita en arXiv:2512.03673. Los embeddings, el lm_head, las normalizaciones, in_proj_a/in_proj_b, las convoluciones 1D y la torre de visión se mantienen en BF16. El modelo base fue previamente modificado con Heretic para eliminar rechazos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reescritura de prompts para edición de imagen: recibe una imagen y una instrucción de edición breve y genera un prompt detallado para Qwen-Image-2.1.
- Comprensión de imagen (image-text-to-text) mediante torre de visión.
- Generación de texto en inglés (idiomas no especificados en la ficha).
- Comportamiento "uncensored" tras la modificación con Heretic (sin rechazos).
- Integración con ComfyUI como text encoder (tipo `moss_image`) conectado a un nodo TextGenerate.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento.

## Casos de uso

- Edición de imagen asistida en ComfyUI: el modelo actúa como paso intermedio entre la instrucción del usuario y el generador de imagen, transformando una orden corta en un prompt detallado que Qwen-Image-2.1 ejecuta. Es adecuado porque su función específica es precisamente esa reescritura.
- Flujos de trabajo de edición por lotes: al integrarse como text encoder en ComfyUI, puede procesar múltiples pares imagen-instrucción en un pipeline automatizado de edición.
- Prototipado de herramientas creativas: desarrolladores que construyen interfaces de edición de imagen conversacional pueden usar el modelo para mejorar la calidad de los prompts generados por usuarios no expertos.
- Investigación sobre edición de imagen guiada por lenguaje: el modelo sirve como componente de evaluación en estudios sobre cómo la calidad del prompt afecta al resultado de la edición.
- Evaluación de técnicas de cuantización: al ser una cuantización INT8 con ConvRot, es útil para investigar el impacto de la compresión en modelos multimodales de reescritura de prompts.
- Despliegue en hardware de consumo: gracias a sus ~12 GB de VRAM, permite experimentar con reescritura de prompts para edición de imagen en GPUs RTX 20-series o superiores, algo inviable con la versión BF16 de ~19 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el modelo se probó únicamente para verificar su correctitud: carga en ComfyUI y sus prompts reescritos coinciden estrechamente con los del modelo completo en un conjunto pequeño de prompts de prueba.

## Requisitos de hardware

- VRAM estimada: ~12 GB para inferencia en INT8 (frente a ~19 GB del modelo BF16 original de 18,8 GB).
- GPU recomendadas: NVIDIA con soporte INT8 (RTX 20-series o posteriores); no se requiere Blackwell.
- Cabe en GPU de consumo con al menos 12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090).
- Opciones de despliegue: ComfyUI con soporte de checkpoints cuantizados (`comfy_quant`); el offloading de ComfyUI permite ejecutarlo con menos de 12 GB de VRAM a costa de mayor lentitud.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (INT8) | no disponible | no disponible | safetensors, 11,9 GB | Qwen Research (no comercial) | Cuantizado INT8 ConvRot, ~12 GB VRAM, sin rechazos |
| rockerBOO/Qwen-Image-2.1-PE-I2I-heretic-ara-seed2-t116 (BF16) | no disponible | no disponible | safetensors, 18,8 GB | Qwen Research (no comercial) | Modelo base sin cuantizar, ~19 GB VRAM, sin rechazos |
| Qwen/Qwen-Image-2.1-PE-I2I (original) | no disponible | no disponible | no disponible | Qwen Research (no comercial) | Modelo original de Qwen, con rechazos |

## Limitaciones y advertencias

- Licencia Qwen Research License Agreement: uso exclusivamente de investigación y evaluación, prohibido el uso comercial.
- Los pesos están modificados respecto al original (decensored con Heretic y luego cuantizados); las atribuciones y avisos de modificación están en el archivo NOTICE.
- Al eliminar los rechazos, el modelo puede generar contenido que el modelo original bloquearía; debe usarse con cautela en producción.
- No se han publicado benchmarks; la calidad solo se verificó de forma cualitativa en un conjunto pequeño de prompts.
- La cuantización INT8 puede introducir degradación respecto al modelo BF16, aunque el autor afirma que los prompts reescritos coinciden estrechamente.
- Longitud de contexto e idiomas soportados no disponibles.
- Requiere una versión reciente de ComfyUI capaz de cargar checkpoints cuantizados (`comfy_quant`) y configurar el CLIPLoader con tipo `moss_image`.
- Riesgo de alucinación en la reescritura de prompts no cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rockerBOO/heretic-ara-seed2-t116-Qwen-Image-2.1-PE-I2I-convrot-int8
- Modelo base (BF16, uncensored): https://huggingface.co/rockerBOO/Qwen-Image-2.1-PE-I2I-heretic-ara-seed2-t116
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen-Image-2.1-PE-I2I
- Heretic (herramienta de eliminación de rechazos): https://github.com/p-e-w/heretic
- Paper de ConvRot: https://arxiv.org/abs/2512.03673
- Herramienta de cuantización convert_to_quant: https://github.com/silveroxides/convert_to_quant
