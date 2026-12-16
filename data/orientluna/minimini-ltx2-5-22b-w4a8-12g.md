# OrientLuna/MiniMini-LTX2.5-22B-W4A8-12G

## Resumen

MiniMini-LTX2.5-22B-W4A8-12G es una compilación experimental cuantizada del modelo de generación de vídeo con audio LTX-2.5 (22B, versión destilada) de Lightricks, publicada por el usuario OrientLuna. Su objetivo es reducir el peso del checkpoint desde los 39,132 GiB del original en BF16 hasta 12,551 GiB mediante una combinación de cuantización W4A8 (pesos de 4 y 6 bits, activaciones de 8 bits) y SVDQuant con rango 32, de forma que el modelo pueda ejecutarse en GPUs de consumo con 12-16 GB de VRAM.

La relevancia de esta ficha radica en que demuestra una ruta práctica para llevar un modelo de difusión de vídeo de 22B parámetros a hardware asequible: el autor reporta ejecuciones end-to-end en una RTX 5060 Ti de 16 GB con un presupuesto de planificación de 12,0 GB, manteniendo 22 de los 48 bloques residentes en GPU y generando clips de 1536×896 en dos etapas. No obstante, requiere un runtime específico (OrbitX2V >= 0.5.7) y no es compatible con el nodo estándar `Load Diffusion Model` de ComfyUI.

Se trata de un modelo de imagen-a-vídeo con generación de audio asociada, con arquitectura de difusión y un codificador de texto Gemma-4-12B en INT8, publicado bajo la licencia comunitaria LTX-2.x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (LTX-2.5, destilada) con VAE de vídeo y VAE de audio; codificador de texto Gemma-4-12B |
| Parametros totales | 22B (modelo base LTX-2.5 22B Distilled) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8-12G (w6: 96 capas + w4_svdq: 864 + w4: 480; 2909 capas conservadas) + SVDQuant r=32 |
| Idiomas soportados | No disponible |
| Licencia | ltx-2.x-community-license-agreement |
| Formato de pesos | safetensors (12,551 GiB) |

## Arquitectura y entrenamiento

El modelo deriva de Lightricks/LTX-2.5, un modelo de difusión para generación de vídeo con audio sincronizado, en su variante destilada de 22B parámetros. La compilación de OrientLuna no reentrena el modelo: aplica una cuantización post-entrenamiento híbrida que combina capas en 6 bits (w6, 96 capas), capas en 4 bits con SVDQuant de rango 32 (w4_svdq, 864 capas) y capas en 4 bits estándar (w4, 480 capas), conservando 2909 capas en total. El resultado pesa 12,551 GiB, un 8,5% menos que la versión Mixed-W6W4 del mismo autor (13,714 GiB) y un 67,9% menos que el BF16 original (39,132 GiB).

La inferencia se organiza en etapas: codificación de texto con Gemma-4-12B en INT8 (ejecutada en CPU en el benchmark del autor, con 125,75 s y 21,19 GiB de RSS pico), generación en dos etapas (Stage-2a a 768×448 y Stage-2b de refinado x2 a 1536×896) y decodificación tiled con VAEDecodeTiled (35,36 s, 5,72 GiB de RSS pico). El runtime OrbitX2V >= 0.5.7 aporta auditoría estricta de carga (`audit_status="verified"`), eliminación del prefijo de metadatos `model.diffusion_model.` antes de `convert_old_quants`, preservación de `QuantizedTensor` en `SVDQuantBypassLinear` y streaming con `auto_rebind=True` para el escalado x2 en dos etapas.

## Capacidades

- Generación de vídeo a partir de imagen (pipeline image-to-video) con resolución de salida de hasta 1536×896 en refinado x2.
- Generación de audio sincronizado con el vídeo (se reportan niveles de audio como -57,24 dBFS y -46,01 dBFS en los clips de ejemplo).
- Generación de vídeo en dos etapas con escalador espacial latente x2 (`ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors`).
- Prompts visuales multi-plano: el benchmark reporta un clip cosido de dos planos (89 fotogramas comparados) generado con un prompt solo visual.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.
- Compatibilidad con ComfyUI mediante el plugin ComfyUI-OrbitX2V >= 0.5.7 (no con el cargador estándar de ComfyUI).

## Casos de uso

- Generación de clips publicitarios cortos en hardware de consumo: con 12,551 GiB de checkpoint y un pico de VRAM de Stage-2 de 7,86-8,87 GiB en RTX 5060 Ti 16 GB, un estudio pequeño puede producir clips de 1536×896 sin alquilar GPUs de datacenter.
- Prototipado de imagen-a-vídeo en ComfyUI: el flujo `workflow_comfyui_12g_2stage.json` permite arrastrar y ejecutar un pipeline de dos etapas con audio en una máquina con 16 GB de VRAM y al menos 22 GB de RAM de host.
- Refinado x2 de vídeo existente: el escalador latente espacial x2 permite partir de una generación a 768×448 y refinarla a 1536×896, útil para flujos de postproducción con presupuesto de VRAM limitado.
- Evaluación comparativa de cuantizaciones: el autor publica métricas PSNR/SSIM frente al profesor BF16, lo que permite a investigadores medir la degradación de W4A8+SVDQuant r=32 frente a Mixed-W6W4 y BF16 bajo las mismas semillas.
- Generación de vídeo con audio para redes sociales: clips de 41-49 fotogramas con pista de audio integrada, adecuados para contenido vertical u horizontal de duración corta.
- Investigación en compresión de modelos de difusión: la combinación w6/w4_svdq/w4 con SVDQuant r=32 y la auditoría de carga verificada sirven como referencia reproducible para estudiar el impacto de la cuantización en modelos de vídeo de gran tamaño.
- Despliegue en entornos con RAM de host abundante y GPU modesta: la codificación de texto Gemma-4-12B INT8 se ejecuta en CPU (21,19 GiB de RSS pico), lo que permite reservar toda la VRAM para el modelo de difusión.

## Benchmarks y rendimiento

Benchmark end-to-end en RTX 5060 Ti 16 GB con `budget_gb=12.0` y `orbit-x2v 0.5.7` (`audit_status="verified"`, `keep_gpu_blocks=22/48`):

| Toma (768×448 -> x2 1536×896) | Stage-2a (768×448) | Stage-2b (1536×896) | Calidad vs profesor BF16 en RTX 4090 48 GB | Notas |
|---|---|---|---|---|
| Shot 1 (49f / 48 cmp) | 9,67 s (7,910 GiB pico) | 14,54 s (8,874 GiB pico) | 19,425 dB PSNR / 0,8464 SSIM (0,909× nitidez) | Audio -57,24 dBFS |
| Shot 2 (41f / 40 cmp) | 8,12 s (7,861 GiB pico) | 11,76 s (8,680 GiB pico) | 22,982 dB PSNR / 0,8942 SSIM (0,963× nitidez) | Audio -46,01 dBFS |
| Full 2-Shot Stitched (89 cmp frames) | — | — | 21,247 dB PSNR / 0,8697 SSIM (0,938× nitidez) | Prompt solo visual en dos planos cosidos |

Costes de pipeline completos en el mismo entorno: Stage-1 CPU Gemma-4-12B INT8 125,75 s (21,19 GiB RSS pico, 0,0 GiB GPU); Stage-2a/2b RSS pico 14,29 / 15,08 GiB; Stage-3 VAEDecodeTiled 35,36 s (5,72 GiB RSS pico).

Evaluación A/V de tres vías en una sola RTX 4090 48 GB (1024p, mismas semillas y schedules; `build mean_rel_l2`: 0,06955 -> 0,06839):

| Escena (1024p, 2 etapas) | VRAM CUDA pico (s2a -> s2b) | PSNR vs BF16 | SSIM vs BF16 | Ratio de nitidez | Correlación de audio vs BF16 |
|---|---|---|---|---|---|
| Scene 1 · Cafe Speech AV | BF16: 40,78 -> 42,51G; 14G: 16,17 -> 18,11G; 12G: 15,01 -> 16,95G | 14G: 21,96 dB; 12G: 22,43 dB | 14G: 0,8303; 12G: 0,8486 | 14G: 0,9830×; 12G: 1,0358× | 14G: 0,5510; 12G: 0,3402 |
| Scene 2 · Forge Soundscape AV | BF16: 41,71 -> 42,51G; 14G: 17,10 -> 18,11G; 12G: 15,93 -> 16,95G | 14G: 22,41 dB; 12G: 22,15 dB | 14G: 0,9307; 12G: 0,9253 | 14G: 1,1067×; 12G: 1,0480× | 14G: 0,5761; 12G: 0,1735 |

La información proporcionada se interrumpe tras la fila de Scene 3 (SBM Shot 1 FL2V), por lo que no se dispone de sus métricas completas.

## Requisitos de hardware

- VRAM estimada para inferencia: pico de Stage-2 de 7,86-8,87 GiB en RTX 5060 Ti 16 GB con `budget_gb=12.0`; pico CUDA de 15,01 -> 16,95 GiB en RTX 4090 48 GB para 1024p (frente a 40,78 -> 42,51 GiB en BF16).
- GPU recomendadas: RTX 5060 Ti 16 GB (verificada end-to-end con `orbit-x2v 0.5.7`), RTX 4090 48 GB (evaluación A/V de tres vías). Una GPU física de 12 GB está pendiente de verificación según el autor.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 16 GB con al menos 22 GB de RAM de host disponible; el presupuesto de planificación del motor es `budget_gb=12.0` y mantiene 22/48 bloques en GPU.
- Opciones de despliegue: CLI de OrientLuna/OrbitX2V (>= 0.5.7), plugin ComfyUI-OrbitX2V (>= 0.5.7) con `orbit-x2v >= 0.5.7` en el mismo entorno Python, y `comfy-kitchen >= 0.2.42`. No compatible con el nodo estándar `Load Diffusion Model` de ComfyUI.
- Latencia y throughput medidos: Stage-2a 8,12-9,67 s y Stage-2b 11,76-14,54 s por toma en RTX 5060 Ti 16 GB; codificación de texto en CPU 125,75 s; decodificación VAE tiled 35,36 s.
- Archivos complementarios necesarios: `gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors`, `ltx-2.5-video-vae-bf16.safetensors`, `ltx-2.5-audio-vae-bf16.safetensors` y `ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors`.

## Comparativa con modelos similares

| Modelo | Parametros | Peso en disco | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-LTX2.5-22B-W4A8-12G (este) | 22B | 12,551 GiB (W4A8 + SVDQuant r=32) | No disponible | ltx-2.x-community-license-agreement | Hugging Face y ModelScope; runtime OrbitX2V >= 0.5.7 |
| MiniMini-LTX2.5-22B Mixed-W6W4 14G (mismo autor) | 22B | 13,714 GiB | No disponible | ltx-2.x-community-license-agreement | Hugging Face |
| Lightricks/LTX-2.5 BF16 (modelo base) | 22B | 39,132 GiB | No disponible | ltx-2.x-community-license-agreement | Hugging Face |

Frente a la variante Mixed-W6W4 14G, este build reduce el peso en 1,163 GiB (-8,5%) y mejora ligeramente el PSNR en Scene 1 (22,43 dB frente a 21,96 dB) y el SSIM (0,8486 frente a 0,8303), aunque empeora la correlación de audio en ambas escenas medidas (0,3402 frente a 0,5510 en Scene 1; 0,1735 frente a 0,5761 en Scene 2). Frente al BF16, la reducción de peso es del 67,9% con una pérdida de calidad medida de 19,4-23,0 dB PSNR en las tomas de 1536×896.

## Limitaciones y advertencias

- Requiere un runtime específico: no funciona con el nodo estándar `Load Diffusion Model` de ComfyUI; es obligatorio OrbitX2V >= 0.5.7 (CLI o plugin) y `comfy-kitchen >= 0.2.42`. La versión 0.5.4.1 del plugin es solo el mínimo base y no cubre W4A8-12G.
- La verificación en una GPU física de 12 GB está pendiente según el propio autor; el benchmark publicado usa una RTX 5060 Ti de 16 GB con `budget_gb=12.0`.
- Degradación de audio: la correlación de audio frente al BF16 cae a 0,3402 (Scene 1) y 0,1735 (Scene 2), muy por debajo de la variante Mixed-W6W4 (0,5510 y 0,5761). En aplicaciones donde el audio sincronizado sea crítico, esta cuantización puede no ser adecuada.
- Calidad visual inferior al BF16: PSNR de 19,425-22,982 dB y SSIM de 0,8464-0,8942 en las tomas de 1536×896; el ratio de nitidez oscila entre 0,909× y 1,048× según escena.
- Los datos de Scene 3 (SBM Shot 1 FL2V) están incompletos en la información disponible.
- Licencia comunitaria LTX-2.x: es necesario revisar el acuerdo antes de cualquier uso comercial; no es una licencia permisiva estándar.
- El modelo es una compilación experimental de un tercero (OrientLuna), no una versión oficial de Lightricks; la reproducibilidad depende del mantenimiento de OrbitX2V.
- No se documentan idiomas soportados ni sesgos conocidos en la información disponible.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-LTX2.5-22B-W4A8-12G
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-LTX2.5-22B-W4A8-12G
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Variante Mixed-W6W4 del mismo autor: https://huggingface.co/OrientLuna/MiniMini-LTX2.5-22B
- Repositorio del motor: https://github.com/OrientLuna/OrbitX2V
- Plugin de ComfyUI: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Flujo de ComfyUI: workflow_comfyui_12g_2stage.json (en el repositorio de Hugging Face)
- Informe de benchmark: ltx25_w4a8_12g_hq_report.json (en el repositorio de Hugging Face)
