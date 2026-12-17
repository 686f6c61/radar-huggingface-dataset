# OrientLuna/MiniMini-LTX2.5-22B

## Resumen

MiniMini-LTX2.5-22B es una version cuantizada y compactada del modelo de generacion de video LTX-2.5 22B Distilled de Lightricks, publicada por el usuario OrientLuna. El modelo original es un DiT (diffusion transformer) de 22.000 millones de parametros para generacion de video y audio a partir de imagen o texto, y esta variante lo comprime a 13,71 GiB mediante una combinacion de cuantizacion mixta W6W4 (`w6a8_int8` + `asym_w4a8_int8`) y SVDQuant con rango 32, que anade 336 adaptadores SVDQ.

El objetivo de esta derivada es hacer viable la inferencia de un modelo de video de 22B en GPU de consumo con 16 GB de VRAM. El autor reporta ejecuciones verificadas en una RTX 5060 Ti de 16 GB con 19 GiB de RAM de sistema, alcanzando resoluciones de 1024p (1536x1024 y 1536x896) mediante un pipeline en dos etapas con upscaler espacial x2 y decodificacion VAE por tiles.

Su relevancia radica en que reduce el pico de memoria de inferencia de aproximadamente 39 GiB en BF16 a unos 14,5 GiB, con una perdida de calidad medida de 19,76 dB de PSNR frente al modelo profesor en BF16. No obstante, requiere un runtime especifico (ComfyUI-OrbitX2V >= 0.5.5) y no funciona con el nodo estandar `Load Diffusion Model` de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con cuantizacion mixta W6W4 + SVDQuant r=32; basado en LTX-2.5 22B Distilled |
| Parametros totales | 22B (modelo base); pesos cuantizados de 13,71 GiB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixed-W6W4 (`w6a8_int8` + `asym_w4a8_int8`) con SVDQuant r=32 (336 adaptadores SVDQ); encoder Gemma-4-12B en INT8-ConvRot |
| Idiomas soportados | no disponible |
| Licencia | ltx-2.x-community-license-agreement (Other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Lightricks/LTX-2.5 es un diffusion transformer de 22B de parametros en su variante Distilled, orientado a generacion de video (image-to-video y text-to-video) con generacion de audio asociada. La derivada de OrientLuna no reentrena el modelo: aplica una compresion post-entrenamiento que combina cuantizacion de pesos mixta (6 bits para una parte de las capas y 4 bits asimetricos para otras) con SVDQuant de rango 32, una tecnica que descompone los valores singulares de las activaciones para reducir el error de cuantizacion.

El pipeline se divide en dos etapas: una etapa de generacion a resolucion base (768x448) y una segunda etapa de refinado con un upscaler espacial x2 que lleva la salida hasta 1536x896 o 1536x1024. El text/vision encoder es Gemma-4-12B en formato INT8-ConvRot, incluido en el repositorio (14,32 GiB) para permitir una descarga completa en un solo paso. El runtime OrbitX2V se encarga de eliminar los prefijos de metadatos `model.diffusion_model.` antes de `convert_old_quants`, preservar los `QuantizedTensor` dentro de `SVDQuantBypassLinear` y habilitar `auto_rebind=True` para el streaming entre las dos etapas de upscaling en tarjetas de 16 GB.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) y de texto, con resoluciones de salida de hasta 1536x1024.
- Generacion de audio asociada al video (audio-generation), con pista estéreo AAC.
- Pipeline en dos etapas con upscaling espacial x2 integrado.
- Decodificacion VAE por tiles para reducir el pico de memoria.
- Soporte de prompts visuales (visual-only prompt) en escenas de dos planos (FL2V 2-Shot).
- Compatibilidad con ComfyUI mediante el nodo `CLIPLoader` de tipo `ltxv` y el runtime OrbitX2V.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingueismo en la informacion disponible.

## Casos de uso

- Generacion de video en equipos de consumo: el modelo permite producir clips de hasta 1024p en una GPU de 16 GB, lo que habilita flujos de prototipado y creacion de contenido sin acceso a hardware de datacenter.
- Prototipado de pipelines de image-to-video: con el workflow de dos etapas incluido (`workflow_comfyui_16g_2stage.json`), un desarrollador puede validar la cadena completa de generacion, upscaling y decodificacion en local antes de escalar a produccion.
- Creacion de contenido audiovisual con audio sincronizado: la generacion conjunta de video y pista de audio permite producir clips con sonido sin un pipeline separado, util para demos y piezas cortas.
- Evaluacion comparativa de tecnicas de cuantizacion: el repo incluye demos lado a lado (BF16 frente a 5060 Ti) y metricas de PSNR y SSIM, lo que lo convierte en material de referencia para investigar el impacto de Mixed-W6W4 + SVDQuant en modelos de difusion.
- Integracion en ComfyUI para artistas tecnicos: el workflow listo para arrastrar y el nodo `CLIPLoader` de tipo `ltxv` reducen la friccion de adopcion en estudios pequenos con GPUs de 16 GB.
- Investigacion sobre despliegue de DiT de gran tamano en VRAM limitada: el uso de `auto_rebind=True` y decodificacion VAE por tiles sirve como patron replicable para otros modelos de difusion de 20B+.

## Benchmarks y rendimiento

| Pipeline de benchmark | 4090 40G BF16 (pico) | 5060 Ti 16G (13,71 GiB) pico | Metricas frente a 40G BF16 | Notas |
|---|---|---|---|---|
| Stage-1 Gemma-4-12B INT8 | 15,88 GiB | 14,48 GiB (13,66 GiB RSS) | Reference TE | `CLIPLoader(type="ltxv")` nativo en 9,31 s |
| Stage-2a/2b 1536x1024 x 97f (x2) | 39,13 GiB | 14,51 GiB base -> 13,95 GiB refine | 19,76 dB PSNR | Tiled VAE 4,35 GiB, pico RSS host 17,01 GiB, `wav_rms=0.17989` |
| Strong Buy Melon FL2V 2-Shot 1536x896 (x2) | 39,47 GiB / 40,24 GiB | 7,71 GiB / 8,70 GiB refine | S1 21,28 dB / SSIM 0,919; nitidez 0,987-0,995x | Prompt solo visual; suelo AAC estéreo -48,1 dB frente a -45,4 dB en BF16 |

## Requisitos de hardware

- VRAM estimada para inferencia: 13,71 GiB para los pesos del DiT cuantizado; pico medido de 14,51 GiB en Stage-2a y 13,95 GiB en refine a 1536x1024; 7,71-8,70 GiB en escenas FL2V 2-Shot a 1536x896.
- RAM de sistema: minimo 20 GB disponibles; pico medido de 17,01 GiB de RSS en el benchmark de 1536x1024.
- GPU verificada: NVIDIA RTX 5060 Ti de 16 GB (19 GiB de RAM de sistema).
- Referencia de comparacion: RTX 4090 con 40 GiB en BF16 (pico de 39,13-40,24 GiB).
- Caben en GPU de consumo: si, en tarjetas NVIDIA con 16 GB o mas de VRAM (verificado en RTX 5060 Ti 16 GB).
- Opciones de despliegue: ComfyUI con `OrientLuna/ComfyUI-OrbitX2V >= 0.5.5` o `OrientLuna/OrbitX2V >= 0.5.5`; requiere ComfyUI con soporte LTX-2.5/Gemma-4 (`CLIPLoader` `type="ltxv"`) y `comfy-kitchen >= 0.2.42`. No es compatible con el nodo estandar `Load Diffusion Model` de ComfyUI.
- Archivos auxiliares necesarios desde `Lightricks/LTX-2.5`: `ltx-2.5-video-vae-bf16.safetensors`, `ltx-2.5-audio-vae-bf16.safetensors` y `ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors`.
- Latencia y throughput: no disponible (solo se reporta 9,31 s para la carga del text encoder `CLIPLoader`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-LTX2.5-22B (esta ficha) | 22B (13,71 GiB cuantizado) | Hasta 1536x1024, 97 frames | 19,76 dB PSNR frente a BF16; SSIM 0,919 | ltx-2.x-community-license-agreement | Hugging Face y ModelScope |
| Lightricks/LTX-2.5 (BF16, profesor) | 22B | Hasta 1536x1024, 97 frames | Referencia (pico 39,13-40,24 GiB) | ltx-2.x-community-license-agreement | Hugging Face |
| Otros modelos de video open source de ~14B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere un runtime especifico: no funciona con el nodo estandar `Load Diffusion Model` de ComfyUI; es obligatorio ComfyUI-OrbitX2V u OrbitX2V >= 0.5.5.
- Dependencia de archivos auxiliares del modelo base (VAE de video, VAE de audio y upscaler espacial x2) que no estan incluidos en este repositorio y deben descargarse de `Lightricks/LTX-2.5`.
- Perdida de calidad medible frente al BF16: 19,76 dB de PSNR en 1536x1024 y 21,28 dB / SSIM 0,919 en el caso FL2V 2-Shot; la nitidez se mantiene en 0,987-0,995x.
- El suelo de audio AAC estéreo empeora ligeramente frente a BF16 (-48,1 dB frente a -45,4 dB).
- Requiere al menos 16 GB de VRAM y 20 GB de RAM de sistema; por debajo de esos valores no hay garantia de ejecucion.
- Licencia comunitaria LTX-2.x: es necesario revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial; no es una licencia permisiva tipo Apache o MIT.
- El modelo esta orientado a generacion de video y audio; no se documentan capacidades de texto, codigo, razonamiento ni tool calling.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Riesgo de alucinacion visual y sesgos: no se documentan evaluaciones especificas en la informacion disponible.
- El repositorio tiene un numero muy bajo de descargas (22) y likes (0) en el momento de la consulta; conviene validar la reproducibilidad de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-LTX2.5-22B
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-LTX2.5-22B
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Runtime ComfyUI: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Runtime OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Workflow ComfyUI 16 GB (en el repo): `workflow_comfyui_16g_2stage.json`
- Demos (en el repo): `demos/strong_buy_melon_fl2v_1024p_5060ti.mp4`, `demos/strong_buy_melon_fl2v_1024p_compare_bf16_vs_5060ti.mp4`, `demos/strong_buy_melon_fl2v_1024p_strip.png`
- Licencia (en el repo): `LICENSE` y `NOTICE`
