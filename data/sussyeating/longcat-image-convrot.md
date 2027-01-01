# SUSSYEATING/LongCat-Image-ConvRot

## Resumen

LongCat-Image ConvRot es una familia de checkpoints de difusion cuantizados en un unico archivo (`diffusion-single-file`) derivados de **meituan-longcat/LongCat-Image**, un modelo DiT (Diffusion Transformer) bilingue ingles/chino de 6,2B de parametros. La publica el usuario SUSSYEATING y esta pensada para usarse directamente en ComfyUI como sustituto de menor peso del checkpoint BF16 original (`longcat_image_bf16.safetensors`, 12,54 GB).

El modelo resuelve el problema del consumo de VRAM en generacion de imagen con text rendering bilingue: mantiene la capacidad de renderizar tipografia en ingles y chino, el fotorrealismo, la generacion multi-aspecto (1024x1024, 1344x768, 768x1344) y el flujo Image-to-Image, pero reduce el peso entre un 49,6 % y un 71,3 % segun el nivel de cuantizacion.

Es relevante ahora porque permite ejecutar un DiT de 6,2B en GPUs de consumo y en GPUs de datacenter economicas (por ejemplo, una NVIDIA L4 de 24 GB) con pico de VRAM de 6,14 GB en INT4, sin nodos personalizados y con kernels CUDA nativos de `comfy-kitchen`. Existen tres niveles: INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de 160 bloques transformer con capas lineales cuantizadas por ConvRot |
| Parametros totales | 6,2B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (pipeline text-to-image; el texto se procesa con el text encoder `qwen_2.5_vl_7b_fp8_scaled.safetensors`) |
| Tipos de cuantizacion | INT8 `int8_tensorwise`, INT6 `w6a8_int8`, INT4 `asym_w4a8_int8`; `convrot_groupsize=256`; embedders de entrada/texto/tiempo, proyeccion final, normas y sesgos en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (archivo unico para ComfyUI, `diffusion-single-file`) |

Tabla de checkpoints disponibles:

| Nivel | Archivo | Tamano (vs 12,54 GB BF16) | Reduccion | Formato |
|---|---|---|---|---|
| INT8 ConvRot | `longcat-image-int8-convrot.safetensors` | 6,32 GB | -49,6 % | `int8_tensorwise` (160/160) |
| INT6 ConvRot | `longcat-image-int6-convrot.safetensors` | 5,15 GB | -58,9 % | `w6a8_int8` (160/160) |
| INT4 ConvRot | `longcat-image-int4-convrot.safetensors` | 3,59 GB | -71,3 % | `asym_w4a8_int8` (160/160) |

## Arquitectura y entrenamiento

El modelo base es un Diffusion Transformer (DiT) de 6,2B de parametros con 160 bloques transformer. Esta version aplica cuantizacion **ConvRot** de forma estricta a las 160/160 capas lineales de los bloques transformer, con `convrot_groupsize=256`, y sin capas mixtas de respaldo: cada nivel de cuantizacion usa un unico ancho de bit en todas las capas. Los embedders de entrada, texto y tiempo, la proyeccion final, las normas y los sesgos se mantienen en BF16.

La cuantizacion es de tipo peso-activacion (W8A8, W6A8 y W4A8) y se ejecuta en inferencia sobre kernels CUDA de **comfy-kitchen**, lo que permite cargar el checkpoint directamente en ComfyUI sin nodos personalizados. El pipeline recomendado usa `euler` / `simple`, 30-50 pasos, `CFG=4.0` y `CFGNorm` con `strength=1.0`. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion Text-to-Image con resoluciones nativas 1024x1024, 1344x768 y 768x1344.
- Renderizado de tipografia a nivel de caracter en ingles y chino: el texto objetivo se encierra entre comillas inglesas (`"..."` / `'...'`) o chinas (`“...”` / `‘...’`) para activar el text rendering.
- Image-to-Image con control de `denoise` (la evaluacion publicada usa `denoise=0.65`).
- Fotorrealismo en escenas, interiores, paisajes y posters.
- Capacidad bilingue EN/ZH nativa, incluyendo calligrafia y neon tipografico en chino.
- Integracion nativa en ComfyUI mediante el nodo estandar `Load Diffusion Model`, sin custom nodes.
- Soporte multi-aspecto para formato ancho (1344x768) y vertical (768x1344).
- No dispone de tool calling, function calling, capacidades de agente ni modo de razonamiento, al ser un modelo de difusion para imagen.

## Casos de uso

- **Generacion de posters e imagenes promocionales con texto**: el modo de text rendering por comillas permite incorporar titulares en ingles o chino directamente en la imagen, algo que la mayoria de modelos de difusion no resuelve bien; util para carteleria de campanas en mercados angloparlantes y sinofonos.
- **Prototipado grafico en estudios de diseno**: con el nivel INT8 (6,32 GB) se obtiene una fidelidad de SSIM media de 0,8940 y PSNR de 27,07 dB frente al BF16, suficiente para bocetos iterativos con 30 pasos y `CFG=4.0`.
- **Generacion de assets en pipelines de CI/CD**: al ser un archivo unico compatible con `Load Diffusion Model` de ComfyUI, se puede versionar y desplegar en un flujo automatizado de generacion de imagenes sin instalar nodos adicionales.
- **Generacion en GPUs de consumo para creadores individuales**: el nivel INT4 (3,59 GB) permite ejecutar el modelo en GPUs con menos de 16 GB de VRAM, con pico medido de 6,14 GB en una L4; viable para trabajos personales y de prototipado.
- **Edicion de imagen con Image-to-Image**: el modo I2I con `denoise=0.65` mantiene una PSNR de 39,54 dB (INT8), 33,92 dB (INT6) y 30,62 dB (INT4) frente al BF16, por lo que es apto para estilizado y retoques conservadores.
- **Generacion de variantes de formato a partir de un mismo prompt**: soporte nativo de 1344x768 y 768x1344 para adaptar una misma escena a banners horizontales y stories verticales sin recortes agresivos.
- **Traduccion visual de contenido EN/ZH**: util en comercio internacional para generar imagenes con texto en chino o ingles sin modelos adicionales de OCR o re-composicion.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre una NVIDIA L4 de 24 GB, con 10 casos bilingues no vistos (7 T2I cuadrados 1024x1024, 2 T2I multi-aspecto 1344x768 y 768x1344, y 1 I2I 1024x1024 con `denoise=0.65`), 30 pasos, `CFG=4.0`, `CFGNorm=1.0`, `euler` / `simple`, comparados contra el BF16 `Comfy-Org/LongCat-Image`.

| Nivel | Cosine media/min | SSIM media/min | PSNR media / I2I | LPIPS media / I2I | Tiempo medio | VRAM pico |
|---|---|---|---|---|---|---|
| BF16 baseline | ref | ref | ref | ref | 51,19 s | 15,02 GB |
| INT8 ConvRot | 0,98786 / 0,9303 | 0,8940 / 0,5591 | 27,07 dB / 39,54 dB | 0,0824 / 0,0046 | 35,27 s (-31 %) | 8,89 GB |
| INT6 ConvRot | 0,98575 / 0,9341 | 0,8638 / 0,5515 | 24,84 dB / 33,92 dB | 0,1143 / 0,0140 | 36,50 s (-29 %) | 7,71 GB |
| INT4 ConvRot | 0,97865 / 0,9491 | 0,7898 / 0,6021 | 21,14 dB / 30,62 dB | 0,1726 / 0,0358 | 36,37 s (-29 %) | 6,14 GB |

Nota del autor: en el caso `e1_en_neon` (seed 42), INT8 e INT6 siguen un angulo de encuadre de calle alternativo al BF16, enrolando igualmente el rotulo neon "JAZZ CLUB OPEN LATE". Excluyendo ese caso, INT8 promedia 0,99425 de Cosine, 0,9312 de SSIM, 28,25 dB de PSNR y 0,0458 de LPIPS.

## Requisitos de hardware

- **VRAM estimada en inferencia** (medida en NVIDIA L4 24 GB): INT8 8,89 GB, INT6 7,71 GB, INT4 6,14 GB; BF16 de referencia 15,02 GB.
- **GPU recomendadas**: NVIDIA L4 (24 GB, la plataforma usada en la evaluacion), cualquier GPU con >= 16 GB para BF16, >= 10 GB para INT8, >= 8 GB para INT6 e >= 6 GB para INT4. GPUs de datacenter como A100 y H100 soportan los tres niveles sin problemas.
- **Cabe en GPU de consumo**: si en GPUs con 8-12 GB segun nivel: INT4 para tarjetas de 8 GB, INT6 para 8-12 GB e INT8 para tarjetas de 12-16 GB. No requiere `nvidia` de gama alta.
- **Opciones de despliegue**: ComfyUI estandar (>= v0.48.0) con CUDA GPU y `comfy-kitchen`, usando `Load Diffusion Model`, `Load CLIP` (`qwen_2.5_vl_7b_fp8_scaled.safetensors`, tipo `longcat_image`), `Load VAE` (`ae.safetensors`) y `CFGNorm` (`strength=1.0`). No soporta vLLM, llama.cpp, Ollama ni TGI por ser un modelo de difusion.
- **Latencia y throughput estimados**: 35,27 s (INT8), 36,50 s (INT6) y 36,37 s (INT4) por imagen a 30 pasos sobre L4, frente a 51,19 s del BF16; aproximadamente un 29-31 % mas rapido que el BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Text rendering EN/ZH | Licencia | Formato |
|---|---|---|---|---|---|
| LongCat-Image ConvRot (esta ficha) | 6,2B | 1024x1024, 1344x768, 768x1344 | Si, via comillas | Apache-2.0 | safetensors unico para ComfyUI |
| meituan-longcat/LongCat-Image BF16 | 6,2B | Igual | Si | Apache-2.0 (segun la informacion disponible) | safetensors |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos de modelos comparables adicionales en la informacion disponible; la comparativa se limita al propio modelo base BF16.

## Limitaciones y advertencias

- **Deriva visual en casos concretos**: en el caso `e1_en_neon` (seed 42), INT8 e INT6 producen un angulo de calle distinto al BF16, aunque conservan el texto; el autor lo documenta como excepcion.
- **Degradacion en INT4**: SSIM media cae a 0,7898 y PSNR a 21,14 dB, un deterioro notable respecto a INT6 (0,8638 / 24,84 dB), aunque la I2I mantiene 30,62 dB.
- **Sin cuantizacion mixta**: al ser estricto en un unico ancho de bit en las 160/160 capas, no hay ajuste fino por capa; situaciones concretas pueden degradar mas de lo que un esquema mixto mitigaria.
- **Solo idiomas EN y ZH**: no hay evidencia de soporte para castellano u otros idiomas en el text rendering, por lo que se debe encuadrar cualquier texto en ingles o chino con las comillas adecuadas.
- **Dependencia de ComfyUI >= v0.48.0 y kernels `comfy-kitchen`**: no es un modelo portable a otros runners; requiere la version indicada de ComfyUI y una GPU CUDA.
- **Riesgo de alucinacion de texto**: el text rendering a nivel de caracter puede fallar con cadenas largas o caracteres poco frecuentes; no hay datos de benchmarks de exactitud tipografica.
- **Licencia Apache-2.0**: permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al modelo base `meituan-longcat/LongCat-Image`.
- **Sin trazabilidad de entrenamiento**: la informacion disponible no detalla el dataset, el numero de tokens ni tecnicas de alineacion del modelo base, lo que limita evaluar sesgos sistematicos.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/LongCat-Image-ConvRot
- Modelo base: https://huggingface.co/meituan-longcat/LongCat-Image
- Checkpoint BF16 de referencia: `Comfy-Org/LongCat-Image` (`longcat_image_bf16.safetensors`)
- Informe de metricas: `metrics/longcat-image_eval_summary.json` (en el repo)
- Workflow Text-to-Image: `workflows/longcat_image_t2i.json`
- Workflow Image-to-Image: `workflows/longcat_image_i2i.json`
- Text encoder recomendado: `qwen_2.5_vl_7b_fp8_scaled.safetensors`
- VAE recomendado: `ae.safetensors`
