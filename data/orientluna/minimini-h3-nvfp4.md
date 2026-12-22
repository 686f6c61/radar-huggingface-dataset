# OrientLuna/MiniMini-H3-NVFP4

## Resumen

MiniMini-H3-NVFP4 es una version cuantizada en NVFP4 del modelo MiniMax-H3 de MiniMaxAI, especializado en generacion de video y audio sincronizado a partir de imagenes (pipeline `image-to-video`). La publica el usuario OrientLuna y se distribuye bajo la licencia comunitaria `minimax-h3-community-license-agreement`. El modelo emplea cuantizacion nativa Blackwell NVFP4 combinada con SVDQuant r=32, con dos checkpoints (`FL2VA` y `Ref2VA`) de 11,95 GiB cada uno, lo que permite ejecutar generacion audiovisual de 20 pasos en GPUs RTX de la serie 50 con 16 GB de VRAM.

La relevancia del modelo radica en que reduce el requisito de memoria de MiniMax-H3 hasta un rango de 12,0 a 13,8 GiB de VRAM en la segunda etapa, habilitando inferencia en hardware de consumo Blackwell (`sm_120`) que de otro modo quedaria fuera del alcance. La cuantizacion cubre los 50 bloques del DiT con FFN de ancho completo (14336) y no presenta claves base faltantes ni inesperadas segun la auditoria estricta del autor.

El repositorio ocupa 25,7 GB e incluye workflows de ComfyUI, scripts de evaluacion y checkpoints cuantizados. La carga requiere el runtime OrbitX2V (`orbit-x2v >= 0.5.7`, recomendado `>= 0.7.0`) o el nodo de ComfyUI `ComfyUI-OrbitX2V`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de MiniMax-H3 con 50 bloques y FFN de ancho completo (14336); cuantizacion NVFP4 + SVDQuant r=32 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 nativo Blackwell con SVDQuant r=32; VAE de video en FP16 o INT8 (`minimax_h3_video_vae_int8_convrot`); VAE de audio en FP32 |
| Idiomas soportados | no disponible (la model card menciona dialogo en ingles y mandarin como casos de prueba) |
| Licencia | minimax-h3-community-license-agreement (`other`) |
| Formato de pesos | safetensors (checkpoints `FL2VA` y `Ref2VA` de 11,95 GiB cada uno) |

## Arquitectura y entrenamiento

MiniMini-H3-NVFP4 es una adaptacion cuantizada de MiniMax-H3, un modelo de difusion con arquitectura DiT para generacion conjunta de video y audio. El checkpoint cuantizado mantiene los 50 bloques del modelo base con FFN de ancho completo (14336 unidades) y aplica NVFP4 (formato de 4 bits nativo de Blackwell) junto con SVDQuant con rango r=32. La auditoria estricta del autor reporta 0 claves base faltantes y 0 inesperadas.

El modelo base MiniMax-H3 se ofrece en dos variantes: `FL2VA` (first-last to video-audio) y `Ref2VA` (reference to video-audio). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El runtime OrbitX2V aporta innovaciones de ejecucion como atencion SageFP8 en Blackwell, cache de pasos con guarda de deriva de audio (`audio_drift_guard`) y decodificacion VAE rapida (`OrbitX2VFastVAEDecode`), que reducen el tiempo de inferencia de 278 s a 164 s en un clip de 832x480x124f con 20 pasos.

## Capacidades

- Generacion de video a partir de imagenes (image-to-video) con dos modos: `FL2VA` (primer y ultimo fotograma) y `Ref2VA` (video de referencia).
- Generacion de audio sincronizado con el video, incluyendo dialogo hablado (probado en ingles y mandarin) y efectos de sonido ambiente.
- Generacion multi-imagen con sincronizacion audio-video en 20 pasos.
- Soporte de cuantizacion NVFP4 nativa en GPUs Blackwell (`sm_120`), con ejecucion `scaled_mm_nvfp4` sin fallbacks a dequantizacion.
- Aceleracion mediante atencion SageFP8, cache de pasos (`StepCache`) y VAE rapido de 24 capas.
- Integracion con ComfyUI mediante los nodos `OrbitX2VLoadDiT` y `OrbitX2VLoadH3UNET`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision general fuera del pipeline de generacion de video.

## Casos de uso

- Generacion de clips publicitarios cortos: el modelo produce videos de 832x480 con audio sincronizado en 20 pasos, adecuado para prototipos de anuncios con dialogo y efectos de sonido en GPUs de 16 GB.
- Creacion de contenido para redes sociales: con `FL2VA` se pueden interpolar primer y ultimo fotograma para generar transiciones animadas con audio ambiente.
- Animacion de imagenes fijas con narracion: `Ref2VA` permite generar video con dialogo a partir de una imagen de referencia, util para presentaciones y demos de producto.
- Prototipado rapido en ComfyUI: los workflows incluidos (`workflow_comfyui_16g.json`, `workflow_comfyui_12g_platos_key.json`) permiten iterar sobre prompts y estilos sin salir de la interfaz.
- Evaluacion de modelos de difusion en hardware de consumo: el modelo sirve como banco de pruebas para investigar cuantizacion NVFP4 y SVDQuant en GPUs RTX 5060 Ti.
- Generacion de video con audio en entornos con VRAM limitada: con el text encoder `Plato's Key` y un limite externo de 12 GB se completa un clip E2E de 3 etapas en 11,964 GiB de VRAM libre.
- Investigacion sobre sincronizacion audio-video: las metricas de PSNR (23,83 dB) y las guardas de deriva de audio permiten estudiar la fidelidad de la generacion conjunta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas de rendimiento de inferencia en RTX 5060 Ti 16 GB:

| Escenario (832x480 x 124f, 20 pasos) | Baseline (Exact + FP16 VAE) | v0.7.0 (SageFP8 + AV StepCache + FastVAE) | Ganancia |
|---|---|---|---|
| FL2VA NVFP4 (Dawn Viaduct) | 278,27 s (DiT 250,38 s, VAE 21,34 s) | 164,09 s (DiT 152,05 s @ 12,69 GiB, VAE 6,19 s) | 1,70x E2E (-41,0%), PSNR 23,83 dB |
| Ref2VA NVFP4 (Terminal Arrival) | 276,93 s (DiT 248,78 s, VAE 21,36 s) | 166,07 s (DiT 153,92 s @ 12,60 GiB, VAE 6,21 s) | 1,67x E2E, 6 vetos de audio_drift_guard |

## Requisitos de hardware

- VRAM estimada: 12,0 a 13,8 GiB en la segunda etapa con `keep=44/50` bloques; 11,964 GiB de VRAM libre en el E2E de 12 GB con `Plato's Key`.
- GPU recomendadas: RTX 5060 Ti 16 GB (`sm_120`) verificada; DGX Spark `sm_121` pendiente de verificacion en dispositivo.
- En GPUs pre-Blackwell (`sm_86`/`sm_89`) no se recomienda este build NVFP4; el autor sugiere usar `MiniMini-H3-FastOmni`, `TriPrism` o `FL2VA/Ref2VA v1.1` en W4A8/W3A8.
- RAM de host: >= 24 GB para el E2E de 12 GB con `Plato's Key`; ~25 GiB disponibles en las pruebas de auditoria.
- Opciones de despliegue: CLI `OrientLuna/OrbitX2V` (`orbit-x2v >= 0.5.7`, recomendado `>= 0.7.0`), ComfyUI con `ComfyUI-OrbitX2V` y `comfy-kitchen >= 0.2.42` en ComfyUI v0.47.0/v0.49.0/master.
- Latencia: 164-166 s por clip de 832x480x124f a 20 pasos con aceleracion v0.7.0; 277-278 s en baseline.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-NVFP4 | no disponible (checkpoints de 11,95 GiB) | no disponible | 164-166 s/clip (832x480x124f, 20 pasos) en RTX 5060 Ti | minimax-h3-community-license-agreement | Hugging Face y ModelScope |
| MiniMax-H3 (base) | no disponible | no disponible | no disponible | minimax-h3-community-license-agreement | Hugging Face (`MiniMaxAI/MiniMax-H3`) |
| MiniMini-H3-FastOmni | no disponible | no disponible | no disponible | no disponible | mencionado por el autor para GPUs pre-Blackwell |
| TriPrism | no disponible | no disponible | no disponible | no disponible | mencionado por el autor para GPUs pre-Blackwell |

## Limitaciones y advertencias

- Requiere hardware Blackwell (`sm_120`) para la ejecucion NVFP4 nativa; en GPUs anteriores el rendimiento se degrada o el modelo no es adecuado.
- Dependencia estricta del runtime OrbitX2V (`>= 0.5.7`) y de `ComfyUI-OrbitX2V`; no funciona con cargadores genericos de safetensors.
- El E2E de 12 GB solo se ha verificado con `FL2VA NVFP4` y `Plato's Key`; el hardware fisico de 12 GB y el muestreo E2E de `Ref2VA` en 12 GB estan pendientes de verificacion.
- `Plato's Key` con `Qwen3.5-2B` funciona mejor para visuales, SFX ambiente y dialogo corto en ingles; para discurso en mandarin nitido se recomienda el encoder de 32B (16 GB+).
- Riesgo de deriva de audio en generaciones largas, mitigado parcialmente por `audio_drift_guard` (6 vetos registrados en la prueba de Ref2VA).
- La licencia `minimax-h3-community-license-agreement` es de tipo `other`; deben revisarse sus restricciones de uso comercial antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos, idiomas soportados oficialmente ni tasas de alucinacion.
- El modelo esta orientado exclusivamente a generacion de video/audio; no es un LLM de proposito general.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-NVFP4
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-NVFP4
- Repositorio CLI OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Repositorio ComfyUI-OrbitX2V: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Text encoder Plato's Key: https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3
- Workflow ComfyUI 16 GB: `workflow_comfyui_16g.json` (en el repositorio)
- Workflow ComfyUI 12 GB con Plato's Key: `workflow_comfyui_12g_platos_key.json` (en el repositorio)
- Informe de evaluacion E2E 12 GB: `eval/h3_nvfp4_12g_e2e_report.json` (en el repositorio)
