# suvadityamuk/TRELLIS-text-large-diffusers-3d

## Resumen

TRELLIS-text-large-diffusers-3d es una conversión del modelo microsoft/TRELLIS-text-large al formato de la librería diffusers-3d, un port comunitario de Diffusers para generación 3D. El modelo original, desarrollado por Microsoft Research, resuelve el problema de text-to-3D: generar activos 3D completos (mallas, gaussian splats y campos de radiancia) a partir de una descripción textual. Esta conversión, publicada por el usuario suvadityamuk, empaqueta los pesos originales sin modificar en un pipeline cargable con AutoPipelineForTextTo3D.

La relevancia de esta ficha radica en que permite ejecutar TRELLIS-text-large en PyTorch puro (CPU o GPU) mediante una API unificada tipo Diffusers, sin depender del stack de renderizado original de Microsoft. El repositorio incluye los decodificadores compartidos con la variante de imagen para que el pipeline sea autocontenido. El tamaño del repo es de 3,9 GB y la licencia es MIT.

Arquitectónicamente, TRELLIS combina un text encoder CLIP con dos modelos de flujo (flow matching) en espacio latente 3D estructurado (SLAT): uno para estructura dispersa y otro para el latente SLAT, seguidos de decodificadores especializados para gaussian splats, malla y campo de radiancia. No se dispone de datos sobre el número exacto de parámetros ni de la longitud de contexto textual en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de flow matching en latente 3D estructurado (SLAT) con text encoder CLIP; DiT para estructura dispersa y para SLAT, más decodificadores Swin/conv3D |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada textual vía CLIP, 77 tokens máximo por limitación del tokenizer CLIP) |
| Tipos de cuantización | no disponible (pesos en fp16 según nombres de ficheros; inferencia en bfloat16 recomendada) |
| Idiomas soportados | no disponible (el prompt se procesa con CLIP ViT-L/14, predominantemente inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TRELLIS descrita en el paper "Structured 3D Latents for Scalable and Versatile 3D Generation" (arXiv:2412.01506). Consta de un text encoder CLIPTextModel (openai/clip-vit-large-patch14) que condiciona dos etapas de flow matching: un TrellisSparseStructureFlowModel (DiT de 16 capas, 8 bloques, fp16) que genera la estructura dispersa 3D, y un TrellisSLatFlowModel (DiT de 64 capas, 8 bloques con patch 2, fp16) que genera el latente SLAT. A continuación, decodificadores especializados convierten el SLAT en representaciones finales: gaussian splats (Swin de 8 bloques, 64 capas, 32 gaussianas), malla (Swin de 8 bloques, 256 canales) y campo de radiancia (Swin de 8 bloques, 16 canales).

Los decodificadores provienen de TRELLIS-image-large y se comparten con la variante de imagen; se incluyen en este repositorio para que el pipeline cargue de forma autónoma. La conversión se realizó con la herramienta diffusers-3d-convert-trellis (diffusers-3d 0.1.0.dev0) contra la revisión 442aa1e1afb9014e80681d3bf604e8d728a86ee7 de TRELLIS, y los valores de los pesos no se modificaron. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de activos 3D a partir de texto: produce gaussian splats, mallas y campos de radiancia en una sola pasada.
- Salida multimodal 3D: el pipeline puede devolver formatos "gaussian" y "mesh" simultáneamente.
- Condicionamiento textual con prompts y prompts negativos mediante TextCondition(text=..., negative_text=...).
- Control de guidance integrado: guidance 7.5 sobre el intervalo 0,5–0,95 por defecto, siguiendo el sampler de texto original.
- Ejecución en CPU o GPU con PyTorch puro; el renderizado de gaussian splats requiere el backend opcional gsplat.
- Soporte de malla con textura PBR para TRELLIS.2 mediante CuMesh (no aplicable a esta variante de texto).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Prototipado rápido de activos para videojuegos: generar una silla, una mesa u otros objetos a partir de un prompt y exportar la malla para importarla en Blender o Unity, aprovechando la salida "mesh" del pipeline.
- Previsualización de producto en comercio electrónico: crear representaciones 3D de muebles o calzado desde descripciones textuales para vistas interactivas en web, usando gaussian splats para renderizado en tiempo real.
- Generación de assets para realidad aumentada: producir mallas ligeras de objetos cotidianos que se puedan superponer en entornos reales mediante ARKit/ARCore.
- Iteración conceptual en diseño industrial: generar variantes de un objeto cambiando el prompt y comparar mallas, con guidance ajustable para controlar la fidelidad al texto.
- Creación de contenido para impresión 3D: obtener mallas cerradas de objetos simples a partir de texto y validarlas en un slicer antes de imprimir.
- Investigación en generación 3D: usar el pipeline como baseline reproducible en experimentos de text-to-3D, al estar los pesos sin modificar y disponibles en safetensors.
- Docencia y demos: desplegar el pipeline en un notebook o Space con GPU consumer para ilustrar flow matching en espacio latente 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repo pesa 3,9 GB en fp16, por lo que se estima un consumo de VRAM en el rango de 8–16 GB según resolución y formatos de salida solicitados (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por el tamaño del pipeline, se espera que funcione en GPUs con al menos 16 GB de VRAM (RTX 4080/4090, A100, H100), aunque no hay datos oficiales.
- Compatibilidad con GPU consumer: probable en RTX 3090/4090 y superiores; no confirmado para GPUs de 8 GB.
- Opciones de despliegue: diffusers-3d (PyTorch puro), CPU o GPU; renderizado de gaussian splats con backend gsplat; malla PBR de TRELLIS.2 con CuMesh.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRELLIS-text-large-diffusers-3d | Text-to-3D (SLAT + flow matching) | no disponible | no disponible | MIT | Hugging Face (diffusers-3d) |
| microsoft/TRELLIS-text-large | Text-to-3D (original) | no disponible | no disponible | MIT | Hugging Face |
| microsoft/TRELLIS.2-4B | Text/image-to-3D (sucesor) | 4B | no disponible | no disponible | Hugging Face |
| TRELLIS-image-large | Image-to-3D | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es una conversión comunitaria, no oficial de Microsoft; el autor declara no estar afiliado ni respaldado por Microsoft u OpenAI.
- El pipeline está pensado para prompts en inglés por el uso de CLIP ViT-L/14; el rendimiento en otros idiomas no está documentado.
- El tokenizer CLIP limita la longitud del prompt a 77 tokens, lo que restringe descripciones textuales largas.
- Riesgo de alucinación geométrica: como todo modelo generativo 3D, puede producir mallas con topología incorrecta, agujeros o artefactos; se recomienda validación manual.
- El renderizado de gaussian splats requiere el backend opcional gsplat; sin él, la salida gaussiana no es visualizable directamente.
- La malla con textura PBR solo está soportada en TRELLIS.2 mediante CuMesh, no en esta variante de texto.
- Licencia MIT permite uso comercial, pero se debe mantener la atribución a Microsoft (TRELLIS) y a OpenAI (CLIP).
- Solo 44 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.
- No se documentan sesgos específicos, pero al estar entrenado con datos 3D de dominio público y sintéticos, puede reflejar sesgos de representación de objetos y estilos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suvadityamuk/TRELLIS-text-large-diffusers-3d
- Modelo base: https://huggingface.co/microsoft/TRELLIS-text-large
- Paper TRELLIS: https://huggingface.co/papers/2412.01506
- Repositorio diffusers-3d: https://github.com/suvadityamuk/diffusers-3d
- Sucesor TRELLIS.2-4B: https://huggingface.co/microsoft/TRELLIS.2-4B
- Port diffusers-3d de TRELLIS.2: https://huggingface.co/suvadityamuk/TRELLIS.2-4B-diffusers-3d
- Colección TRELLIS.2 everywhere: https://huggingface.co/collections/hugging-3d/trellis2-everywhere-6b062cf7d5ae3eca49def35b
- Guía de fine-tuning 3D: https://huggingface.co/blog/3d-lora-finetuning
- LoRA de calzado (GSO): https://huggingface.co/suvadityamuk/trellis-2-finetune-gso
- Space de entrenamiento LoRA: https://huggingface.co/spaces/hugging-3d/3d-model-lora-trainer
- Constructor de subconjuntos de datos: https://huggingface.co/spaces/hugging-3d/data-finetuning-subset-builder
- Repositorio de fine-tuning: https://github.com/suvadityamuk/trellis2-finetuning
- Dataset GSO footwear: https://huggingface.co/datasets/suvadityamuk/gso-footwear-trellis2-latents
- Dataset GSO: https://huggingface.co/datasets/hugging-3d/gso-trellis2-latents
- Dataset Smithsonian: https://huggingface.co/datasets/hugging-3d/smithsonian-trellis2-latents
- Dataset NASA: https://huggingface.co/datasets/hugging-3d/nasa-trellis2-latents
- Kernels CUDA: https://huggingface.co/kernels/suvadityamuk/trellis2-cuda
- Space CUDA: https://huggingface.co/spaces/suvadityamuk/trellis2-cuda
- Repositorio CUDA: https://github.com/suvadityamuk/trellis2-cuda
- Kernels Metal: https://huggingface.co/kernels/suvadityamuk/trellis2-metal
- Repositorio Metal: https://github.com/suvadityamuk/trellis2-metal
- Kernels ROCm: https://huggingface.co/kernels/suvadityamuk/trellis2-rocm
- Repositorio ROCm: https://github.com/suvadityamuk/trellis2-rocm
