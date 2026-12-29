# peonist-ai/moss-soundeffect-v2-loom

## Resumen

MOSS SoundEffect v2.0 Loom es un paquete de inferencia del modelo de generacion de efectos de sonido MOSS-SoundEffect-v2.0 de OpenMOSS-Team, adaptado por peonist-ai para ejecutarse en GPU AMD Strix Halo (gfx1151) mediante el runtime halogen de Loom. Convierte prompts de texto en efectos de sonido mono a 48 kHz de entre 0,5 y 30 segundos, usando un transformer DiT (Diffusion Transformer) y un autoencoder de audio.

El paquete no es un modelo nuevo: es una redistribucion con los pesos ya preparados (DiT en BF16 con dimensiones de entrada unica eliminadas, decoder VAE con weight normalization plegada y convoluciones reordenadas), lo que elimina la necesidad de PyTorch y de cualquier paso de conversion. Está pensado para desplegarse con halogen-flash-server 0.25.0 o superior sobre hardware AMD.

Su relevancia es de nicho pero concreta: ofrece una via de inferencia de efectos de sonido en GPU AMD consumer/prosumer sin stack ROCm completo ni PyTorch, con un servidor compatible con una API HTTP similar a `/v1/audio/speech`. El repo ocupa 6,6 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con autoencoder VAE de audio; flow matching con CFG |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (texto a audio; prompts cortos) |
| Tipos de cuantizacion | BF16 (DiT y VAE decoder); el text encoder se redistribuye sin cambios respecto al upstream |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`parameter/dit_bf16.safetensors`, `parameter/vae_decoder_cl.safetensors`, shard del text encoder) |

Otros datos tecnicos: salida mono a 48 kHz, duracion configurable de 0,5 a 30 s, pasos de difusion de 1 a 200 (por defecto 100), CFG scale por defecto 4.0, shift de schedule por defecto 5.0.

## Arquitectura y entrenamiento

El modelo subyacente, MOSS-SoundEffect-v2.0, es un generador texto-a-audio basado en un Diffusion Transformer denoising con un VAE de audio como decoder. El paquete incluye el transformer (`dit_bf16.safetensors`), la mitad decoder del autoencoder (`vae_decoder_cl.safetensors`) y un text encoder con su tokenizer (revision upstream `517659da401f2702565ddafda9379efc7ccfc6ab`). La inferencia utiliza un scheduler de flow matching con shift configurable y classifier-free guidance opcional con `negative_prompt`. Se opcionalmente soporta TeaCache (umbral `tea_cache_l1_thresh`) para acelerar los pasos del DiT a costa de una aproximacion numerica.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion, uso de RLHF/DPO ni detalles del proceso de entrenamiento del modelo upstream en la informacion proporcionada. Las modificaciones de esta version Loom son exclusivamente de empaquetado y layout de pesos, no de reentrenamiento.

## Capacidades

- Generacion de efectos de sonido (SFX) a partir de prompts de texto en mono a 48 kHz.
- Control de duracion entre 0,5 y 30 segundos.
- Prompt negativo opcional para guiado CFG.
- Control de calidad/velocidad mediante `steps` (1-200) y `cfg_scale`.
- Aceleracion opcional con TeaCache (~1,5-2,6x segun umbral).
- Semilla reproducible (RNG Philox de 64 bits).
- Salida en `wav` o `pcm`; streaming soportado para `pcm`.
- Batch concurrente (`B = 2` medido en el ejemplo de rendimiento).
- No soporta tool calling, agentes ni vision: es un modelo generativo de audio.

## Casos de uso

- Diseno de sonido para videojuegos: generar variantes de efectos (lluvia, truenos, impactos) con semillas distintas y duraciones concretas sin biblioteca de samples.
- Postproduccion de audio en video: crear ambientes y foley puntuales (pasos, puertas, cristales) en un pipeline automatizado a partir de guiones o etiquetas.
- Prototipado rapidos de experiencias sonoras en apps moviles o instalaciones interactivas sobre hardware AMD local.
- Generacion de datos sinteticos para evaluacion de modelos de clasificacion de audio o para pruebas de pipelines de audio.
- Produccion de podcast/radio: insertar ambientes de fondo a medida como capas en un flujo de edicion automatizado.
- Investigacion en generacion de audio: servir como baseline accesible en hardware AMD sin instalacion de PyTorch/ROCm completo.
- Demos interactivas: exponer el endpoint HTTP `/v1/audio/speech` con streaming PCM para previsualizacion en un navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, FAD, CLAP score, etc.).

El autor si reporta mediciones de latencia del paquete Loom en AMD Strix Halo (gfx1151):

| Escenario | Duracion | Pasos | Modo | Tiempo |
|---|---|---|---|---|
| Clip 5,0 s | 5,0 s | 50 | BF16 sin cache | ~14,0 s wall |
| Clip 5,0 s | 5,0 s | 50 | BF16 + `tea_cache_l1_thresh: 0.08` | ~9,7 s (coseno 0.9916 vs. sin cache) |
| Clip 4,0 s en batch 2 | 4,0 s | 100 | TeaCache 0.08, `B = 2` | ~10,2 s/clip |
| DiT con `negative_prompt` | - | - | - | 0 ms extra en pasos DiT |

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (gfx1151). El paquete no esta soportado en NVIDIA ni en otras GPUs AMD.
- VRAM estimada: no disponible de forma explicita; el repo ocupa 6,6 GB en disco (BF16) y el autor no publica un minimo de memoria. En una APU Strix Halo el modelo reside en memoria compartida del sistema.
- Cabe en GPU consumer/prosumer: si, en APU AMD Strix Halo; no en GPUs NVIDIA consumer.
- Runtime: halogen-flash-server >= 0.25.0 (imagen `ghcr.io/peonist-ai/halogen-flash-server:0.25.0` o superior). No requiere PyTorch.
- Despliegue mediante `podman` con passthrough de `/dev/kfd` y `/dev/dri`, y `HALOGEN_CHECKPOINT` apuntando al directorio del paquete.
- Interfaz: servidor HTTP en `127.0.0.1:8731` con endpoint `/v1/audio/speech`.
- Latencia y throughput: segun los datos del autor (ver tabla de benchmarks), ~10-14 s para clips de 4-5 s en BF16 con pasos 50-100.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este paquete.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Salida | Licencia | Hardware |
|---|---|---|---|---|---|---|
| peonist-ai/moss-soundeffect-v2-loom | DiT + VAE empaquetado | no disponible | no aplica | Audio mono 48 kHz, 0,5-30 s | Apache-2.0 | AMD Strix Halo (gfx1151), halogen-flash-server |
| OpenMOSS-Team/MOSS-SoundEffect-v2.0 | DiT + VAE (upstream) | no disponible | no aplica | Audio mono 48 kHz, 0,5-30 s | Apache-2.0 (segun el paquete) | No disponible en la informacion; no optimizado para Strix Halo |
| Otros modelos texto-a-audio | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion solida es frente al modelo upstream del que deriva: la version Loom redistribuye los mismos pesos en safetensors BF16 y decoder VAE adaptado, con runtime AMD; el upstream requiere su propio stack de inferencia y no esta empaquetado para halogen. No se dispone de modelos similares concretos con datos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion de hardware severa: solo funciona en AMD Strix Halo (gfx1151) y con halogen-flash-server 0.25.0 o superior. Imagenes anteriores no pueden abrir el paquete.
- No requiere PyTorch, pero si un contenedor podman con passthrough de dispositivos KFD/DRM; el proceso necesita `--security-opt seccomp=unconfined`.
- El paquete omite explicitamente el encoder del autoencoder ("decoder half"): no sirve para tareas de codificacion audio-a-latentes.
- El text encoder y el tokenizer estan sin modificar respecto al upstream; cualquier limitacion de esos componentes se hereda.
- La salida es mono a 48 kHz; no hay estereo ni espacializacion.
- La duracion maxima es de 30 s; no apta para ambientes largos sin concatenacion manual.
- La aceleracion con TeaCache introduce una aproximacion (coseno 0.9916 segun el autor); en produccion conviene validar perceptual y numericamente, especialmente en `tea_cache_l1_thresh` alto.
- No se ha publicado informacion sobre sesgos, calidad percibida, ni sobre el regimen de entrenamiento del modelo base; riesgos de contenido no deseado en prompts abiertos deben gestionarse en capa de aplicacion.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha; es un paquete reciente (creado el 2026-12-26) sin validacion de la comunidad.
- Mientras el codigo del modelo subyacente es Apache-2.0, los archivos bajo `motif/` provienen de ROCm/hrx-loom-library con licencia MIT (`ROCM-LOOM-LICENSE`); hay que respetar ambas en redistribuciones.

## Enlaces

- Hugging Face: https://huggingface.co/peonist-ai/moss-soundeffect-v2-loom
- Modelo base upstream: https://huggingface.co/OpenMOSS-Team/MOSS-SoundEffect-v2.0
- Repositorio programa textiles: https://github.com/peonist-ai/textiles/tree/main/programs/wenis/moss-soundeffect-v2
- Libreria Loom (ROCm/hrx-loom-library): no disponible como URL explicita en la informacion; referenciada en la model card
- Imagen de despliegue: `ghcr.io/peonist-ai/halogen-flash-server:0.25.0` (no se proporciona URL web)
