# suigintoudesu/VOVR-Fast-ComfyUI

## Resumen

VOVR-Fast-ComfyUI es un paquete de pesos y flujos de trabajo (workflows) para ComfyUI que implementa la variante acelerada de VOVR (modelo base `VCLab-PolyU/VOVR`), un sistema de restauracion y super-resolucion de imagen y video basado en difusion. El autor es el usuario de Hugging Face `suigintoudesu`, y el repositorio reagrupa en formato `.safetensors` el DiT, los VAE, el codificador de vision y los JSON de workflow listos para arrastrar y soltar.

La propuesta tecnica clave es la inferencia en un unico paso de muestreo (`steps=1, cfg=1.0, sampler=euler, scheduler=simple, denoise=1.0`), lo que permite escalar imagen y video 2x o 4x con un coste computacional muy bajo. El checkpoint principal esta cuantizado en INT8 con rotacion de canales (`int8_tensorwise` + ConvRot, group size 256) y ocupa 1,34 GiB, con un pico de VRAM medido de 1,56 GiB en una RTX 5070 Laptop de 8 GB: cabe, por tanto, en GPU de consumo modestas.

Es relevante ahora porque el repositorio ofrece 50+ dB de PSNR frente a BF16 segun el autor, supera en velocidad a BF16 y evita formatos propietarios y renombrado manual de ficheros. El repo pesa 16,3 GB en total (incluye pistas alternativas), aunque la descarga recomendada por CLI es de unos 2,0 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de un paso de muestreo, con VAE codificador/decodificador y codificador de vision DINOv2 ViT-B/14 |
| Parametros totales | No disponible (el DiT INT8 ocupa 1,34 GiB en disco; numero exacto de parametros no publicado) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de imagen/video, no de texto) |
| Tipos de cuantizacion | INT8 ConvRot (`int8_tensorwise`, gs=256), FP8 nativo, MXFP8, NVFP4, BF16, FP32 (referencia oficial) |
| Idiomas soportados | No aplica (modelo de vision); el repositorio indica "no disponibles" |
| Licencia | MIT |
| Formato de pesos | safetensors (`comfyui_core/`, `vae/`, `clip_vision/`) con metadatos `.comfy_quant` embebidos |

## Arquitectura y entrenamiento

El modelo es un difusion transformer (DiT) de un solo paso de muestreo pensado para restauracion y super-resolucion de imagen y video. El repositorio no publica la composicion del dataset de entrenamiento ni el numero de tokens o pares de imagenes utilizado; solo indica que parte de `VCLab-PolyU/VOVR` mediante fine-tuning. El pipeline de ComfyUI combina tres componentes: el DiT (`vovr_dit_g02_2k_int8_convrot.safetensors`), el codificador de vision `dinov2_vitb14` en FP16 (licencia Apache-2.0, 165 MiB) y dos variantes de VAE: `tae_bi_ema` como codificador rapido (79 MiB) y dos decodificadores alternativos, `lrdec_4k_ema` (105 MiB, decodificacion rapida, usada en imagen y video rapido) y `fcvae_ema` (483 MiB, decodificacion de detalle completo, usada en video).

La innovacion destacable es la cuantizacion INT8 con rotacion de canales (`ConvRot`, group size 256), integrada en ComfyUI mediante metadatos `.comfy_quant` que se leen automaticamente al cargar el checkpoint. Segun el autor, esta variante es mas rapida que BF16 y mantiene mas de 50 dB de PSNR respecto a BF16 en las pruebas publicadas, con un checkpoint de 1,34 GiB y 1,56 GiB de VRAM pico. No se detalla si hubo RLHF, DPO ni otra fase de alineacion, ni datos de entrenamiento adicionales.

## Capacidades

- Super-resolucion de imagen: escalado 2x y 4x con soporte de mosaico (tiling) para imagenes de mayor resolucion (por ejemplo, `kodim01` 4x con tiling).
- Restauracion de imagen: recuperacion de fotos, ilustraciones y material de archivo.
- Super-resolucion y restauracion de video: escalado de 720p a 1440p en clips de 129 fotogramas a 24 fps (segun la demo del autor).
- Inferencia en un solo paso: `steps=1`, `cfg=1.0`, `euler` con `simple`, `denoise=1.0`.
- Cuantizacion multiple embebida: INT8 ConvRot, FP8, MXFP8, NVFP4 y BF16, seleccionable segun hardware.
- Integracion con ComfyUI en dos vias: nodos personalizados (`FireIce096/ComfyUI-VOVR-Fast`, nodos `VOVRFast*`) o el core nativo mediante el PR de ComfyUI #18678 (`UNETLoader`, `VAELoader`, `CLIPVisionLoader`, `VOVRConditioning`, `VOVRDecode`).
- Flujos de trabajo listos para importar en JSON, con descarga automatica de ficheros.
- No dispone de generacion de texto, razonamiento, codigo ni tool calling: es un modelo de vision generativa.

## Casos de uso

- Restauracion de fotografia antigua: el modelo puede procesar imagenes de baja calidad con un solo paso de muestreo y devolver versiones 2x o 4x con mejor definicion, gracias a la combinacion del DiT y el decodificador `lrdec_4k_ema`.
- Escalado de ilustraciones para impresion: usando el flujo de imagen 2x con `LRDec` y tiling, se pueden generar versiones de mayor resolucion de arte digital sin necesidad de GPUs de gama alta (1,56 GiB de VRAM pico en INT8).
- Mejora de video de archivo a 1440p: el flujo de video con `fcvae_ema` que reconstruye detalle (pelo, pelaje, animacion) convierte clips de 720p a 1440p en 129 fotogramas a 24 fps.
- Postproduccion audiovisual en CI/automatizacion: al ser safetensors y compatible con el core de ComfyUI, el pipeline se puede embeber en scripts de batch para escalar lotes de clips sin renombrado manual ni formatos propietarios.
- Procesado en portatiles y equipos de consumo: el checkpoint INT8 ConvRot cabe en 1,56 GiB de VRAM, por lo que se puede ejecutar en GPUs de 8 GB como la RTX 5070 Laptop usada en las pruebas del autor.
- Restauracion de material de animacion: el flujo de video documenta mejoras en animacion ademas de material de archivo y pelaje en la comparativa interactiva de 720p a 1440p publicada por el autor.
- Reescalado de 4x con tiling para imagenes grandes: el checkpoint `vovr_dit_g02_2k_int8_convrot` esta validado con tiling en `kodim01` a 4x con 51,8 dB frente a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible con la nomenclatura estandar (MMLU, HumanEval, GSM8K). El autor publica, en cambio, metricas de calidad de reconstruccion (PSNR en dB frente a BF16) y de VRAM pico para el checkpoint principal, medidas en una RTX 5070 Laptop de 8 GB. Se transcriben a continuacion.

| Checkpoint (`comfyui_core/`) | Formato (`comfy_quant`) | Tamano | VRAM pico | `Grace_Hopper` 2x vs BF16 | `kodim01` 4x Tiled vs BF16 | `akiyo` 17f 2x vs BF16 |
|---|---|---:|---:|---:|---:|---:|
| `vovr_dit_g02_2k_int8_convrot.safetensors` | int8_tensorwise + ConvRot (gs=256) | 1,34 GiB | 1,56 GiB | 50,5 dB | 51,8 dB | 57,4 dB |
| `vovr_dit_g02_2k_bf16.safetensors` | BF16 | No disponible | No disponible | referencia | referencia | referencia |

Notas: los datos de la fila BF16 no se muestran completos en la informacion disponible; el autor la utiliza como linea base. No hay resultados publicados de comparaciones contra otros modelos de super-resolucion.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,56 GiB de pico con el checkpoint INT8 ConvRot y el resto de componentes cargados (VAE y DINOv2 FP16 de 165 MiB), segun las mediciones del autor.
- GPU probadas: RTX 5070 Laptop con 8 GB de VRAM, donde se han validado los flujos de imagen y video de extremo a extremo (`UNETLoader`/`VOVRFastLoadDiT`, `VAELoader`, `CLIPVisionLoader`, `KSampler` de un paso y `VOVRDecode`).
- Cabe en GPU de consumo: si, ya que 1,56 GiB de VRAM permite ejecutarlo en GPUs de 8 GB o superior (RTX 20/30/40/50, segun indica el autor para la rama INT8 ConvRot).
- Opciones de despliegue: ComfyUI, bien con los nodos personalizados `FireIce096/ComfyUI-VOVR-Fast` (recomendado hasta que se integre el PR #18678) o con el core nativo tras la fusion de dicho PR. No se citan otros entornos (vLLM, llama.cpp, Ollama, TGI) porque el modelo no es un LLM.
- Latencia y throughput: no se publican numeros concretos; el autor indica que la variante INT8 ConvRot es mas rapida que BF16, sin valores absolutos por fotograma o segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VOVR-Fast-ComfyUI (INT8 ConvRot) | DiT de tamano no publicado (checkpoint 1,34 GiB) | No aplica (vision) | 50,5-57,4 dB vs BF16 en pruebas del autor; 1,56 GiB VRAM pico | MIT | Hugging Face (`suigintoudesu/VOVR-Fast-ComfyUI`) |
| VOVR (VCLab-PolyU/VOVR) | Modelo base oficial | No aplica (vision) | Referencia FP32 del autor | No disponible en la informacion | Hugging Face (`VCLab-PolyU/VOVR`) |
| Alternativas de super-resolucion de video en ComfyUI (otros upscalers) | No disponible | No aplica (vision) | No disponible en la informacion | No disponible | No disponible |

La comparativa con otros modelos de super-resolucion (por ejemplo, upscalers clasicos ESRGAN o Real-ESRGAN, o flujos de video como Topaz) no consta en la informacion proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo de restauracion de imagen y video dependiente de datos de entrenamiento no publicados, la fidelidad en rostros, texto y objetos pequenos no esta documentada.
- Riesgo de alucinacion visual: los modelos de difusion de super-resolucion pueden inventar texturas y detalles plausibles; el autor no documenta tecnicas de mitigacion mas alla del decodificador de detalle `fcvae_ema`.
- Licencia: el paquete publicado tiene licencia MIT, aunque el codificador DINOv2 ViT-B/14 incluido es Apache-2.0 y depende de la licencia del modelo base `VCLab-PolyU/VOVR`, que no se detalla en la informacion; conviene verificar la compatibilidad antes del uso comercial.
- Restricciones tecnicas de ComfyUI: hasta que se fusione `Comfy-Org/ComfyUI#18678`, el flujo nativo del core pode provocar nodos ausentes; el autor recomienda usar los nodos `FireIce096/ComfyUI-VOVR-Fast`.
- Parametros del sampler: el modelo esta calibrado para `steps=1, cfg=1.0, sampler=euler, scheduler=simple, denoise=1.0`; usar otros valores puede producir resultados no soportados.
- Descarga del repositorio: el repo completo pesa 16,3 GB por incluir pistas alternativas; el autor recomienda descargar solo el subconjunto (~2,0 GiB) mediante la CLI propuesta.
- Cobertura de video: los resultados publicados corresponden a 129 fotogramas a 24 fps; no se documentan rendimientos para clips de mayor duracion o resolucion.

## Enlaces

- Repositorio principal: https://huggingface.co/suigintoudesu/VOVR-Fast-ComfyUI
- Modelo base: https://huggingface.co/VCLab-PolyU/VOVR
- Demo interactiva de video 720p -> 1440p INT8: https://huggingface.co/spaces/suigintoudesu/VOVR-Fast-Video-Lab
- Nodos personalizados: https://github.com/FireIce096/ComfyUI-VOVR-Fast
- Pull request de integracion en el core de ComfyUI: https://github.com/Comfy-Org/ComfyUI/pull/18678
