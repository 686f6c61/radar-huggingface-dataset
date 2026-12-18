# WAS/was-node-suite-weights

## Resumen

WAS Node Suite weights es un repositorio de pesos agregados para el paquete de nodos personalizados WAS Node Suite de ComfyUI, mantenido por el autor WAS. No se trata de un modelo entrenado por este proyecto, sino de una coleccion de checkpoints de terceros (denoising, mejora de baja luminosidad, HDR, eliminacion de fondo, flujo optico, superresolucion y generacion/edicion de video e imagen) reunidos en un unico lugar para que los nodos de ComfyUI no se rompan cuando una copia externa se mueve o se elimina.

El repositorio ocupa 303,7 GB e incluye tanto checkpoints upstream copiados byte a byte como conversiones a safetensors y cuantizaciones int8, W6A8 y W4A8 de modelos como Kandinsky 6, BluePixel-Turbo, Gemma 4 12B instruct (con torres de vision y audio), MiniMax H3 y SPAN-F. Su relevancia practica es de infraestructura: centraliza las dependencias de pesos de un ecosistema de nodos de difusion y restauracion de imagen/video, con licencias heterogeneas por fichero.

No es un modelo de lenguaje generativo en si mismo, sino un contenedor de artefactos de inferencia para pipelines de difusion en ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de pesos heterogeneos: difusion, restauracion de imagen, flujo optico, text encoders, VAE, superresolucion) |
| Parametros totales | No disponible (depende de cada fichero; incluye Gemma 4 12B, Qwen3-VL-8B, Qwen3-VL-4B, Qwen3.5-9B, entre otros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, int8 ConvRot, W6A8, W4A8 (segun familia de modelo) |
| Idiomas soportados | No disponible |
| Licencia | per-file (cada fichero conserva la licencia de su obra original; Apache-2.0, MIT, BSD-3-Clause, otras) |
| Formato de pesos | safetensors, .pth, .pt |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Agrupa artefactos por carpetas funcionales: `denoise/` (SCUNet, NAFNet), `low_light/` (HVI-CIDNet, Retinexformer, DarkIR), `hdr/` (HDRCNN convertido a safetensors), `birefnet/` y `ben2/` (segmentacion y matting), `optical_flow/` (FlowSeek convertido a safetensors, con los pesos de Depth Anything V2 Small que usa para leer profundidad), `models/kandinsky6/` (video con sonido y superresolucion de video en int8 ConvRot, W6A8 y W4A8, con text encoders, audio VAE, K-VAE y upscalers latentes x2/x4), `models/bluepixel/` (BluePixel-Turbo 4K de edicion de imagen en bf16, int8 ConvRot, W6A8 y W4A8, con su autoencoder DC-AE), `models/gemma4/` (Gemma 4 12B instruct en int8 ConvRot con torres de vision y audio), `models/encoder_bridges/` (puentes de text encoder: MiniMax H3 desde Qwen3-VL-8B, MOSS-Image desde Qwen3-VL-4B, y un Qwen3.5-9B empaquetado para MiniMax H3), `models/minimax_h3/` (parche DopeRef de 2,4 GB para el transformer fl2va) y `models/spanf/` (SPAN-F, entrada de superresolucion eficiente de NTIRE 2025, convertida a safetensors).

Las innovaciones tecnicas relevantes son las conversiones y cuantizaciones propias: checkpoints upstream pasados a safetensors para inferencia nativa en ComfyUI, cuantizaciones int8 ConvRot y esquemas W6A8/W4A8 para transformers, y puentes de text encoder que permiten reutilizar modelos como Qwen3-VL como codificadores de texto de otros modelos. Con `features.network: true` en `config.yaml`, el pack descarga bajo demanda un fichero de cada carpeta fuera de `models/` la primera vez que un nodo lo necesita; las carpetas bajo `models/` se colocan manualmente replicando la estructura de `ComfyUI/models`.

## Capacidades

- Restauracion y denoising de imagen con SCUNet y NAFNet (variantes width32 y width64).
- Mejora de imagenes en condiciones de baja luminosidad con HVI-CIDNet (generalizacion, SICE, Sony Total Dark, FiveK), Retinexformer (multiples datasets: LOL v1/v2, FiveK, SID, SMID, SDSD indoor/outdoor) y DarkIR.
- Reconstruccion HDR con HDRCNN.
- Eliminacion de fondo y matting con BiRefNet (General, General-HR, General-dynamic, General-reso_512, DIS, DIS-TR_TEs, COD, HRSOD, Matting-HR, Portrait) y BEN2 base.
- Estimacion de flujo optico con FlowSeek, con lectura de profundidad mediante Depth Anything V2 Small.
- Generacion de video con sonido y superresolucion de video con Kandinsky 6 (variantes cuantizadas y upscalers latentes x2 y x4).
- Edicion de imagen 4K con BluePixel-Turbo y su autoencoder DC-AE.
- Superresolucion 4x con SPAN-F (entrada NTIRE 2025 efficient super-resolution).
- Modelo de lenguaje con vision y audio: Gemma 4 12B instruct en int8 ConvRot, cargable con Language Model Loader.
- Puentes de text encoder para MiniMax H3 y MOSS-Image, y un Qwen3.5-9B empaquetado.
- Parche Ref2VA (DopeRef) para el transformer fl2va de MiniMax H3.
- Integracion con nodos de ComfyUI: Power Preprocessor, HDR Reconstruct, Image Remove Background, Video Motion Model Loader, Load Diffusion Model, nodos de Kandinsky 6, BluePixel Model Loader, BluePixel VAE Loader, Text Encoder Bridge, Load Packed Text Encoder y H3 Ref2VA Patch.

## Casos de uso

- Restauracion de fotografia antigua o danada en flujos de ComfyUI: encadenar SCUNet o NAFNet para denoising y HDRCNN para reconstruccion HDR antes de un upscale con SPAN-F, aprovechando que todos los pesos estan en safetensors y se cargan desde un unico repositorio.
- Mejora de video nocturno o de vigilancia: aplicar HVI-CIDNet o Retinexformer por fotograma en un pipeline de ComfyUI, con la ventaja de disponer de variantes especificas para escenas de muy baja luz (Sony Total Dark, SDSD indoor/outdoor).
- Segmentacion y matting en produccion de contenido: usar BiRefNet (Portrait, Matting-HR, DIS) o BEN2 para extraccion de sujeto y generacion de alfa en pipelines de composicion, con modelos separados por dominio para no degradar la calidad.
- Generacion de video con audio sincronizado: cargar los transformers de Kandinsky 6 en int8 ConvRot o W6A8/W4A8 junto con sus text encoders y audio VAE mediante los nodos de Kandinsky 6, reduciendo huella de VRAM frente a bf16.
- Edicion de imagen en 4K: emplear BluePixel-Turbo con su DC-AE para edicion de alta resolucion en ComfyUI, eligiendo entre bf16 y cuantizaciones int8/W6A8/W4A8 segun la VRAM disponible.
- Reutilizacion de codificadores de texto: usar los puentes de `encoder_bridges/` para alimentar MiniMax H3 desde Qwen3-VL-8B o MOSS-Image desde Qwen3-VL-4B sin duplicar pesos, y el Qwen3.5-9B empaquetado para el flujo de MiniMax H3.
- Superresolucion eficiente: integrar SPAN-F como modelo 4x en Upscale Model Loader para tareas donde el coste computacional de un upscaler de difusion es excesivo.
- Flujo optico para analisis de movimiento: cargar FlowSeek en Video Motion Model Loader para estimar movimiento entre fotogramas con soporte de profundidad.
- Asistente multimodal local: cargar Gemma 4 12B instruct en int8 ConvRot con sus torres de vision y audio mediante Language Model Loader para tareas de comprension de imagen y audio dentro del mismo entorno ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el repositorio completo ocupa 303,7 GB en disco. Cada fichero tiene requisitos propios.
- Gemma 4 12B instruct en int8 ConvRot: aproximadamente 12 GB de pesos mas las torres de vision y audio; requiere GPU con al menos 16-24 GB de VRAM para inferencia comoda.
- Transformers de Kandinsky 6 y BluePixel-Turbo en W4A8/W6A8: reducen la huella frente a bf16, pero los requisitos exactos no estan publicados en la informacion disponible.
- Modelos de restauracion (SCUNet, NAFNet, HVI-CIDNet, Retinexformer, DarkIR, BiRefNet, BEN2, HDRCNN, SPAN-F): por su naturaleza de redes convolucionales o transformers de imagen, son aptos para GPU consumer de gama media-alta (RTX 3060 12 GB en adelante); no se proporcionan cifras exactas.
- GPU recomendadas: no disponible de forma especifica; para los modelos de difusion de video (Kandinsky 6) y edicion 4K (BluePixel-Turbo) se recomienda gama profesional (A100, H100) o consumer de gama alta (RTX 4090) por el volumen de pesos y resolucion.
- Opciones de despliegue: ComfyUI (nativo, con los nodos de WAS Node Suite); descarga automatica de las carpetas fuera de `models/` con `features.network: true`; las carpetas bajo `models/` se copian manualmente a `ComfyUI/models`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | WAS Node Suite weights | Repositorios individuales upstream (p. ej. cszn/SCUNet, ZhengPeng7/BiRefNet, Fediory/HVI-CIDNet) | Checkpoints oficiales de Kandinsky 6 / BluePixel-Turbo |
|---|---|---|---|
| Naturaleza | Agregador de pesos de terceros con conversiones y cuantizaciones | Pesos originales de cada proyecto | Pesos oficiales en bf16/fp16 |
| Tamano | 303,7 GB en total | Variable por proyecto | Variable, mayor en bf16 |
| Formato | safetensors, .pth, .pt | Principalmente .pth/.pt | safetensors |
| Cuantizacion | int8 ConvRot, W6A8, W4A8, bf16 | No incluida | No incluida |
| Licencia | per-file (Apache-2.0, MIT, BSD-3-Clause, otras) | La de cada proyecto | La del proyecto |
| Integracion | Directa con nodos de ComfyUI | Requiere conversion manual | Requiere nodos especificos |

La ventaja diferencial del repositorio es la disponibilidad de variantes cuantizadas y convertidas a safetensors listas para ComfyUI, junto con la centralizacion de dependencias; la contrapartida es un tamano de descarga muy superior al que necesita cualquier flujo concreto.

## Limitaciones y advertencias

- No es un modelo entrenado por el proyecto: cualquier sesgo, limitacion o error de los pesos proviene de los modelos upstream.
- Licencias heterogeneas por fichero: el Kandinsky 6 audio VAE y los transformers de BluePixel son solo para uso no comercial, y el puente de MiniMax H3 arrastra las condiciones territoriales de MiniMax H3. Es obligatorio revisar la licencia de cada fichero antes de un uso comercial.
- El repositorio ocupa 303,7 GB; no es practico clonarlo completo si solo se necesita un subconjunto de modelos.
- Las carpetas bajo `models/` no se descargan automaticamente con `features.network: true`; requieren copia manual a la estructura de `ComfyUI/models`.
- Las cuantizaciones int8 ConvRot, W6A8 y W4A8 pueden introducir perdida de calidad frente a bf16; no se publican evaluaciones comparativas en la informacion disponible.
- La informacion sobre idiomas, contexto y benchmarks no esta disponible; no debe asumirse ningun rendimiento concreto sin medirlo en el caso de uso.
- Algunos ficheros son conversiones a safetensors con tensores sin cambios (FlowSeek) y otros son conversiones propias; conviene validar la fidelidad numerica si se compara con el checkpoint original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WAS/was-node-suite-weights
- WAS Node Suite (ComfyUI): https://github.com/WASasquatch/was-node-suite-comfyui
- SCUNet: https://github.com/cszn/SCUNet
- NAFNet: https://github.com/megvii-research/NAFNet
- HDRCNN: https://github.com/gabrieleilertsen/hdrcnn
- HVI-CIDNet: https://github.com/Fediory/HVI-CIDNet
- Retinexformer: https://github.com/caiyuanhao1998/Retinexformer
- DarkIR: https://github.com/cidautai/DarkIR
- BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- BEN2: https://huggingface.co/PramaLLC/BEN2
