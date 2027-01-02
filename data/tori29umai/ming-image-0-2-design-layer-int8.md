# tori29umai/Ming-Image-0.2-Design-Layer-INT8

## Resumen
Ming-Image-0.2-Design-Layer-INT8 es una conversión comunitaria cuantizada a INT8 del checkpoint inclusionAI/Ming-Image-0.2-Design-Layer, publicada por el usuario tori29umai en Hugging Face. El paquete aplica cuantización simétrica INT8 por fila de salida (valores INT8 con escalas FP32 por fila) sobre los pesos lineales del MLLM, los conectores, el diffusion transformer y proyecciones MLP pequeñas, conservando en BF16 únicamente los tensores que no se cuantifican (embeddings, VAE y un subconjunto mínimo del modelo base). El resultado es un paquete autónomo de inferencia que reduce el tamaño del checkpoint original de 65,19 GB (60,72 GiB) a aproximadamente 30,25 GB (28,17 GiB), es decir, un 53,6% menos de espacio en disco. Es relevante porque permite ejecutar un modelo multimodal de imagen de gran tamaño en GPUs de consumo o en estaciones de trabajo con VRAM limitada, sin depender de ComfyUI ni de png2clip. El paquete incluye el loader consciente de la superposición de pesos (weight overlay), la configuración, el tokenizer y una CLI mínima de inferencia para Windows con CUDA. La arquitectura subyacente es bailingmm_moe_v2_lite, un modelo multimodal de tipo MoE con un diffusion transformer para la generación de capas de diseño.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailingmm_moe_v2_lite (MLLM MoE + diffusion transformer) |
| Parametros totales | no disponible (checkpoint original de 65,19 GB en BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 simétrico por fila de salida (valores INT8 + escalas FP32); tensores restantes en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (con quantization.json e índices de componentes) |

## Arquitectura y entrenamiento
El modelo base es inclusionAI/Ming-Image-0.2-Design-Layer, revisión 8cee63bf56703672f8a3a3b0a92fb34b9424d1ec, con arquitectura bailingmm_moe_v2_lite. Se trata de un modelo multimodal que combina un MLLM con mezcla de expertos (MoE) para la comprensión de la entrada y un diffusion transformer para la generación de imagen, orientado a la descomposición en capas de diseño. La conversión INT8 cuantiza los pesos lineales del MLLM (expertos y capas lineales adicionales), los conectores, las capas lineales del diffusion transformer y proyecciones MLP pequeñas, manteniendo en BF16 los embeddings de tokens, el VAE y los tensores no modificados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El paquete es una conversión comunitaria independiente, no una publicación oficial de inclusionAI. Incluye el código fuente fijado de la arquitectura Ming y una CLI de inferencia mínima. En la actualización de código del 2026-12-30 se corrigieron tres puntos: los píxeles normalizados de la entrada de visión se procesan en BF16 en lugar de truncarse a INT8 antes del vision tower; el muestreador usa el shift fijo de scheduler_config.json (6.0) en lugar de un shift dinámico; y las escalas de fila INT8 se mantienen en FP32 mientras las capas siguen el dtype de su bias sin cuantizar. Estos cambios modifican las imágenes generadas para una misma semilla, aunque los pesos no cambian.

## Capacidades
- Generación de imágenes orientada a descomposición en capas de diseño (salidas RGBA por capa, controlables con el parámetro --layers).
- Comprensión multimodal de la imagen de entrada mediante el vision tower del MLLM.
- Generación condicionada por prompt de texto, configurable mediante --prompt.
- Control de la inferencia mediante parámetros de pasos (--steps) y semilla (--seed).
- Inferencia autónoma sin dependencias de ComfyUI ni png2clip.
- Ejecución en Windows con CUDA mediante una CLI incluida en el repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe explícito.

## Casos de uso
- Descomposición de diseños en capas para flujos de edición gráfica: el modelo genera archivos RGBA por capa a partir de una imagen de entrada, lo que permite reconstruir un diseño en un editor de capas sin segmentación manual.
- Prototipado de assets gráficos en pipelines de diseño: la CLI permite generar capas con un prompt y un número de capas definido, integrándose en scripts de automatización de producción gráfica.
- Evaluación de modelos cuantizados en investigación: el paquete permite medir el impacto de la cuantización INT8 por fila frente al checkpoint BF16 original con la misma semilla y prompt.
- Despliegue en estaciones de trabajo con VRAM limitada: al reducir el peso en disco de 65,19 GB a 30,25 GB, el modelo puede cargarse en GPUs de consumo de gama alta o en equipos con menos memoria que el checkpoint original.
- Reproducción académica de arquitecturas MoE multimodales: el repositorio incluye el código de arquitectura fijado y el loader, lo que facilita experimentos reproducibles sin descargar el checkpoint completo de 65 GB.
- Integración en herramientas de diseño asistido por IA en local: el paquete es autónomo y no requiere servicios en la nube ni ComfyUI, lo que simplifica el despliegue en entornos con requisitos de privacidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el paquete ocupa 30,25 GB (28,17 GiB) en disco, de los cuales unos 1,86 GB son tensores BF16 sin cuantizar, por lo que la VRAM de inferencia será del orden de decenas de GB.
- GPU recomendadas: no disponibles; la CLI está pensada para Windows con CUDA y se instala torch 2.11.0 con torchvision 0.26.0 para CUDA 13.0.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del paquete sugiere que no cabe en GPUs de consumo de gama media y que requeriría modelos de gama alta o múltiples GPUs.
- Opciones de despliegue: CLI propia incluida en el repositorio (infer_ming.py) con loader consciente de la superposición de pesos; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la CLI permite ajustar --steps y --layers, que afectan directamente al tiempo de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-Layer-INT8 (este) | no disponible (30,25 GB en disco) | no disponible | sin benchmarks | MIT | Hugging Face, 37 descargas |
| inclusionAI/Ming-Image-0.2-Design-Layer (base) | no disponible (65,19 GB en BF16) | no disponible | sin benchmarks | MIT | Hugging Face |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Es una conversión comunitaria independiente, no una publicación oficial de inclusionAI; no hay garantía de soporte ni de mantenimiento.
- La cuantización INT8 introduce pérdida de precisión frente al checkpoint BF16 original; las comparativas de calidad no se han publicado.
- Los idiomas soportados no están documentados.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa del impacto de la cuantización en la calidad de las imágenes generadas.
- Los cambios de código del 2026-12-30 alteran las imágenes generadas para una misma semilla respecto a versiones anteriores.
- La CLI documentada está orientada a Windows con CUDA; otros sistemas operativos no están cubiertos en la documentación.
- Licencia MIT: permite uso comercial, pero incluye la licencia y el aviso de copyright de inclusionAI, que deben conservarse.
- No se documentan limitaciones de contexto ni sesgos conocidos del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/tori29umai/Ming-Image-0.2-Design-Layer-INT8
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
