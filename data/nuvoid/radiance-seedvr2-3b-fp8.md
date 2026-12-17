# nuvoid/radiance-seedvr2-3b-fp8

## Resumen

`nuvoid/radiance-seedvr2-3b-fp8` es un contenedor en formato RAD2 del modelo de superresolucion y restauracion de imagen SeedVR2 3B de ByteDance, convertido por el usuario nuvoid para el motor de inferencia Radiance (version 2.10.0 o superior). No es un modelo nuevo: es un reempaquetado del checkpoint FP8 E4M3 publicado por numz en `numz/SeedVR2_comfyUI`, junto con `pos_emb.pt` del repositorio oficial `ByteDance-Seed/SeedVR2-3B`, ambos bajo licencia Apache-2.0.

SeedVR2 3B es un modelo de difusion de un solo paso para restauracion de imagen (superresolucion, eliminacion de ruido y artefactos) con unos 3.000 millones de parametros. La relevancia de esta ficha es practica: permite servir el modelo en el motor Radiance con cuantizacion FP8 por bloques de 128x128, lo que reduce el peso del checkpoint a 3,60 GiB y habilita su despliegue como filtro de restauracion via API HTTP (`POST /v1/images/edits`, capacidad `image_upscale`).

El contenedor esta pensado para imagenes fijas: la model card advierte de que para video seria necesario reconvertir con `--set restoration.clip_frames=N`. El autor indica explicitamente que no se ha probado en carga sobre una flota en el momento de la publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SeedVR2 (difusion de un solo paso, `seedvr2` en Radiance) |
| Parametros totales | 3B (aproximadamente 3.000 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); max tokens del contenedor: 4096 |
| Tipos de cuantizacion | FP8 E4M3 por bloques de 128x128 (W8A8); resto en bf16, RoPE en f32 |
| Idiomas soportados | no disponible (modelo de imagen, sin entrada de texto libre) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (RAD2, contenedor de Radiance); 765 pesos, 3,60 GiB |

Datos adicionales del contenedor: `seedvr2.tile_side=1024`, sha256 `c02210c50f0dd1b9e9f7688d9f1dcaf1ccf98bb431c59631f504efcbf9b6baa9`, tamano del repo en Hugging Face 3,9 GB, creado el 2026-12-16.

## Arquitectura y entrenamiento

SeedVR2 es un modelo de difusion de un solo paso (one-step diffusion) para restauracion de imagen desarrollado por ByteDance. La arquitectura `seedvr2` que implementa Radiance combina un VAE 3D causal con un bloque de difusion que opera sobre tokens de imagen; el contenedor declara 765 pesos y un limite de 4096 tokens por pasada. La cuantizacion FP8 se aplica solo a las capas lineales de los bloques, manteniendo los codigos E4M3 originales bajo una escala unitaria por bloque de 128x128; como el release no incluye escalas, la receta fija `scale_value=1` para reproducir exactamente los valores del checkpoint.

El resto de componentes se mantiene en bf16: el VAE 3D causal y el prompt positivo fijo se convierten desde sus precisiones originales, la tabla RoPE se guarda en f32 y el embedding de timestep para t = 1000 se pliega en las modulaciones durante la conversion. El error de cuantizacion maximo reportado es 2,085e-03 (informe top-20, correspondiente al remanente bf16). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; la model card no los menciona.

## Capacidades

- Restauracion de imagen y superresolucion (capacidad declarada `image_upscale`), con factor de escala configurable via parametro `scale` en la peticion.
- Procesamiento por tiles de 1024 pixeles (`seedvr2.tile_side=1024`): el core divide la imagen en tiles y el plugin restaura cada uno a su tamano.
- Difusion de un solo paso, lo que reduce el coste de inferencia frente a modelos de difusion multi-paso.
- Reproducibilidad mediante `seedvr2.seed`, que fija el ruido de una imagen fija usando el flujo Philox de Radiance (reproduce la salida de Radiance, no la del `torch.randn_like` de referencia).
- Servicio via API HTTP: `POST /v1/images/edits` con parametros `model`, `image` y `scale`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de imagen.

## Casos de uso

- Restauracion de fotografias antiguas o degradadas: el modelo elimina ruido y artefactos de compresion en un solo paso de difusion, adecuado para lotes de digitalizacion donde el coste por imagen debe ser bajo.
- Superresolucion para impresion: con `scale=2` o superior y tiles de 1024 px, permite ampliar imagenes de baja resolucion antes de enviarlas a imprenta o a un pipeline de diseno.
- Limpieza de imagenes generadas por IA: corrige artefactos y texturas inconsistentes en salidas de modelos generativos antes de publicarlas.
- Mejora de miniaturas y assets web: integrado en un pipeline de CDN o de procesamiento de medios, se invoca via `POST /v1/images/edits` para generar versiones de alta resolucion bajo demanda.
- Restauracion de fotogramas en postproduccion de video: aunque el contenedor esta configurado para imagen fija, la model card indica que puede reconvertirse con `--set restoration.clip_frames=N` para procesar clips, lo que lo hace util en flujos de restauracion de archivo audiovisual.
- Digitalizacion de documentos y material de archivo: mejora de escaneos con ruido o baja resolucion antes de tareas de OCR o catalogacion.
- Despliegue en flotas de inferencia con Radiance: la configuracion `fleet.yaml` incluida (`tp: 1`, `max-num-batched-tokens: 4096`, `priority: 50`) permite incorporarlo como servicio de restauracion en una infraestructura existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de PSNR, SSIM, LPIPS ni comparativas cuantitativas con otros modelos de superresolucion.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 3,60 GiB en disco; con el VAE en bf16, la tabla RoPE en f32 y las activaciones de tiles de 1024 px, se estima un consumo en torno a 6-8 GB de VRAM, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPUs consumer de gama alta (RTX 4090, 24 GB) y en GPUs de datacenter (A100, H100), pero el autor no publica requisitos verificados.
- Cabe en GPU consumer: previsiblemente si, en tarjetas con 8 GB o mas, aunque no esta confirmado por el autor.
- Opciones de despliegue: exclusivamente Radiance 2.10.0 o superior (formato `.rad`/RAD2). No se distribuye en safetensors, GGUF ni otros formatos; para ComfyUI habria que usar el checkpoint original `seedvr2_ema_3b_fp8_e4m3fn.safetensors` de `numz/SeedVR2_comfyUI`.
- Latencia y throughput: no disponible. El autor advierte que el contenedor no se ha probado en carga sobre una flota.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Contexto / tiles | Disponibilidad |
|---|---|---|---|---|---|
| nuvoid/radiance-seedvr2-3b-fp8 | 3B | `.rad` (Radiance) | Apache-2.0 | tiles de 1024 px, max 4096 tokens | Hugging Face, requiere Radiance 2.10.0+ |
| ByteDance-Seed/SeedVR2-3B | 3B | safetensors (bf16/fp16) | Apache-2.0 | no disponible | Hugging Face oficial |
| numz/SeedVR2_comfyUI | 3B | safetensors FP8 E4M3 | Apache-2.0 | no disponible | Hugging Face, para ComfyUI |

No se dispone de datos de rendimiento comparativo entre estas variantes; las tres comparten los mismos pesos base y difieren en el formato de empaquetado y el motor de inferencia.

## Limitaciones y advertencias

- El contenedor esta configurado para imagenes fijas; para video es necesario reconvertir con `--set restoration.clip_frames=N` y ajustar `--max-tok` a `58 + rows * (1 + (N + 2) / 4)`, donde `rows = (tile_side / 16)^2`.
- El autor indica explicitamente que el modelo no se ha probado en carga sobre una flota en el momento de la publicacion; debe verificarse antes de usarlo en produccion.
- La reproducibilidad con `seedvr2.seed` usa el flujo Philox de Radiance, por lo que no coincide con la salida de la implementacion de referencia (`torch.randn_like`).
- El error de cuantizacion maximo reportado es 2,085e-03; no se documenta su impacto visual en imagenes de alta frecuencia.
- No hay informacion sobre sesgos, riesgo de alucinacion visual (artefactos generados) ni limitaciones por tipo de contenido.
- Dependencia fuerte del motor Radiance: el formato `.rad` no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Aunque la licencia es Apache-2.0, el uso comercial esta permitido con atribucion; el autor no anade restricciones adicionales, pero tampoco ofrece garantias.
- El modelo no acepta prompts de texto libre; el prompt positivo esta fijo en el contenedor.

## Enlaces

- Hugging Face: https://huggingface.co/nuvoid/radiance-seedvr2-3b-fp8
- Modelo base oficial: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Checkpoint FP8 para ComfyUI: https://huggingface.co/numz/SeedVR2_comfyUI
- Motor Radiance (referencia en la model card): `stilldeadcode/radiance:2.10.0`
