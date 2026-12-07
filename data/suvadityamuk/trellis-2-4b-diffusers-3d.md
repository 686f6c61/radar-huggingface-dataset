# suvadityamuk/TRELLIS.2-4B-diffusers-3d

## Resumen

TRELLIS.2-4B-diffusers-3d es una conversión del modelo TRELLIS.2-4B de Microsoft al formato de la librería diffusers-3d, un port comunitario de la API de Diffusers para generación 3D. El modelo original resuelve la tarea de image-to-3D: a partir de una imagen RGB(A) genera una representación 3D con geometría y materiales PBR (physically based rendering), es decir, mallas texturizadas con canales de albedo, rugosidad y metalicidad. La conversión la mantiene suvadityamuk y preserva los pesos originales sin modificaciones.

La relevancia de esta ficha radica en que el repositorio empaqueta todos los componentes de TRELLIS.2 (modelos de flujo para estructura dispersa, shape SLat, texture SLat y decodificadores PBR) en un pipeline único de diffusers-3d, con presets de resolución 512, 1024, 1024_cascade y 1536_cascade. El repositorio ocupa 15 GB y usa safetensors en bfloat16/fp16.

Un detalle crítico: el codificador de imagen DINOv3 no se redistribuye por estar bajo la licencia gated de Meta, por lo que el usuario debe aceptar dicha licencia y pasar el encoder al cargar el pipeline. El modelo base es de Microsoft, con licencia MIT, y la arquitectura es una combinación de DiT (diffusion transformer) de aproximadamente 1.3B parámetros por componente más decodificadores convolucionales 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión 3D con DiT (diffusion transformer) para estructura dispersa, shape SLat y texture SLat, más decodificadores convolucionales 3D y decodificador PBR disperso |
| Parametros totales | 4B (denominación del modelo base; componentes DiT de ~1.3B cada uno) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a 3D, no de texto) |
| Tipos de cuantizacion | Pesos en bfloat16 y fp16; no se documentan cuantizaciones GGUF/INT8 en la información disponible |
| Idiomas soportados | No disponible (no procesa texto; la entrada es una imagen) |
| Licencia | MIT (pesos TRELLIS.2 de Microsoft); DINOv3 no incluido y sujeto a licencia de Meta; CuMesh bajo licencia no comercial de NVIDIA |
| Formato de pesos | safetensors (repo de 15 GB) |
| Libreria | diffusers (diffusers-3d) |
| Pipeline | image-to-3d |
| Resoluciones (presets) | 512, 1024, 1024_cascade, 1536_cascade |
| Modelo base | microsoft/TRELLIS.2-4B (revisión 75fbf0183001ed9876c8dbb35de6b68552ee08bd) |

## Arquitectura y entrenamiento

El pipeline encadena varios modelos: un codificador de imagen DINOv3 (externo, no incluido) que extrae características visuales; un `Trellis2SparseStructureFlowModel` (DiT de 1.3B, `ss_flow_img_dit_1_3B_64_bf16`) que genera la estructura dispersa a resolución 64; un decodificador convolucional 3D (`ss_dec_conv3d_16l8_fp16`, heredado de TRELLIS-image-large) que convierte esa estructura en vóxeles; y dos pares de modelos de flujo SLat (shape y texture) a 512 y 1024, cada uno un DiT de 1.3B (`slat_flow_img2shape_dit_1_3B_512_bf16`, `slat_flow_img2shape_dit_1_3B_1024_bf16`, `slat_flow_imgshape2tex_dit_1_3B_512_bf16`, `slat_flow_imgshape2tex_dit_1_3B_1024_bf16`). Finalmente, un decodificador de doble rejilla (`shape_dec_next_dc_f16c32_fp16`) produce la superficie y un decodificador PBR disperso (`tex_dec_next_dc_f16c32_fp16`) genera los canales de material.

La innovación técnica principal es la representación OVoxel (dual-grid surface con canales PBR), que permite obtener mallas con texturas físicamente basadas sin pasar por un pipeline separado de texturizado. El modelo trabaja con flow matching sobre latentes 3D y ofrece presets en cascada (1024_cascade, 1536_cascade) para mayor resolución. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO, ya que la model card del port no los detalla.

## Capacidades

- Generación de mallas 3D a partir de una imagen RGB(A) (image-to-3D).
- Producción de geometría con canales PBR: albedo, rugosidad y metalicidad.
- Salida como OVoxelAsset (superficie de doble rejilla) o como malla con colores por vértice.
- Horneado de malla texturizada PBR mediante `postprocess_ovoxel(output_format="textured_mesh")` (requiere CuMesh).
- Presets de resolución 512, 1024, 1024_cascade y 1536_cascade.
- Ejecución en CPU o GPU en PyTorch puro; renderizado de Gaussian splats con backend opcional `gsplat`.
- No soporta tool calling, function calling ni agentes: es un modelo generativo 3D, no un LLM.
- No tiene capacidades multilingües ni de texto; la entrada es exclusivamente visual.
- No dispone de modo thinking ni de procesamiento de audio.

## Casos de uso

- Prototipado de assets 3D para videojuegos: a partir de un concept art o una foto de referencia, el pipeline genera una malla con materiales PBR lista para importar en motores como Unity o Unreal, reduciendo el tiempo de modelado manual.
- Comercio electrónico: generar modelos 3D de productos (calzado, muebles, accesorios) desde fotografías para visores web y configuradores, usando el preset 1024 para equilibrio entre calidad y coste.
- Catalogación de patrimonio: digitalizar objetos de museos o colecciones científicas a partir de imágenes existentes, con los datasets de latentes Smithsonian y NASA como referencia de dominio.
- Diseño de interiores y arquitectura: crear representaciones 3D de muebles y objetos decorativos desde catálogos fotográficos para previsualización en renders.
- Iteración creativa con LoRA: el repositorio enlaza un flujo de fine-tuning LoRA (ejemplo de calzado GSO) que permite especializar el modelo en una categoría de objeto concreta y generar variantes coherentes.
- Investigación en generación 3D: el port a diffusers-3d facilita integrar TRELLIS.2 en pipelines de experimentación en PyTorch, comparar presets de resolución y entrenar adaptadores sin depender del código original de Microsoft.
- Educación y demostraciones: ejecución en CPU para pruebas y en GPU para producción, con salida de malla coloreada por vértices que no requiere dependencias propietarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del port no incluye métricas como Chamfer Distance, F-Score, PSNR ni comparaciones cuantitativas con otros modelos image-to-3D.

## Requisitos de hardware

- VRAM estimada: el repo pesa 15 GB en safetensors; con pesos en bfloat16 se necesita al menos ~16 GB de VRAM para cargar todos los componentes, más memoria para activaciones. Los presets 1024_cascade y 1536_cascade requieren más memoria que 512.
- GPU recomendadas: A100 (40/80 GB) o H100 para los presets en cascada de alta resolución; RTX 4090 (24 GB) para presets 512 y 1024.
- GPU de consumo: cabe en RTX 4090 y probablemente en RTX 3090 (24 GB) para 512; en GPUs de 16 GB puede requerir descarga parcial o ejecución en CPU.
- CPU: el pipeline funciona en CPU en PyTorch puro, aunque con latencias muy altas; útil solo para pruebas.
- Despliegue: diffusers-3d (instalación desde GitHub), con backends opcionales `gsplat` para Gaussian splats y CuMesh para malla texturizada PBR. Existen kernels CUDA C++, Metal (Apple Silicon) y ROCm/HIP (AMD) publicados por el mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRELLIS.2-4B (Microsoft) | 4B | Image-to-3D, DiT + decodificadores | Malla PBR, OVoxel | MIT | Hugging Face (microsoft/TRELLIS.2-4B) |
| TRELLIS.2-4B-diffusers-3d (este) | 4B | Port a diffusers-3d | Malla PBR, OVoxel | MIT (DINOv3 aparte) | Hugging Face (suvadityamuk) |
| TRELLIS-image-large | No disponible | Image-to-3D previo | Malla | MIT | Hugging Face (microsoft) |

No se dispone de datos de benchmarks que permitan comparar rendimiento cuantitativo entre estas alternativas. La diferencia principal entre el modelo original y este port es la interfaz de uso (diffusers-3d frente al código original) y la exclusión del encoder DINOv3 por restricciones de licencia.

## Limitaciones y advertencias

- El codificador DINOv3 no está incluido: hay que aceptar la licencia gated de Meta en `facebook/dinov3-vitl16-pretrain-lvd1689m` y pasarlo manualmente al pipeline.
- El horneado de malla texturizada PBR requiere CuMesh, que incluye cubvh bajo licencia no comercial de NVIDIA; esto puede impedir uso comercial de esa ruta concreta.
- Riesgo de artefactos geométricos y texturas inconsistentes en imágenes de entrada con oclusiones, iluminación extrema o múltiples objetos.
- No procesa texto ni instrucciones en lenguaje natural; no sirve para tareas de NLP, razonamiento o código.
- Los presets de alta resolución (1024_cascade, 1536_cascade) elevan notablemente los requisitos de VRAM y tiempo de inferencia.
- La licencia MIT cubre los pesos de TRELLIS.2, pero el uso combinado con DINOv3 y CuMesh está sujeto a sus licencias respectivas; conviene revisarlas antes de producción comercial.
- El repositorio es un port comunitario no afiliado a Microsoft ni a Meta; la estabilidad de la API diffusers-3d depende del mantenimiento del autor.
- No hay información publicada sobre sesgos del modelo ni sobre evaluación de calidad en dominios específicos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/suvadityamuk/TRELLIS.2-4B-diffusers-3d
- Modelo base: https://huggingface.co/microsoft/TRELLIS.2-4B
- Paper: https://huggingface.co/papers/2512.14692
- Librería diffusers-3d: https://github.com/suvadityamuk/diffusers-3d
- Encoder DINOv3 (gated): https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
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
