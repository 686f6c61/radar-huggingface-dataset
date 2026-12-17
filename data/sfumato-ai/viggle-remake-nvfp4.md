# sfumato-ai/Viggle-Remake-NVFP4

## Resumen

Viggle-Remake-NVFP4 es una version cuantizada en formato NVFP4 (punto flotante de 4 bits nativo de Blackwell) de Viggle-Remake, un modelo de difusion DiT (Diffusion Transformer) para video-a-video especializado en reemplazo de personajes y edicion de video. Lo publica el usuario sfumato-ai como parte del ecosistema de la herramienta `tela`, y deriva de los modelos base Viggle/Viggle-Remake y MiniMaxAI/MiniMax-H3. La cuantizacion reduce los pesos del DiT a 12,83 GB por checkpoint (dos variantes: `swap` y `edit`), lo que permite ejecutar el modelo en GPUs Blackwell de consumo como la RTX 5090.

El modelo resuelve el problema de ejecutar un DiT de video de gran tamano en hardware consumer, aplicando una pipeline de cuantizacion mixta que combina E2M1 + UE4M3 con bloques de 16 elementos, una rama SVDQuant de rango 32 en BF16, GPTQ con Hessians de video puro, SmoothQuant, AWQ y la tecnica Four-Over-Six. Es relevante ahora porque demuestra que la cuantizacion nativa FP4 de Blackwell es viable para modelos de difusion de video, con pesos pre-calibrados y verificados sin NaN ni Inf en los 1.532 tensores de cada fichero.

La ficha se centra en los dos checkpoints NVFP4 (`swap` y `edit`), que son el objeto del repositorio; el modelo base completo no se describe aqui en detalle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de video, base MiniMax-H3 / Viggle-Remake |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion de video; no aplica contexto de texto) |
| Tipos de cuantizacion | NVFP4 nativo Blackwell (E2M1 + UE4M3, bloque de 16), rama SVDQuant rango 32 BF16; opciones de activacion MXFP8 (`dit=nvfp4a8`) |
| Idiomas soportados | no disponibles (el pipeline es video-a-video; el prompt de texto se usa para edicion, pero no se declaran idiomas) |
| Licencia | minimax-h3-community-license (`license: other`) |
| Formato de pesos | safetensors (dos ficheros: `viggle-remake-swap-nvfp4.safetensors` y `viggle-remake-edit-nvfp4.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un DiT de difusion para video-a-video derivado de Viggle-Remake, que a su vez se apoya en MiniMax-H3. La cuantizacion se realiza sobre 200 capas lineales del DiT, con un esquema de doble nivel FP4 de Blackwell: cada matriz de pesos usa valores E2M1 escalados por bloque de 16 elementos con un `F8_E4M3` (`weight_scale`) y un `weight_scale_2` FP32 por tensor. Ademas, cada capa absorbe sus 32 direcciones singulares principales (ponderadas por Hessian) en una rama BF16 de bajo rango, siguiendo SVDQuant y HSVDQuant.

La calibracion es puramente de video, sin el prior externo `mix50` de MiniMax-H3: se usan Hessians `[K x K]` de video puro sobre las 200 capas lineales, con 17 clips reales de `swap` (2.626.448 tokens por capa) y 18 clips de `edit` (2.707.232 tokens por capa). Se aplica SmoothQuant + AWQ (con `smooth_alpha=0.50` fijo en `edit`), GPTQ con feedback de error de Cholesky a `K=0` y la tecnica Four-Over-Six (`awq_4over6`). La calibracion se ejecuta en C++ y CUDA dentro de `tela`, sin dependencias de Python.

## Capacidades

- Video-a-video: reemplazo de personajes (`swap`) y edicion de video (`edit`) a partir de un video fuente y una o varias imagenes de referencia.
- Control por prompt de texto para guiar la edicion (por ejemplo, eliminar turbinas en un plano).
- Control fino mediante `--pins` (fotogramas clave), `--knots` (nodos de interpolacion temporal) y `--frames` (numero de fotogramas).
- Soporte de audio: el modelo copia el audio fuente tal cual, sin sintetizar tokens de audio (por eso se excluyen los Hessians de audio con `--av-lambda 0`).
- Inferencia con dos niveles de precision de activacion: `dit=nvfp4` (NVFP4 puro) y `dit=nvfp4a8` (activaciones MXFP8 de 8 bits sobre el mismo checkpoint).
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues de texto; el pipeline es de difusion de video.

## Casos de uso

- Reemplazo de personaje en postproduccion: sustituir el actor de un plano por un personaje de referencia usando el checkpoint `swap` con `--ref` para el video fuente y las imagenes del personaje. El modelo copia el audio original, lo que evita resincronizacion.
- Edicion selectiva de planos: eliminar o modificar elementos concretos de un video (por ejemplo, quitar turbinas de un paisaje) con el checkpoint `edit` y un prompt de texto, controlando los fotogramas clave con `--knots`.
- Creacion de contenido para redes sociales: generar variantes de un mismo clip con distintos personajes o vestuario a partir de imagenes de referencia, ejecutandose en una RTX 5090 o RTX PRO 6000.
- Prototipado de efectos visuales: probar cambios de personaje o de escena antes de pasar a un pipeline de VFX mas costoso, gracias a la inferencia local en FP4.
- Investigacion en cuantizacion de modelos de difusion: el repo documenta la pipeline completa (Hessians de video puro, SVDQuant, GPTQ, Four-Over-Six) y permite reproducir o cuantizar checkpoints y LoRAs propios con `tela quantize`.
- Despliegue en DGX Spark GB10 (`sm_121`): ejecutar el modelo en un equipo compacto de escritorio con GPU Blackwell integrada, usando los mismos checkpoints NVFP4.
- Evaluacion comparativa de precision: usar `dit=nvfp4` frente a `dit=nvfp4a8` sobre el mismo checkpoint para medir el impacto de las activaciones MXFP8 en PSNR/SSIM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de tiempos de render en Blackwell `sm_120` y `sm_121`, asi como las evaluaciones PSNR/SSIM de NVFP4, se anadiran cuando se midan en hardware Blackwell. Los unicos datos verificados son de integridad de exportacion:

| Checkpoint | Tamano | Bytes exactos | Tensores | NaN / Inf |
|---|---:|---:|---:|---:|
| `dit/viggle-remake-swap-nvfp4.safetensors` | 12,83 GB | 12.827.373.888 | 1.532 | 0 / 0 |
| `dit/viggle-remake-edit-nvfp4.safetensors` | 12,83 GB | 12.827.373.904 | 1.532 | 0 / 0 |

## Requisitos de hardware

- VRAM estimada: cada checkpoint NVFP4 pesa 12,83 GB; la VRAM total de inferencia (pesos + activaciones + buffers de difusion) no esta publicada, pero debe superar los 12,83 GB.
- GPU obligatorias: Blackwell unicamente, `sm_120` (RTX 5090, RTX PRO 6000) y `sm_121` (DGX Spark GB10). En RTX 30/40 hay que usar `sfumato-ai/Viggle-Remake-INT4`.
- Cabe en GPU consumer: si, en RTX 5090 (Blackwell, `sm_120`), siempre que la VRAM disponible cubra los 12,83 GB de pesos mas el overhead de inferencia.
- Opciones de despliegue: `tela` (CLI propietaria de Sfumato, con presets `viggle-remake` y soporte de `--quant dit=nvfp4` o `dit=nvfp4a8`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (pendientes de medicion en hardware Blackwell).

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viggle-Remake-NVFP4 | 12,83 GB por checkpoint (FP4) | no aplica | PSNR/SSIM pendientes | minimax-h3-community-license | Hugging Face, solo Blackwell |
| Viggle-Remake-INT4 | no disponible en la informacion | no aplica | no disponible | no disponible en la informacion | Hugging Face, RTX 30/40 |
| Viggle/Viggle-Remake (base) | no disponible en la informacion | no aplica | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| MiniMaxAI/MiniMax-H3 (base) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento ni de parametros de los modelos comparables en la informacion proporcionada; la comparativa se limita a la relacion de derivacion (ambos modelos base son referenciados en el repo) y al publico objetivo de hardware.

## Limitaciones y advertencias

- Restriccion de hardware: solo funciona en GPUs Blackwell `sm_120` y `sm_121`; en RTX 30/40 no es utilizable y hay que recurrir a la variante INT4.
- Licencia: `minimax-h3-community-license` con `license: other`; las condiciones exactas de uso comercial no se detallan en la informacion proporcionada y deben consultarse en el fichero LICENSE del repo.
- Sin datos de calidad: no hay PSNR, SSIM ni evaluaciones visuales publicadas; el impacto de la cuantizacion NVFP4 en la fidelidad del video no esta medido.
- Sin datos de latencia: no se han publicado tiempos de render en Blackwell.
- El modelo copia el audio fuente sin sintetizarlo; no es adecuado para tareas que requieran generacion o edicion de audio.
- No se declaran idiomas soportados ni capacidades de texto general; el prompt de texto se usa solo como guia de edicion.
- La calibracion se hizo con un conjunto concreto de clips (17 para `swap`, 18 para `edit`); el comportamiento fuera de esa distribucion de video no esta documentado.
- Repo de 51,3 GB: incluye ambos checkpoints y material adicional; la descarga completa no es necesaria si solo se usan los dos safetensors del DiT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sfumato-ai/Viggle-Remake-NVFP4
- Modelo base Viggle-Remake: https://huggingface.co/Viggle/Viggle-Remake
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Variante INT4 para RTX 30/40: https://huggingface.co/sfumato-ai/Viggle-Remake-INT4
- Repositorio `tela`: https://github.com/sfumato-ai/tela
- Documentacion de calibracion: https://github.com/sfumato-ai/tela/blob/main/docs/calibration.md
- Listas de prompts de calibracion: https://github.com/sfumato-ai/tela/tree/main/docs/calibration
- Paper SVDQuant: https://arxiv.org/abs/2411.05007
- Paper HSVDQuant: https://arxiv.org/abs/2610.11315
- Paper Four Over Six: https://arxiv.org/abs/2512.02010
- Paper GPTQ: https://arxiv.org/abs/2210.17323
