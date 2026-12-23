# NekoPatsu/Qwen3.5-9B-to-2B-TextEncoder

## Resumen

Qwen3.5-9B-to-2B-TextEncoder es un text encoder especializado publicado por el usuario NekoPatsu en Hugging Face, pensado para pipelines de generacion de imagen con MOSS-Image (base y SFT). Su funcion no es generar texto, sino sustituir al text encoder Qwen3.5-9B original (7,4 GB, espacio de representacion de 4096 dimensiones) por un backbone Qwen3.5-2B cuantizado a INT8 (1,76 GB, 2048 dimensiones) al que se le acopla un puente residual entrenado que proyecta las activaciones de 2048 a 4096 dimensiones.

El componente clave es el puente `B2`, un MLP residual SwiGLU 4x con normalizacion RMS previa que combina 8 "taps" de activaciones del backbone (embed_tokens, las salidas de las seis capas de atencion completa L3, L7, L11, L15, L19 y L23, y L21) para reconstruir el espacio latente del modelo 9B. El resultado son 2,12 GiB totales frente a los 7,4 GiB del 9B original, lo que reduce el consumo de VRAM en unos 5,29 GiB y permite ejecutar simultaneamente MOSS-Image INT8, el text encoder 2B y el VAE de Flux2 dentro de 12 GB de VRAM sin offloading entre text encoder y DiT.

Es relevante ahora porque demuestra una tecnica de "downgrade bridge": reemplazar un text encoder grande por uno pequeno cuantizado preservando la fidelidad de representacion (coseno medio de 0,89775 sobre 32 prompts estrictamente no vistos), algo aplicable a cualquier pipeline que espere estados ocultos de Qwen3.5-9B. El modelo se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 2,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen3.5-2B (INT8 ConvRot-256) + puente residual MLP SwiGLU 4x con 8 taps |
| Parametros totales | 1,882B en el LLM backbone (BF16 de origen); tamano del puente no disponible en parametros, 368 MiB en pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 per-channel en embed_tokens, INT8 ConvRot-256 en 150 capas lineales, BF16 en 36 proyecciones in_proj_a/b y normas; 8,02 bpw |
| Idiomas soportados | No disponibles (el dataset de calibracion incluye prompts en ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo unico `Qwen3.5-2B-Uncensored-MOSS-TE-int-quality.safetensors`, 2,117 GiB) y safetensors separado para el puente (`moss_qwen35_2b_bridge_v3.safetensors`, 368 MiB) |

## Arquitectura y entrenamiento

El backbone parte de HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive en BF16, con 1,882B parametros de LLM puro y un vocabulario de 248.320 tokens identico al de Qwen3.5-9B. Para uso como text encoder en txt2img se eliminan `lm_head`, `mtp` y `visual`. La cuantizacion resultante ocupa 1,757 GiB a 8,02 bits por peso y mantiene una fidelidad frente a BF16 de coseno medio 0,99953 y minimo 0,99936 sobre 32 prompts no vistos, con rel_L2 de 0,0308 y cero NaN.

El puente `B2` resuelve el problema de que una proyeccion lineal simple de 2048 a 4096 dimensiones tiene un techo de rango del 50%. Se extraen 8 taps de activaciones (embed_tokens, salidas de las seis capas de atencion completa L3, L7, L11, L15, L19 y L23, y L21), lo que da 16.384 dimensiones de entrada, y se proyectan mediante un MLP residual SwiGLU 4x con Pre-RMSNorm. El puente se calibro tras la cuantizacion sobre 7.691 prompts reales diversos (509.509 tokens: fotorrealismo, Midjourney, SDXL, anime, lenguaje natural en chino, tipografia de poster y JSON). La inferencia del puente es puramente token-wise y paralela, con menos de 3 ms de sobrecoste.

## Capacidades

- Extraccion de representaciones de texto (text encoder) para modelos de difusion, en concreto MOSS-Image Base y SFT.
- Proyeccion de estados ocultos de 2048 a 4096 dimensiones para emular el espacio de representacion de Qwen3.5-9B.
- Compatibilidad drop-in con pipelines que esperan estados ocultos de Qwen3.5-9B, incluidos flujos comunitarios que encadenan el puente hacia modelos de video o audio como MiniMax-H3 en GPUs de 8 GB.
- Inferencia token-wise paralela con sobrecoste inferior a 3 ms por prompt.
- No incluye generacion de texto, tool calling, razonamiento multi-paso ni capacidades de agente: el modelo esta recortado para uso exclusivo como text encoder.
- No incluye torre visual (ViT omitida intencionalmente para eficiencia en txt2img); img2img e inpaint funcionan a traves del VAE estandar.
- Soporte de integracion con SD WebUI Forge - Neo (extension sin edicion de core) y ComfyUI (nodos personalizados en beta: `MOSSQwen35_2BLoader` y `MOSSQwen35_2BBridge`).

## Casos de uso

- Generacion de imagen en GPUs de 12 GB: sustituir el text encoder Qwen3.5-9B (7,42 GiB cargados) por este 2B (2,17 GiB, pico 2,40 GiB) permite ejecutar MOSS-Image INT8 (5,16 GiB) y Flux2 VAE (0,16 GiB) simultaneamente con un pico de 9,50 GiB, eliminando el offloading entre text encoder y DiT.
- Generacion de imagen en GPUs de 8 GB: el ahorro de 5,29 GiB de VRAM hace viable el pipeline completo en tarjetas de 8 GB, escenario que el autor menciona explicitamente para flujos comunitarios.
- Reduccion de latencia en pipelines de txt2img: la codificacion de prompt baja de 0,57 s/prompt con el 9B a 0,192 s/prompt con el 2B (3,0x mas rapido) en una RTX 4070 de 12 GB con Forge-Neo.
- Flujos de trabajo en ComfyUI: mediante los nodos `MOSSQwen35_2BLoader` y `MOSSQwen35_2BBridge`, integrar el text encoder y el puente en grafos de generacion de imagen existentes.
- Extension de SD WebUI Forge - Neo: instalar el zip de extension en `extensions/sd-forge-moss-qwen35-2b/` y seleccionar el safetensors del 2B junto a `flux2-vae.safetensors` en el desplegable de VAE / Text Encoder, con ajustes recomendados Euler, Simple, 32-50 pasos, CFG 3,5-4,5 y Shift 5,0.
- Reutilizacion en pipelines downstream que esperan estados ocultos de Qwen3.5-9B: cualquier flujo que consuma las representaciones del 9B (por ejemplo, cadenas hacia modelos de video o audio) puede recibir las salidas proyectadas del puente `B2` sin cambiar la interfaz.
- Adjuntar el puente a backbones alternativos: el archivo `moss_qwen35_2b_bridge_v3.safetensors` (368 MiB) permite acoplar el puente a ficheros GGUF o BF16 de Qwen3.5-2B sin usar el safetensors todo-en-uno.

## Benchmarks y rendimiento

Comparativa de arquitecturas de puente sobre 32 prompts estrictamente no vistos:

| Puente | Taps | Prompts de entrenamiento | Tamano | Coseno medio (Unseen-32) | Coseno minimo (Unseen-32) | Showdown-4 medio | Rel L2 medio |
|---|---|---|---:|---:|---:|---:|---:|
| A0 lineal simple (2048 a 4096) | 1 | 2,6k | 16 MB | 0,85437 | 0,77771 | 0,85215 | 0,5105 |
| A1 ridge multi-tap (8192 a 4096) | 4 | 2,6k | 64 MB | 0,87558 | 0,79298 | 0,87244 | 0,4729 |
| B1 4-tap + 2xSwiGLU residual | 4 | 2,6k | 136 MB | 0,88273 | 0,79707 | 0,87858 | 0,4579 |
| C1 4-tap + 2L atencion bidireccional | 4 | 2,6k | 178 MB | 0,87759 | 0,79419 | 0,87386 | 0,4684 |
| A2 ridge ponderado 8-tap (16384 a 4096) | 8 | 7,7k | 128 MB | 0,88827 | 0,82801 | 0,88473 | 0,4487 |
| D1 8-tap + transformer causal-RoPE 3L | 8 | 7,7k | 400 MB | 0,88995 | 0,83250 | 0,88644 | 0,4572 |
| B2 8-tap + 4xSwiGLU residual (publicado) | 8 | 7,7k | 368 MB | 0,89775 | 0,83551 | 0,89237 | 0,4373 |

Fidelidad del backbone cuantizado frente a BF16 (Unseen-32): coseno medio 0,99953, coseno minimo 0,99936, rel_L2 0,0308, cero NaN.

Rendimiento real en RTX 4070 de 12 GB con Forge-Neo:

| Metrica | Qwen3.5-9B int-quality | Qwen3.5-2B int-quality (B2) |
|---|---:|---:|
| Tamano de fichero | 7,405 GiB | 2,117 GiB (3,5x menor) |
| VRAM cargada del TE | 7,42 GiB | 2,17 GiB (pico 2,40 GiB) |
| Latencia de codificacion de prompt | 0,57 s/prompt | 0,192 s/prompt (3,0x mas rapido) |
| Co-residencia con MOSS INT8 (5,16 GiB) + Flux2 VAE (0,16 GiB) | Offloading TE-DiT | Los tres caben simultaneamente (pico 9,50 GiB en 12 GB) |

## Requisitos de hardware

- VRAM estimada para inferencia: 2,17 GiB cargados y pico de 2,40 GiB para el text encoder 2B con puente; el 9B original requiere 7,42 GiB.
- Pipeline completo MOSS-Image INT8 + text encoder 2B + Flux2 VAE: pico de 9,50 GiB, cabe en GPUs de 12 GB y el autor indica que tambien en 8 GB sin offloading TE-DiT.
- GPU recomendadas: RTX 4070 de 12 GB es el hardware medido por el autor; GPUs consumer de 8 GB o mas son el objetivo declarado. Datos para A100, H100 u otras GPUs profesionales: no disponibles.
- Cabe en GPU consumer: si, desde 8 GB de VRAM para el pipeline completo, y desde aproximadamente 2,5 GB si solo se ejecuta el text encoder.
- Opciones de despliegue: SD WebUI Forge - Neo (extension incluida), ComfyUI (nodos beta incluidos), y uso directo del safetensors en pipelines personalizados; el puente separado permite acoplarse a ficheros GGUF o BF16 de Qwen3.5-2B. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: 0,192 s/prompt en RTX 4070 de 12 GB con Forge-Neo; sobrecoste del puente inferior a 3 ms por prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension de representacion | Tamano en disco | Latencia de prompt | Licencia |
|---|---|---:|---:|---:|---|
| Qwen3.5-9B int-quality (referencia) | 9B | 4096 | 7,405 GiB | 0,57 s/prompt | no disponible |
| Qwen3.5-2B-Uncensored-MOSS-TE-int-quality (este) | 1,882B + puente | 4096 (proyectado) | 2,117 GiB | 0,192 s/prompt | Apache 2.0 |
| HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive (base) | 1,882B | 2048 | no disponible | no disponible | no disponible |

Frente al Qwen3.5-9B original, este modelo reduce el tamano 3,5x y la latencia 3,0x, con una fidelidad de representacion de coseno medio 0,89775 sobre prompts no vistos. Frente a su modelo base sin puente, la diferencia es la proyeccion a 4096 dimensiones que permite compatibilidad drop-in con pipelines MOSS-Image. No se dispone de comparativas con otros text encoders (T5, CLIP, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- La fidelidad de representacion no es perfecta: coseno medio de 0,89775 y minimo de 0,83551 frente a los estados ocultos reales de Qwen3.5-9B, con rel_L2 medio de 0,4373. Puede haber degradacion cualitativa en prompts fuera de la distribucion de calibracion.
- El backbone deriva de una variante "Uncensored" y "Aggressive" de Qwen3.5-2B; el comportamiento de contenido sin censura puede no ser adecuado para todos los entornos de produccion.
- El modelo no genera texto ni soporta tool calling, agentes o razonamiento: es exclusivamente un text encoder. No debe usarse como LLM.
- La torre visual (ViT) se omite intencionalmente, por lo que no hay soporte de vision; img2img e inpaint dependen del VAE estandar.
- Las integraciones de ComfyUI estan marcadas como beta por el autor.
- Los nombres de fichero se mantienen intencionalmente sin cambios por compatibilidad con flujos existentes, lo que puede resultar confuso.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad independientes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene licencia no disponible en la informacion proporcionada; conviene verificar la cadena de licencias antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NekoPatsu/Qwen3.5-9B-to-2B-TextEncoder
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive
- MOSS-Image Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
