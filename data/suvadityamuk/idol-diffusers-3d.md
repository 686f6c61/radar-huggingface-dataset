# suvadityamuk/idol-diffusers-3d

## Resumen

IDOL for diffusers-3d es un port del modelo IDOL de Speri Labs al ecosistema diffusers-3d, publicado por el desarrollador suvadityamuk. IDOL es un pipeline de imagen a 3D que reconstruye un objeto tridimensional a partir de una unica imagen RGB(A), representando la geometria como gaussian splats (262144 gaussianas por objeto) y prediciendo ademas la camara de la vista de entrada (yaw, pitch, radio y FOV). Este repositorio no contiene los pesos originales de IDOL: es una conversion de los mismos a carpetas de componentes estandar de Diffusers y Transformers que la libreria diffusers-3d carga sin necesidad de codigo remoto.

El modelo resuelve el problema de generar activos 3D a partir de fotografia o renders de un solo punto de vista, un caso de uso relevante para pipelines de contenido 3D, e-commerce y prototipado. La arquitectura subyacente mantiene el diseno de TripoSplat de VAST-AI-Research: un transformer de difusion con FlowMatchEulerDiscreteScheduler, un VAE de imagen (el de FLUX.2) y un encoder DINOv3, con un decoder especifico de gaussianas.

La relevancia de esta ficha es doble: por un lado, el modelo es pequeno en parametros (unos 370 millones en el repositorio) y cabe en GPU de consumo; por otro, la licencia efectiva es mixta, ya que los pesos IDOL son Apache-2.0 pero dos de los componentes necesarios (DINOv3 y el VAE de FLUX.2) no se redistribuyen y tienen licencias propias, una de ellas no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (familia TripoSplat) con decoder de gaussian splats, VAE de imagen y encoder DINOv3 |
| Parametros totales | 370.526.101 (safetensors del repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: pipeline imagen a 3D) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo multimodal imagen a 3D, sin interfaz de texto) |
| Licencia | Apache-2.0 para los pesos IDOL; DINOv3 bajo DINOv3 License y VAE de FLUX.2 bajo licencia no comercial de FLUX |
| Formato de pesos | safetensors, estructura de componentes Diffusers (decoder, image_encoder, scheduler, transformer, vae) |
| Pipeline | image-to-3d (diffusers:IdolImageTo3DPipeline) |
| Resolucion de salida | 262144 gaussianas por objeto |
| Pasos de muestreo por defecto | 50, shift 3.0, guidance_scale 4.0 |
| Tamano del repositorio | 2.6 GB |

## Arquitectura y entrenamiento

El pipeline sigue el diseno de TripoSplat: un transformer de difusion que opera sobre un scheduler FlowMatchEulerDiscreteScheduler, condicionado por caracteristicas de imagen extraidas con DINOv3 ViT-H/16+ y codificadas por el VAE de FLUX.2. La salida se decodifica mediante TripoSplatGaussianDecoder en un conjunto de 262144 gaussianas con metadatos de camara. El repositorio incluye las carpetas decoder, scheduler y transformer; el image_encoder y el vae no se redistribuyen y se cargan desde facebook/dinov3-vith16plus-pretrain-lvd1689m y black-forest-labs/FLUX.2-dev respectivamente, en revisiones fijadas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card indica unicamente que la conversion se realizo con diffusers-3d-convert-idol desde diffusers-3d 0.1.0.dev0 y que el paquete incluye tests de paridad contra el codigo upstream fijado. El recorte de entrada es de 1.2x el objeto en modo synthetic (renders) y 1.7x en modo real (fotografias); si la imagen no tiene canal alfa utilizable, se aplica segmentacion con BiRefNet (ZhengPeng7/BiRefNet, MIT).

## Capacidades

- Reconstruccion 3D a partir de una sola imagen RGB o RGBA, con salida en formato gaussian splat (.ply).
- Prediccion de la camara de la vista de entrada: yaw, pitch, radio y FOV, accesibles en splat.metadata["camera"].
- Dos modos de recorte adaptados al tipo de entrada: synthetic para renders y real para fotografias.
- Eliminacion automatica de fondo con BiRefNet cuando la imagen no lleva alfa (desactivable con pipeline.disable_background_removal()).
- Ejecucion en CPU o GPU con PyTorch estandar; backend opcional gsplat para renderizado de gaussianas.
- Carga sin codigo remoto: todos los componentes son clases estandar de Diffusers y Transformers.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo puramente imagen a 3D.

## Casos de uso

- Digitalizacion de producto en e-commerce: a partir de una fotografia de catalogo con fondo eliminado, el pipeline genera un splat 3D navegable para visores web, adecuado porque el modo real aplica un recorte de 1.7x pensado para fotos.
- Prototipado rapido de assets para videojuegos: convertir un render conceptual en un splat 3D inicial para blockout de escenas, usando el modo synthetic con recorte de 1.2x.
- Escaneo 3D asistido desde movil: capturar una foto con canal alfa y obtener geometria aproximada y camara estimada, util para previsualizacion en apps de AR.
- Generacion de contenido para impresion 3D: obtener una malla volumetrica de referencia antes de un proceso de retopologia y reparacion en herramientas CAD.
- Investigacion en reconstruccion 3D: el port permite integrar IDOL en pipelines de experimentacion basados en Diffusers sin depender del SDK propietario, con tests de paridad incluidos.
- Despliegue en Apple Silicon: las variantes idol-metal e idol-mlx permiten ejecutar el pipeline en portatiles Mac, util para demos locales sin GPU NVIDIA.
- Aumento de datasets 3D: generar pares imagen-splat sinteticos para entrenar otros modelos de vision 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 370 millones de parametros en el repositorio y componentes auxiliares (DINOv3 ViT-H/16+ y VAE de FLUX.2), se requiere espacio adicional para los encoders cargados desde sus repositorios; no se especifica la huella exacta.
- GPU recomendadas: no disponible en la model card. El pipeline funciona en CPU o GPU con PyTorch; el renderizado de gaussianas requiere el backend opcional gsplat.
- GPU de consumo: el tamano de pesos (2.6 GB de repositorio) sugiere que puede caber en GPU de consumo, pero no hay confirmacion oficial de VRAM minima.
- Opciones de despliegue: diffusers-3d (PyTorch), kernels CUDA (idol-cuda), PyTorch MPS + Metal (idol-metal) e MLX (idol-mlx) para Apple Silicon.
- Latencia y throughput: no disponibles. Los valores por defecto son 50 pasos de muestreo con shift 3.0 y guidance_scale 4.0.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IDOL (este port) | 370,5 M en repo | 1 imagen RGB(A) | Gaussian splats | Apache-2.0 (pesos IDOL); encoders con licencias aparte | Hugging Face, GitHub |
| IDOL original (Speri Labs) | no disponible | 1 imagen RGB(A) | Gaussian splats | Apache-2.0 | Hugging Face, Space, SDK |
| TripoSplat (VAST-AI-Research) | no disponible | 1 imagen | Gaussian splats | MIT | no disponible en la informacion |

La comparativa con modelos de la misma categoria distintos de la familia IDOL/TripoSplat no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia efectiva no es solo Apache-2.0: el VAE de FLUX.2 se carga bajo licencia no comercial, lo que puede impedir uso comercial del pipeline completo sin licencia adicional de Black Forest Labs.
- DINOv3 se carga bajo la DINOv3 License, con sus propias restricciones de uso.
- Es necesario aceptar ambas licencias y autenticarse con hf auth login; sin acceso, la carga falla con error.
- El modelo no redistribuye image_encoder ni vae: el repositorio no es autocontenido y depende de pesos externos en revisiones fijadas.
- Riesgo de alucinacion geometrica: al reconstruir desde una sola vista, las partes oclusas se infieren y pueden no corresponder al objeto real.
- No hay informacion sobre sesgos del dataset de entrenamiento ni sobre su composicion.
- No soporta texto, contexto largo, tool calling ni agentes; no debe evaluarse como modelo de lenguaje.
- El renderizado de gaussianas requiere el backend opcional gsplat; la malla con textura PBR de TRELLIS.2 requiere CuMesh.
- El autor declara no estar afiliado ni respaldado por Speridlabs, VAST, Meta ni Black Forest Labs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suvadityamuk/idol-diffusers-3d
- Modelo base IDOL: https://huggingface.co/speridlabs/idol
- Space oficial de IDOL: https://huggingface.co/spaces/speridlabs/idol
- SDK oficial: https://github.com/speridlabs/idol-sdk
- Repositorio diffusers-3d: https://github.com/suvadityamuk/diffusers-3d
- Kernels CUDA: https://huggingface.co/kernels/suvadityamuk/idol-cuda
- Demo CUDA: https://huggingface.co/spaces/suvadityamuk/idol-cuda-demo
- Repositorio idol-cuda: https://github.com/suvadityamuk/idol-cuda
- Kernels Metal: https://huggingface.co/kernels/suvadityamuk/idol-metal
- Repositorio idol-metal: https://github.com/suvadityamuk/idol-metal
- Kernels MLX: https://huggingface.co/kernels/suvadityamuk/idol-mlx
- Repositorio idol-mlx: https://github.com/suvadityamuk/idol-mlx
- Coleccion Idol everywhere: https://huggingface.co/collections/hugging-3d/idol-everywhere-6b0e6aa686dd80488c009e5d
- Encoder DINOv3: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- VAE de FLUX.2: https://huggingface.co/black-forest-labs/FLUX.2-dev
- Segmentador BiRefNet: https://huggingface.co/ZhengPeng7/BiRefNet
