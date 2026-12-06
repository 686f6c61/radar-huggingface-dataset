# suvadityamuk/TRELLIS-image-large-diffusers-3d

## Resumen

TRELLIS-image-large-diffusers-3d es un port no oficial del modelo TRELLIS-image-large de Microsoft al ecosistema Diffusers, empaquetado como pipeline de generación 3D imagen-a-3D dentro del paquete diffusers-3d. El modelo original, presentado en el paper "Structured 3D Latents for Scalable and Versatile 3D Generation" (arXiv:2412.01506), resuelve la generación de activos 3D completos (mallas, gaussian splats y campos de radiancia) a partir de una única imagen RGBA con canal alfa de máscara.

La conversión, realizada por el usuario suvadityamuk, reorganiza los pesos originales en carpetas de componentes estándar de Diffusers (`config.json` + `safetensors`) junto con un sidecar `object3d_model_index.json` que el cargador automático del paquete valida antes de descargar nada. No requiere código remoto, lo que facilita su integración en pipelines existentes y su auditoría.

El repositorio ocupa 5,4 GB y redistribuye los pesos bajo licencia MIT (TRELLIS, Microsoft) y Apache-2.0 (el codificador DINOv2, Meta). Es relevante para desarrolladores que quieren incorporar generación 3D en flujos Diffusers sin depender del código de inferencia original de Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multi-etapa: DINOv2 ViT-L/14 con registers (encoder de imagen) + DiT de flujo para estructura dispersa + decodificador convolucional 3D + DiT de flujo SLat + decodificadores Swin (gaussian, mesh, radiance field) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo imagen-a-3D) |
| Tipos de cuantizacion | Pesos en float16; carga con `dtype=` para elegir precision de computo (bfloat16, float16, float32) |
| Idiomas soportados | no aplica (entrada visual) |
| Licencia | MIT (TRELLIS, Microsoft); Apache-2.0 (DINOv2, Meta) |
| Formato de pesos | safetensors (carpetas de componentes Diffusers) |

## Arquitectura y entrenamiento

El pipeline encadena siete componentes. Un codificador DINOv2 ViT-L/14 con registers (`facebook/dinov2-with-registers-large`) extrae características de la imagen de entrada. Sobre esas características, un DiT de flujo de 16 capas (`ss_flow_img_dit_L_16l8_fp16`) genera una estructura dispersa que un decodificador convolucional 3D de 16 capas (`ss_dec_conv3d_16l8_fp16`) convierte en una representación de ocupación. A partir de ahí, un segundo DiT de flujo de 64 capas (`slat_flow_img_dit_L_64l8p2_fp16`) produce el SLat (Structured 3D Latent), la representación latente 3D estructurada que da nombre al paper.

El SLat se decodifica en tres modalidades mediante decodificadores basados en Swin de 8 capas: gaussian splats (`slat_dec_gs_swin8_B_64l8gs32_fp16`), malla (`slat_dec_mesh_swin8_B_64l8m256c_fp16`) y campo de radiancia (`slat_dec_rf_swin8_B_64l8r16_fp16`). Los schedulers conservan los ajustes del muestreador original: 25 pasos, guidance 5.0 sobre el intervalo 0.5–1.0 y `rescale_t=3`. La conversión renombra parámetros y reformatea configs, pero no altera ningún valor de peso; el paquete incluye pruebas de paridad con configuraciones diminutas contra el código upstream fijado en la revisión `442aa1e1afb9014e80681d3bf604e8d728a86ee7`. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset original.

## Capacidades

- Generación de activos 3D a partir de una imagen RGBA con máscara alfa, con recorte y recentrado automático del objeto.
- Salida en cinco formatos seleccionables: `sparse_structure`, `slat`, `gaussian`, `mesh` y `radiance_field`.
- Generación de gaussian splats 3D renderizables (requiere backend opcional `gsplat`).
- Generación de mallas 3D; la malla con texturas PBR corresponde a TRELLIS.2 y requiere CuMesh.
- Generación de campos de radiancia (radiance fields) para renderizado volumétrico.
- Ejecución en CPU o GPU en PyTorch puro, sin código remoto.
- Integración nativa con la API de Diffusers mediante `AutoPipelineForImageTo3D` e `ImageCondition`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Prototipado de activos para videojuegos: a partir de un render o foto de un objeto con fondo transparente, el pipeline genera una malla 3D utilizable como base para modelado posterior, reduciendo el tiempo de bloqueo inicial.
- Catálogo de e-commerce en 3D: convertir fotografías de producto con máscara alfa en gaussian splats o mallas para visores web interactivos, aprovechando la salida multi-formato del pipeline.
- Realidad aumentada: generar mallas ligeras de objetos físicos para su colocación en escenas AR, usando el decodificador de malla y ajustando la resolución según el presupuesto de polígonos.
- Investigación en generación 3D: el port permite experimentar con los componentes por separado (SLat, estructura dispersa, decodificadores) dentro del ecosistema Diffusers, facilitando ablaciones y fine-tuning con LoRA.
- Reconstrucción para patrimonio y ciencia: digitalizar objetos a partir de una sola imagen cuando no es posible un escaneo multi-vista, usando el campo de radiancia para capturar apariencia y el SLat como representación intermedia.
- Síntesis de datos 3D para entrenamiento: generar variaciones de mallas y splats a partir de imágenes 2D para aumentar datasets de visión 3D o de robótica.
- Integración en pipelines de Diffusers existentes: equipos que ya usan Diffusers pueden añadir generación 3D sin adoptar el stack de inferencia original de Microsoft, gracias a la API `AutoPipelineForImageTo3D`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (FID, Chamfer distance, PSNR, etc.) ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio pesa 5,4 GB en float16; en inferencia con bfloat16 se requiere al menos esa cantidad más activaciones, por lo que se estima un mínimo práctico en torno a 8–12 GB, aunque no está confirmado en la información proporcionada.
- GPU recomendadas: no especificadas. Por el tamaño y la naturaleza de los DiT (16 y 64 capas) y decodificadores Swin, se recomienda una GPU con al menos 16 GB (RTX 4080/4090, A100, H100) para ejecutar el pipeline completo sin offloading.
- GPU de consumo: probablemente viable en RTX 4090 (24 GB) y posiblemente en RTX 4080 (16 GB) con precisión bfloat16; no confirmado.
- Opciones de despliegue: paquete `diffusers-3d` instalable vía pip desde GitHub; ejecución en PyTorch puro en CPU o GPU. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo 3D).
- Backends opcionales: `gsplat` para renderizar gaussian splats y CuMesh para mallas con texturas PBR de TRELLIS.2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRELLIS-image-large-diffusers-3d | Imagen-a-3D (port Diffusers) | no disponible | no aplica | MIT + Apache-2.0 | Hugging Face, 91 descargas |
| microsoft/TRELLIS-image-large | Imagen-a-3D (original) | no disponible | no aplica | MIT | Hugging Face (oficial) |
| microsoft/TRELLIS.2-4B | Imagen-a-3D (sucesor) | 4B (según nombre) | no aplica | no disponible en la información | Hugging Face (oficial) |
| suvadityamuk/TRELLIS.2-4B-diffusers-3d | Imagen-a-3D (port Diffusers del sucesor) | 4B (según nombre) | no aplica | no disponible en la información | Hugging Face |

La comparativa se limita a la familia TRELLIS porque la información disponible no incluye otros modelos imagen-a-3D (por ejemplo, TripoSR, InstantMesh o Hunyuan3D) con datos verificables.

## Limitaciones y advertencias

- Es un port no oficial: no está afiliado ni respaldado por Microsoft ni por Meta, aunque redistribuye sus pesos bajo las licencias correspondientes.
- Depende de un paquete externo (`diffusers-3d`) instalado desde GitHub, no desde PyPI, lo que introduce riesgo de cambios incompatibles en el futuro.
- La conversión se validó con pruebas de paridad de configuración diminuta contra la revisión fijada; no se documentan pruebas de paridad a escala completa en la información disponible.
- Requiere imágenes de entrada RGBA con canal alfa de máscara; imágenes sin máscara necesitan preprocesado adicional.
- El renderizado de gaussian splats requiere el backend opcional `gsplat`; las mallas con texturas PBR requieren CuMesh, lo que añade dependencias nativas.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinación geométrica: como modelo generativo, puede producir geometría plausible pero incorrecta para objetos fuera de la distribución de entrenamiento; no se documentan sesgos específicos.
- La licencia MIT permite uso comercial de los pesos TRELLIS, pero el codificador DINOv2 es Apache-2.0 y debe cumplirse también esa licencia.
- No se especifican limitaciones de resolución de entrada ni de tamaño de escena en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/suvadityamuk/TRELLIS-image-large-diffusers-3d
- Modelo base oficial: https://huggingface.co/microsoft/TRELLIS-image-large
- Paper: https://huggingface.co/papers/2412.01506
- Paquete diffusers-3d: https://github.com/suvadityamuk/diffusers-3d
- Codificador DINOv2: https://huggingface.co/facebook/dinov2-with-registers-large
- Sucesor TRELLIS.2-4B: https://huggingface.co/microsoft/TRELLIS.2-4B
- Port Diffusers de TRELLIS.2: https://huggingface.co/suvadityamuk/TRELLIS.2-4B-diffusers-3d
- Colección TRELLIS.2 everywhere: https://huggingface.co/collections/hugging-3d/trellis2-everywhere-6b062cf7d5ae3eca49def35b
- Guía de fine-tuning 3D: https://huggingface.co/blog/3d-lora-finetuning
- LoRA de calzado: https://huggingface.co/suvadityamuk/trellis-2-finetune-gso
- Trainer Space: https://huggingface.co/spaces/hugging-3d/3d-model-lora-trainer
- Constructor de subconjuntos: https://huggingface.co/spaces/hugging-3d/data-finetuning-subset-builder
- Repo de fine-tuning: https://github.com/suvadityamuk/trellis2-finetuning
- Dataset GSO footwear: https://huggingface.co/datasets/suvadityamuk/gso-footwear-trellis2-latents
- Dataset GSO: https://huggingface.co/datasets/hugging-3d/gso-trellis2-latents
- Dataset Smithsonian: https://huggingface.co/datasets/hugging-3d/smithsonian-trellis2-latents
- Dataset NASA: https://huggingface.co/datasets/hugging-3d/nasa-trellis2-latents
- Kernels CUDA: https://huggingface.co/kernels/suvadityamuk/trellis2-cuda
- Space CUDA: https://huggingface.co/spaces/suvadityamuk/trellis2-cuda
- Repo CUDA: https://github.com/suvadityamuk/trellis2-cuda
- Kernels Metal: https://huggingface.co/kernels/suvadityamuk/trellis2-metal
- Repo Metal: https://github.com/suvadityamuk/trellis2-metal
- Kernels ROCm: https://huggingface.co/kernels/suvadityamuk/trellis2-rocm
- Repo ROCm: https://github.com/suvadityamuk/trellis2-rocm
