# NiceThoughtsRanch/Qwen-Image-2.1-step90000-W4A8-ConvRot

## Resumen

Qwen-Image-2.1-step90000-W4A8-ConvRot es una versión cuantizada en formato W4A8 con rotación de convoluciones (ConvRot) del checkpoint step-90000 de Qwen-Image 2.1, un modelo de difusión para generación de imágenes. El artefacto ha sido subido por el usuario NiceThoughtsRanch como espejo de preservación desde un banco ComfyUI gobernado, con fecha de diciembre de 2026. El archivo se distribuye en formato safetensors compatible con ComfyUI (`qwen-image-2.1-step90000-W4A8-ConvRot-comfy.safetensors`, 4.203.415.840 bytes).

El modelo deriva de una fusión de LoRA realizada con musubi-tuner (fuente: `qwen21_full1024_r128-step00090000`), lo que indica que se trata de un checkpoint afinado sobre Qwen-Image 2.1 en un paso concreto de entrenamiento. La cuantización W4A8 (pesos de 4 bits, activaciones de 8 bits) y la técnica ConvRot buscan reducir el tamaño y los requisitos de memoria para su uso en entornos ComfyUI, manteniendo la fidelidad respecto al checkpoint original.

Es relevante para desarrolladores que trabajan con pipelines de generación de imágenes en ComfyUI y necesitan una versión compacta de Qwen-Image 2.1 para despliegue en GPU con VRAM limitada. No obstante, la model card no documenta licencia, idiomas ni resultados de benchmarks, y clasifica el artefacto como "DORMANT" en el censo del autor, por lo que debe tratarse como una copia de preservación más que como una distribución oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (checkpoint de Qwen-Image 2.1, derivado de fusion LoRA con musubi-tuner); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 (pesos 4 bits, activaciones 8 bits) con ConvRot |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica que no se registra licencia en el artefacto y remite a los terminos del publicador upstream) |
| Formato de pesos | safetensors (archivo `qwen-image-2.1-step90000-W4A8-ConvRot-comfy.safetensors`, 4.203.415.840 bytes) |

## Arquitectura y entrenamiento

El artefacto es un checkpoint de un modelo de difusión de la familia Qwen-Image 2.1, en su paso 90000, obtenido mediante una fusión de LoRA realizada con musubi-tuner (la fuente registrada es `qwen21_full1024_r128-step00090000`, lo que sugiere un LoRA de rango 128 sobre una resolución base de 1024). Posteriormente se aplicó una cuantización W4A8 con ConvRot, una técnica de rotación de convoluciones orientada a reducir el error de cuantización en pesos de 4 bits y activaciones de 8 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se empleó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. La model card únicamente registra la procedencia del archivo, su hash SHA-256 (`d44d7ac82131f0c535961e5226b98a9e832ebdfb62e603c007924004bf20850f`) y su clasificación como "DORMANT" en el censo del autor.

## Capacidades

- Generación de imágenes a partir de texto (modelo de difusión de la familia Qwen-Image 2.1), según se deduce del tipo de checkpoint y de su empaquetado para ComfyUI.
- Integración directa con ComfyUI mediante el formato `-comfy.safetensors` y la ruta de destino `models/diffusion_models/`.
- Cuantización W4A8 con ConvRot para reducir el footprint de memoria en inferencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de imágenes en ComfyUI con VRAM limitada: el formato W4A8 reduce el peso del checkpoint a unos 4,2 GB, lo que permite cargarlo en GPU de consumo con 8-12 GB de VRAM junto con el resto del pipeline de difusión.
- Preservación de artefactos de modelos: el autor lo clasifica explícitamente como espejo de preservación con hash verificable, útil para archivar checkpoints que podrían desaparecer de los repositorios upstream.
- Reproducción de resultados de investigación: al derivar de un LoRA concreto (`qwen21_full1024_r128-step00090000`), permite reproducir el comportamiento de ese paso de entrenamiento en un entorno controlado.
- Prototipado de pipelines de imagen en local: al estar empaquetado para ComfyUI, se puede integrar en flujos de trabajo existentes sin conversión adicional.
- Evaluación comparativa de técnicas de cuantización: útil para medir el impacto de W4A8 + ConvRot frente al checkpoint original en tareas de generación de imágenes.
- Archivado institucional o de laboratorio: el registro de procedencia (ruta del banco, hash, fecha) facilita la trazabilidad en entornos de investigación que requieren auditoría de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 4,2 GB; con W4A8 el checkpoint cabe en GPU de 8 GB de VRAM, aunque el pipeline completo de difusión (VAE, text encoder, buffers de activación) requiere VRAM adicional no especificada.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del checkpoint, es plausible su uso en RTX 3060 12 GB, RTX 4070, RTX 4090 y GPUs de datacenter (A100, H100), pero no hay confirmación del autor.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 8 GB o más, sujeto al resto del pipeline.
- Opciones de despliegue: ComfyUI (formato nativo `-comfy.safetensors`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-step90000-W4A8-ConvRot | no disponible | no disponible | no disponible | no disponible | Hugging Face (espejo de preservación) |
| Qwen-Image 2.1 (checkpoint original) | no disponible | no disponible | no disponible | no disponible en esta ficha | Repositorio upstream de Qwen |
| Alternativas de difusión comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia no registrada: la model card indica explícitamente que no se registra licencia en el artefacto ni en los registros del autor, y remite a los términos del publicador upstream. No debe asumirse uso comercial permitido sin verificar la licencia de Qwen-Image 2.1.
- Clasificación "DORMANT": el propio autor etiqueta el artefacto como inactivo en su censo, lo que sugiere que no es una distribución mantenida ni soportada.
- Procedencia de preservación: es un espejo subido desde un banco ComfyUI privado, no una publicación oficial del equipo de Qwen.
- Sin benchmarks ni documentación de capacidades: no hay datos de calidad de generación, fidelidad respecto al checkpoint original ni degradación introducida por la cuantización W4A8.
- Sin información sobre sesgos, alucinación visual, idiomas soportados ni restricciones de contexto.
- Riesgo de reproducibilidad: aunque se proporciona el hash SHA-256, no se documenta la versión de ComfyUI, musubi-tuner ni del checkpoint base necesarios para reproducir el pipeline.
- El tamaño del repo (4,2 GB) y la ausencia de metadatos de pipeline en Hugging Face limitan la integración automática con herramientas estándar.

## Enlaces

- Hugging Face: https://huggingface.co/NiceThoughtsRanch/Qwen-Image-2.1-step90000-W4A8-ConvRot
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
