# StudioYebisu-ship-it/BEN3-safetensors-ComfyUI

## Resumen

BEN3 (Background Erase Network 3) es un modelo de segmentación de imágenes especializado en la eliminación de fondos (*background removal*) y en la segmentación dicotómica de objetos (*Dichotomous Image Segmentation*, DIS). Lo desarrollan Maxwell Meyer y Jack Spruyt en BackgroundErase / Prama LLC, y este repositorio concreto (`StudioYebisu-ship-it/BEN3-safetensors-ComfyUI`) es una conversión comunitaria de los pesos originales a formato `.safetensors` para su uso directo en ComfyUI.

El modelo se apoya en una arquitectura de generación multi-hipótesis heredada de S3OD, con un codificador visual DINOv3 (ViT-B/16) y un decodificador multi-escala basado en bloques DPT. Genera varias propuestas de máscara alfa y las fusiona para producir un recorte (cutout) RGBA de alta calidad, incluso en casos difíciles como pelo, bigotes o bordes finos.

Es relevante ahora porque ofrece una alternativa abierta y ligera (repo de 0,7 GB) a modelos propietarios de eliminación de fondos, con integración nativa en ComfyUI mediante un nodo personalizado, y porque la conversión a safetensors facilita su despliegue sin depender de pesos `.pth` de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: codificador DINOv3 ViT-B/16 + decodificador multi-escala DPT con generación multi-hipótesis (S3OD/MHFNet) |
| Parametros totales | no disponible (repo de 0,7 GB; ViT-B/16 implica ~86 M en el codificador, total no confirmado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | FP32 (`ben3.safetensors`) y FP16 (`ben3_fp16.safetensors`) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT + DINOv3 License (`mit-and-dinov3`) |
| Formato de pesos | safetensors (FP32 y FP16), convertidos desde `ben3.pth` |

## Arquitectura y entrenamiento

BEN3 combina un codificador visual DINOv3 (ViT-B/16, pesos preentrenados `facebook/dinov3-vitb16-pretrain-lvd1689m`) con un decodificador multi-escala inspirado en DPT (Intel ISL) y un mecanismo de generación multi-hipótesis derivado de S3OD. El modelo produce varias máscaras candidatas y las fusiona mediante la red MHFNet (Multi-Hypothesis Fusion Network), descrita en el paper arXiv:2611.38399 de Meyer y Spruyt (2026).

La conversión de este repositorio es bit-idéntica en los 371 tensores respecto al `ben3.pth` original de `PramaLLC/BEN3` (revisión `7b3e49e2b12e5ea3fc18ca52a410dc9fe3e9f538`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF/DPO (no aplica en un modelo de segmentación). La red de fusión propietaria del servicio comercial BEN3 no está incluida en la release pública.

## Capacidades

- Eliminación de fondos (*background removal*) con salida RGBA y máscara alfa.
- Segmentación dicotómica de objetos (DIS) de alta precisión en bordes finos.
- Generación multi-hipótesis: produce varias máscaras candidatas y las fusiona.
- Manejo de casos difíciles: pelo, bigotes, bordes semitransparentes.
- Funciona sobre imágenes fotorrealistas y personajes de anime (ejemplo con Krea 2 Turbo).
- Integración con ComfyUI mediante nodo personalizado (`ComfyUI-BEN3`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Eliminación de fondos en pipelines de e-commerce: generar recortes RGBA limpios de productos sobre fondos variados para catálogos y fichas de producto, aprovechando la máscara alfa de alta calidad en bordes.
- Post-procesado en generación de imágenes con Stable Diffusion / Krea: integrar BEN3 como nodo en ComfyUI tras el muestreo para obtener PNGs transparentes directamente, como muestra el ejemplo de anime del repo.
- Edición fotográfica automatizada: separar sujetos (retratos, mascotas) del fondo para composición, retoque o cambio de fondo en lote.
- Preprocesado para *matting* de vídeo o imagen: usar las máscaras alfa como entrada para etapas posteriores de refinado temporal.
- Creación de assets para diseño gráfico y publicidad: recortes de personas y objetos para carteles, banners y montajes.
- Investigación en segmentación dicotómica: servir como baseline abierto (MIT + DINOv3) para comparar con modelos propietarios de DIS.
- Automatización de flujos creativos en ComfyUI: encadenar BEN3 con otros nodos (generación, upscaling) para producir composiciones con transparencia sin salir del grafo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del repo (0,7 GB) y la arquitectura ViT-B/16, la inferencia en FP16 debería caber holgadamente en GPUs consumer de 8 GB o menos.
- GPU recomendadas: cualquier GPU CUDA con suficiente VRAM para ViT-B/16; el autor menciona generación en GPU CUDA sin especificar modelo.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4060 y superiores (no confirmado en la información).
- Opciones de despliegue: ComfyUI (nodo `ComfyUI-BEN3`, ComfyUI >= 0.21.0 recomendado), PyTorch nativo, Space oficial en ZeroGPU de PramaLLC.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEN3 (este repo) | Segmentación DIS / background removal | no disponible (ViT-B/16) | imagen | MIT + DINOv3 | safetensors, ComfyUI, Space |
| BiRefNet | Segmentación de alta resolución | no disponible en la información | imagen | no disponible | integrado en ComfyUI (`Load Background Removal Model`) |
| S3OD | Segmentación multi-hipótesis | no disponible en la información | imagen | MIT | GitHub `KupynOrest/s3od` |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La licencia es dual: MIT para el código y pesos BEN3, pero los pesos contienen parámetros del codificador DINOv3 de Meta, por lo que la redistribución y el uso quedan también sujetos a la DINOv3 License (incluye cláusulas de redistribución, reconocimiento de investigación y restricciones de control de exportaciones).
- La red de fusión MHFNet propietaria del servicio comercial BEN3 no está incluida; el rendimiento del modelo abierto puede diferir del servicio de pago.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes.
- Riesgo de errores en bordes muy complejos o imágenes de baja calidad; no se documentan métricas de robustez.
- El repo `ComfyUI/models/background_removal/` es compartido con el loader de BiRefNet; hay que seleccionar los ficheros BEN3 solo en el nodo `BEN3 Model Loader` para evitar conflictos.
- No se documentan sesgos demográficos ni de dominio; conviene validar en el caso de uso concreto antes de producción.
- La conversión es comunitaria (no oficial de Prama LLC); aunque el autor afirma que es bit-idéntica, conviene verificar la integridad de los pesos en despliegues críticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/StudioYebisu-ship-it/BEN3-safetensors-ComfyUI
- Modelo base original: https://huggingface.co/PramaLLC/BEN3
- Demo oficial (ZeroGPU Space): https://huggingface.co/spaces/PramaLLC/BEN3
- Nodo ComfyUI: https://github.com/yebisu0529-ship-it/ComfyUI-BEN3
- GitHub de BEN3: https://github.com/PramaLLC/BEN3
- Web de BackgroundErase: https://backgrounderase.com/
- Paper MHFNet: https://arxiv.org/abs/2611.38399
- Paper S3OD: https://arxiv.org/abs/2510.21605
- Repo S3OD: https://github.com/KupynOrest/s3od
- DPT (Intel ISL): https://github.com/isl-org/DPT
- DINOv3 (Meta AI): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://huggingface.co/StudioYebisu-ship-it/BEN3-safetensors-ComfyUI/blob/main/DINOV3_LICENSE.md
