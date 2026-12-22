# nodevorg/studio-models-h3

## Resumen

`nodevorg/studio-models-h3` es un repositorio de empaquetado (repackaging) de pesos derivados del modelo de difusion de video MiniMax H3, mantenido por el usuario nodevorg para su uso en la plataforma studio.no.dev, que los ejecuta en ComfyUI y en uncomfy. No es un modelo entrenado desde cero: agrupa checkpoints y adaptadores de terceros (Video Rebirth, Lakonik, H3-Tiny, Lovart, NVIDIA, prithivMLmods) en un unico repositorio de 127,3 GB con diseños de cuantizacion int8 pensados para ComfyUI.

El modelo subyacente, MiniMax H3, es un modelo de difusion para generacion de video con dos torres diferenciadas: `fl2va` (texto a video, imagen a video y primer/ultimo fotograma a video) y `ref2va` (video a partir de imagenes y audio de referencia). El repositorio ofrece variantes como Studio H3 V1 y V2 (checkpoints de 20,2 GB en layout int8), Alarian H3 V1 (20,1 GB, ref2va), los dos towers HyperFlow H3 Flash de Video Rebirth (16,3 y 16,8 GB) y adaptadores LoRA de destilacion pi-H3 para muestrear en 2 o 4 pasos.

Su relevancia radica en que agrupa en un solo lugar variantes optimizadas para inferencia rapida (6-8 pasos en HyperFlow, 2-4 pasos con pi-H3) y con cuantizacion int8, reduciendo la barrera de entrada para generar video de alta calidad en GPUs de consumo dentro de ComfyUI. La licencia es la MiniMax H3 Community License Agreement, con restricciones territoriales y terminos comerciales especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de video (dos torres: fl2va y ref2va) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 tensorwise con convrot, group size 256 |
| Idiomas soportados | no disponibles |
| Licencia | MiniMax H3 Community License Agreement (AnyFlow 2.0 LoRA bajo Apache 2.0) |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo base MiniMax H3 es un modelo de difusion para generacion de video organizado en dos torres. La torre `fl2va` genera video a partir de texto, de una imagen inicial o de un par de fotogramas (primero y ultimo). La torre `ref2va` genera video a partir de imagenes y audio de referencia. Los pesos del repositorio estan en layout int8 (`int8_tensorwise` con convrot y group size 256), una cuantizacion que reduce el peso de los checkpoints a unos 20 GB por variante.

Las variantes HyperFlow H3 Flash de Video Rebirth aplican poda estructural: `fl2va` descarta 3 bloques y convierte 102 capas lineales a low-rank; `ref2va` descarta 1 bloque y convierte 114 lineales a low-rank. Estas torres muestrean en 6 u 8 pasos sin PDD (progressive diffusion distillation). Los adaptadores pi-H3 de Lakonik destilan la torre `fl2va` a 2 o 4 pasos de muestreo y decodifican el video desde el ultimo paso sin VAE (DWD, Decoupled Weight Decoding). La variante Studio H3 V2 fusiona el LoRA MiniMax-H3-Facial-Realism-CloseUp a fuerza 1.0 sobre las 100 capas que entrena (proyecciones de atencion y MLP de los bloques 25 a 49), mejorando la piel en primeros planos tras el upscaling. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text to video) con la torre `fl2va`.
- Generacion de video a partir de una imagen inicial o de primer y ultimo fotograma (image to video, `MiniMaxH3ImageToVideo`).
- Generacion de video a partir de imagenes y audio de referencia (`MiniMaxH3ReferenceToVideo`, torre `ref2va`).
- Muestreo acelerado: 6-8 pasos con HyperFlow H3 Flash, 2-4 pasos con los adaptadores pi-H3 y decodificacion DWD sin VAE.
- Fusion de LoRA de realismo facial (MiniMax-H3-Facial-Realism-CloseUp) para primeros planos.
- Compatibilidad con ComfyUI mediante `UNETLoader` estandar o loaders especificos (`HyperFlowInt8Loader`).
- No se documentan capacidades de texto, codigo, tool calling, agentes ni multilingues: es un modelo de difusion de video, no un LLM.

## Casos de uso

- Generacion de video publicitario a partir de texto: usar la torre `fl2va` en 6-8 pasos para producir clips cortos desde prompts descriptivos, con la ventaja de que el muestreo reducido permite iterar rapidamente en una sola GPU.
- Animacion de imagenes fijas (image to video): convertir una fotografia o ilustracion en un clip animado con `MiniMaxH3ImageToVideo`, util para redes sociales y contenido editorial.
- Interpolacion entre primer y ultimo fotograma: generar transiciones controladas entre dos imagenes dadas, aplicable a montajes y efectos de continuidad en produccion audiovisual.
- Video con audio y personajes de referencia: usar la torre `ref2va` con `MiniMaxH3ReferenceToVideo` para mantener coherencia de identidad y sincronizacion con audio en piezas de marca o doblaje.
- Prototipado rapido en 2-4 pasos: cargar los adaptadores pi-H3 sobre la torre `fl2va` podada para previsualizar ideas en muy pocos pasos antes de renderizar la version final a mas pasos.
- Retrato y primeros planos de alta calidad: emplear Studio H3 V2, con el LoRA de realismo facial fusionado, para planos cercanos de rostros con piel mas suave y menos artefactos tras el upscaling.
- Pipeline de produccion en ComfyUI: integrar los checkpoints en flujos de nodos con el text encoder y los VAE estandar de Comfy-Org/MiniMax-H3 para automatizar generacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints int8 de 20,1-20,2 GB requieren al menos ~24 GB de VRAM para cargar el modelo completo, mas el text encoder y los VAE; las torres HyperFlow de 16,3-16,8 GB reducen el requisito a ~20-24 GB.
- GPU recomendadas: NVIDIA A100 (40/80 GB) o H100 para produccion y lotes; RTX 4090 (24 GB) para uso individual con las variantes int8.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y previsiblemente en GPUs de 24 GB o superiores; en GPUs de 16 GB no cabe el checkpoint completo sin offloading.
- Opciones de despliegue: ComfyUI (con `UNETLoader` estandar o `HyperFlowInt8Loader` de ComfyUI-Studio-HyperFlow), uncomfy, y los nodos ComfyUI-HyperFlow-Flash y ComfyUI-piFlow para los schedules y adaptadores correspondientes.
- Latencia y throughput: no disponibles; el muestreo en 6-8 pasos (HyperFlow) o 2-4 pasos (pi-H3) reduce el coste frente al muestreo completo del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nodevorg/studio-models-h3 (repack MiniMax H3) | no disponible (checkpoints int8 de 16-20 GB) | no disponible | no disponible | MiniMax H3 Community License | Hugging Face, ComfyUI |
| MiniMaxAI/MiniMax-H3 (original) | no disponible | no disponible | no disponible | MiniMax H3 Community License | Hugging Face |
| Comfy-Org/MiniMax-H3 (pesos estandar para ComfyUI) | no disponible | no disponible | no disponible | MiniMax H3 Community License | Hugging Face |
| H3-Tiny/MiniMax-H3-Tiny-ComfyUI | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de parametros para establecer una comparativa cuantitativa con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Licencia restrictiva: la MiniMax H3 Community License Agreement incluye restricciones territoriales, terminos comerciales y una Acceptable Use Policy; es necesario revisar el LICENSE upstream antes de cualquier uso comercial.
- Solo el LoRA AnyFlow 2.0 (Apache 2.0) escapa de la licencia de MiniMax; los pesos con los que se usa siguen bajo el acuerdo de MiniMax.
- El repositorio no es un producto oficial de MiniMax, Video Rebirth, pi-H3, H3-Tiny, Lovart, NVIDIA ni prithivMLmods; es un repackaging de terceros.
- Los checkpoints HyperFlow no cargan con el loader estandar de H3 de ComfyUI: requieren `HyperFlowInt8Loader` y el schedule de ComfyUI-HyperFlow-Flash.
- Los adaptadores pi-H3 requieren cargarse sobre la torre `fl2va` podada de Comfy-Org/MiniMax-H3 con ComfyUI-piFlow, no sobre los checkpoints de este repositorio.
- Riesgo de artefactos y alucinacion visual inherente a los modelos de difusion de video, especialmente con prompts ambiguos o fuera de distribucion.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad publicadas en la informacion disponible.
- El tamano del repositorio (127,3 GB) implica un coste de descarga y almacenamiento elevado; conviene descargar solo los archivos necesarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nodevorg/studio-models-h3
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia upstream: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- HyperFlow H3 Flash (Video Rebirth): https://huggingface.co/VideoRebirthAI/hyperflow-h3-flash
- pi-H3 (Lakonik): https://huggingface.co/Lakonik/pi-H3
- H3-Tiny ComfyUI: https://huggingface.co/H3-Tiny/MiniMax-H3-Tiny-ComfyUI
- H3-VAE-MT (Lovart): https://huggingface.co/lovartai/H3-VAE-MT
- AnyFlow2 LoRA Collections: https://huggingface.co/dc-ai/AnyFlow2-LoRA-Collections
- MiniMax-H3-Facial-Realism-CloseUp: https://huggingface.co/prithivMLmods/MiniMax-H3-Facial-Realism-CloseUp
- Pesos estandar para ComfyUI: https://huggingface.co/Comfy-Org/MiniMax-H3
- ComfyUI-Studio-HyperFlow: https://github.com/NoDevOrg/ComfyUI-Studio-HyperFlow
- ComfyUI-HyperFlow-Flash: https://github.com/Video-Rebirth/ComfyUI-HyperFlow-Flash
- ComfyUI-piFlow: https://github.com/Lakonik/ComfyUI-piFlow
- Guia pi-H3: https://github.com/Lakonik/ComfyUI-piFlow/blob/main/docs/piH3.md
- Plataforma del autor: https://studio.no.dev
