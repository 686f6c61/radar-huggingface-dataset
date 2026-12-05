# twtrashley/fazma_home

## Resumen

`twtrashley/fazma_home` es un repositorio espejo (mirror) que agrupa las dependencias de software y los pesos de modelos que necesita el conjunto de herramientas "Fazma", concretamente lo que instala el script `fazma_03/scripts/fazma_home.py fill`. No se trata de un modelo de lenguaje entrenado por el autor, sino de una colección de binarios, checkouts de código y pesos de terceros, cada uno bajo la licencia de su fabricante original.

El contenido abarca herramientas de generación y edición de imagen y vídeo (ComfyUI con sus nodos personalizados, Blender, Krea 2, FLUX.2 klein, Wan 2.1, Z-Image), utilidades de reconstrucción 3D (Pixal3D, MoGe, nvdiffrast), segmentación y eliminación de fondo (SAM 3.1, BiRefNet), y una build de llama.cpp compilada para CUDA. El dato de parámetros reportado por safetensors (11.907.350.576) corresponde a la suma agregada de los pesos presentes en el repositorio, no a un único modelo.

La relevancia de este repositorio es logística más que algorítmica: actúa como espejo reproducible con verificación de tamaño y sha256 de cada archivo, lo que facilita el despliegue de un entorno de generación multimedia completo sin depender de decenas de descargas dispersas. Su utilidad para desarrolladores e investigadores radica en la trazabilidad de versiones y licencias, aunque la heterogeneidad y las restricciones de licencia por archivo limitan su uso comercial directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio agregado de pesos y software de terceros; incluye difusión, ViT, SAM, etc.) |
| Parametros totales | 11.907.350.576 (suma agregada de pesos safetensors del repo, no un modelo unico) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, fp8 (scaled), bf16, GGUF Q4_K_M (Wan 2.1 I2V) |
| Idiomas soportados | No disponible |
| Licencia | per-file (other); cada archivo bajo la licencia de su autor original |
| Formato de pesos | safetensors, GGUF, .pt, binarios de aplicacion (.tar) |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado de forma unificada ni una arquitectura propia. Es un contenedor que reúne artefactos de muy distinta naturaleza: checkpoints de difusión (FLUX.2 klein base 4b en fp8, Krea 2 turbo fp8 scaled, Z-Image bf16, Wan 2.1 I2V 14B en GGUF Q4_K_M), modelos de segmentación y visión (SAM 3.1 multiplex fp16, BiRefNet, MoGe ViT-L, CLIP Vision H), LoRAs (entre ellas una de outpainting equirectangular 360 para Krea 2), y software empaquetado en tar (ComfyUI y nodos, Blender 5.2.3, llama.cpp compilado para CUDA en arquitecturas GPU 86 y 89, Pixal3D, Musubi Tuner, Brush 0.3.0).

No hay información sobre datasets de entrenamiento, número de tokens, procesos de RLHF/DPO ni innovaciones técnicas de entrenamiento, ya que el autor no entrena modelos. La única modificación declarada respecto a los originales es el parche del binario de Brush 0.3.0 para que arranque en glibc 2.34 (script `glibc235_patch.py`), conservando el binario original como `brush_app.orig`. El resto de archivos son copias sin modificar, verificadas contra su tamaño y sha256 en `fazma_tools/home/spec.yaml`.

## Capacidades

- Generación y edición de imagen mediante ComfyUI con FLUX.2 klein, Krea 2, Z-Image y sus LoRAs.
- Generación de vídeo imagen-a-vídeo con Wan 2.1 I2V 14B (cuantizado GGUF Q4_K_M).
- Edición de imagen con Krea 2 y el nodo Ostris Edit, incluida la LoRA de outpainting equirectangular 360.
- Segmentación de imagen con SAM 3.1 multiplex y eliminación de fondo con BiRefNet.
- Estimación de profundidad y geometría con MoGe ViT-L.
- Reconstrucción 3D y renderizado diferenciable con Pixal3D, nvdiffrast y nvdiffrec.
- Entrenamiento y fine-tuning de modelos de vídeo con Musubi Tuner.
- Renderizado 3D y reconstrucción tipo Gaussian Splatting con Brush y SplatKit.
- Inferencia de modelos GGUF mediante la build incluida de llama.cpp (CUDA, archs 86 y 89).
- Modelado y renderizado 3D con Blender 5.2.3.

## Casos de uso

- Despliegue reproducible de un entorno de generación multimedia: el script `fill` instala cada archivo verificando tamaño y sha256, lo que permite reconstruir el entorno en una máquina nueva sin ambigüedad de versiones.
- Pipelines de generación de imagen en producción: ComfyUI con FLUX.2 klein y Krea 2 permite encadenar texto-a-imagen, upscaling (UltimateSDUpscale, 4x-UltraSharp) y edición en un solo grafo, con las dependencias ya resueltas en el espejo.
- Edición panorámica 360: la LoRA `krea2_oedit_360_erp_outpaint_lora_v1` junto con el nodo `preview360panorama` y LatLong permite outpainting equirectangular para contenido VR o street view.
- Generación de vídeo a partir de imagen fija: Wan 2.1 I2V 14B en GGUF Q4_K_M reduce los requisitos de VRAM frente al fp16 y encaja en flujos de prototipado de vídeo corto.
- Segmentación y recorte automático para catálogos: SAM 3.1 y BiRefNet permiten aislar productos y generar fondos transparentes en lotes, integrable en ComfyUI.
- Reconstrucción 3D a partir de imágenes: Pixal3D con MoGe y nvdiffrast permite obtener mallas y renderizados desde fotografías, útil para escaneo de objetos o assets de juego.
- Fine-tuning de modelos de vídeo: Musubi Tuner en el mismo entorno permite ajustar modelos tipo HunyuanVideo sin salir del stack instalado.
- Inferencia local de LLM en GGUF: la build de llama.cpp para CUDA archs 86 y 89 sirve para ejecutar modelos cuantizados en GPUs Ampere y Ada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 106 GB, por lo que el almacenamiento es el primer requisito: se recomienda al menos 150 GB libres para la descarga y la instalación desempaquetada.
- La build de llama.cpp está compilada para arquitecturas CUDA 86 (Ampere, p. ej. RTX 3090/A10) y 89 (Ada, p. ej. RTX 4090/L40). No funcionará en GPUs de otras arquitecturas sin recompilar.
- Wan 2.1 I2V 14B en GGUF Q4_K_M requiere aproximadamente 9-10 GB de VRAM solo para los pesos; con el encoder de texto y el VAE el consumo realista se sitúa por encima de 12-16 GB.
- FLUX.2 klein base 4b en fp8 y Krea 2 turbo fp8 scaled caben en GPUs consumer de 16-24 GB (RTX 4080/4090) con cuantización fp8.
- SAM 3.1 multiplex fp16 y BiRefNet son ligeros y pueden ejecutarse en GPUs de 8-12 GB.
- Pixal3D con nvdiffrast requiere CUDA y una GPU con soporte de rasterización diferenciable; se recomienda 16 GB o más para mallas de resolución media.
- Blender 5.2.3 puede ejecutarse en CPU, aunque el renderizado con GPU acelera notablemente.
- Opciones de despliegue: ComfyUI (incluido), llama.cpp (incluido), y los scripts propios de Pixal3D y Musubi Tuner. No se incluye vLLM, TGI ni Ollama.
- No se dispone de datos de latencia o throughput medidos en la información proporcionada.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo comparable con otros checkpoints individuales; es un agregado de artefactos heterogéneos. Para comparativas de los modelos que contiene, conviene consultar las fichas de FLUX.2 klein, Krea 2, Wan 2.1, SAM 3.1 y Z-Image en sus repositorios originales.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: no hay model card técnica, ni datos de entrenamiento, ni benchmarks propios. Cualquier evaluación debe hacerse sobre los modelos originales.
- Licencia heterogénea por archivo: 4x-UltraSharp es CC BY-NC-SA 4.0 (no comercial), y nvdiffrast y nvdiffrec dentro de `pixal3d/wheels.tar` están bajo NVIDIA Source Code License, restringida a investigación o evaluación. El uso comercial del conjunto queda condicionado a revisar cada licencia.
- Krea 2 y sus LoRAs se rigen por la Krea 2 Community License, con condiciones propias que deben consultarse en su NOTICE.
- Los modelos con gating (FLUX 3 klein, RMBG-2.0) no están incluidos: el script `fill` los descarga aparte tras aceptar la licencia, por lo que el espejo no es autosuficiente al 100 %.
- El runtime de CUDA no está incluido; se instala desde los wheels de pip de NVIDIA, lo que introduce una dependencia externa.
- El binario de Brush está parcheado para glibc 2.34; en sistemas con versiones distintas de glibc puede fallar y requerir el binario original `brush_app.orig`.
- La build de llama.cpp solo cubre arquitecturas CUDA 86 y 89; en GPUs más antiguas o más nuevas habrá que recompilar.
- El repositorio tiene 111 descargas y 0 likes, sin señales de validación comunitaria ni mantenimiento a largo plazo; conviene fijar una revisión concreta por hash.
- No hay información sobre idiomas soportados ni sobre sesgos o alucinaciones, ya que no se trata de un modelo generativo de texto único.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/twtrashley/fazma_home
- ComfyUI: https://github.com/Comfy-Org/ComfyUI
- ComfyUI-Manager: https://github.com/Comfy-Org/ComfyUI-Manager
- ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- ComfyUI-KJNodes: https://github.com/kijai/ComfyUI-KJNodes
- ComfyUI-Easy-Use: https://github.com/yolain/ComfyUI-Easy-Use
- ComfyUI_UltimateSDUpscale: https://github.com/ssitu/ComfyUI_UltimateSDUpscale
- ComfyUI_essentials: https://github.com/cubiq/ComfyUI_essentials
- ComfyUI_preview360panorama: https://github.com/ProGamerGov/ComfyUI_preview360panorama
- ComfyUI-Krea2-Ostris-Edit: https://github.com/ostris/ComfyUI-Krea2-Ostris-Edit
- ComfyUI-Mickmumpitz-Nodes: https://github.com/mickmumpitz/ComfyUI-Mickmumpitz-Nodes
- ComfyUI-SplatKit: https://github.com/mickmumpitz/ComfyUI-SplatKit
- ACE-Step-ComfyUI: https://github.com/ace-step/ACE-Step-ComfyUI
- VideoX-Fun: https://github.com/aigc-apps/VideoX-Fun
- comfyui-LatLong: https://github.com/cedarconnor/comfyui-LatLong
- rgthree-comfy: https://github.com/rgthree/rgthree-comfy
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Blender 5.2: https://download.blender.org/release/Blender5.2/
- Pixal3D: https://github.com/TencentARC/Pixal3D
- Musubi Tuner: https://github.com/kohya-ss/musubi-tuner
- Brush: https://github.com/ArthurBrussee/brush
- NAF (torch.hub): https://github.com/valeoai/NAF
- MoGe ViT-L: https://huggingface.co/Ruicheng/moge-vitl
- BiRefNet (Comfy-Org): https://huggingface.co/Comfy-Org/BiRefNet
- SAM 3 (Comfy-Org): https://huggingface.co/Comfy-Org/sam3
- Wan 2.1 ComfyUI repackaged: https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged
- Wan 2.1 I2V 14B GGUF: https://huggingface.co/city96/Wan2.1-I2V-14B-720P-gguf
- FLUX.2 klein base 4b fp8: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4b-fp8
- Krea 2 (Comfy-Org): https://huggingface.co/Comfy-Org/Krea-2
- Z-Image (Comfy-Org): https://huggingface.co/Comfy-Org/z_image
- LumiPic (LoRA HDR): https://huggingface.co/oumoumad/LumiPic
