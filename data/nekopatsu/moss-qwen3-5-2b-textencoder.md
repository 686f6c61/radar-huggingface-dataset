# NekoPatsu/MOSS-Qwen3.5-2B-TextEncoder

## Resumen

MOSS-Qwen3.5-2B-TextEncoder es un text encoder cuantizado de 2,12 GiB diseñado por NekoPatsu como sustituto ligero del text encoder Qwen3.5-9B (7,4-8,9 GiB) que utiliza el modelo de generacion de imagen MOSS-Image de OpenMOSS-Team. El problema que resuelve es de VRAM: con el encoder de 9B, MOSS-Image en int8 no cabe junto al VAE de Flux2 en una GPU de 12 GB sin hacer offloading entre text encoder y DiT. Este paquete reduce el encoder a 2,17 GiB cargados y permite que los tres componentes coexistan (9,50 GiB de pico en una RTX 4070 de 12 GB).

La pieza tecnica clave es un puente de residual SwiGLU de 8 taps y 4x (`B2`, 368 MiB) que proyecta las representaciones del backbone Qwen3.5-2B de 2048 a 4096 dimensiones, calibrado tras la cuantizacion sobre 7.691 prompts reales. El resultado es una fidelidad media de coseno de 0,89775 frente al encoder de 9B en 32 prompts no vistos, con una latencia de codificacion de 0,192 s por prompt (3,0x mas rapida que la version de 9B).

El modelo deriva de HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive, una variante sin censura de Qwen3.5-2B, con licencia Apache 2.0. Se distribuye como safetensors en un unico archivo junto con un puente independiente y una extension para SD WebUI Forge - Neo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-2B) con puente residual SwiGLU de 8 taps y 4x (`B2`) |
| Parametros totales | 1,882B parametros LLM puros en el backbone (sin `lm_head`, `mtp` ni `visual`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 ConvRot-256 (150 capas lineales + `embed_tokens` por canal), BF16 para 36 `in_proj_a/b` y normas; 8,02 bpw |
| Idiomas soportados | no disponible (el dataset de calibracion incluye prompts en chino e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-2B, un transformer decoder-only de 1,882B parametros con vocabulario de 248.320 tokens, identico al de Qwen3.5-9B. Para uso como text encoder de generacion de imagen se eliminaron `lm_head`, `mtp` y la torre visual. La cuantizacion aplica INT8 ConvRot-256 a 150 capas lineales y a `embed_tokens` (por canal), manteniendo en BF16 36 proyecciones `in_proj_a/b` y las normas; el resultado pesa 1,757 GiB y mantiene una fidelidad media de coseno de 0,99953 y minima de 0,99936 frente al BF16 en 32 prompts no vistos, con L2 relativo de 0,0308 y cero NaN.

El puente `B2` resuelve el salto de dimensionalidad 2048 a 4096 que exige MOSS-Image. En lugar de una proyeccion lineal unica (que alcanza un techo de rango del 50% y una coseno media de 0,85437), extrae 8 taps de espectro completo: `embed_tokens`, las salidas de las 6 capas de atencion completa `[L3, L7, L11, L15, L19, L23]` y `L21`, formando una representacion de 16.384 dimensiones. Esa representacion se proyecta mediante un MLP residual SwiGLU con Pre-RMSNorm y factor 4x, calibrado tras la cuantizacion sobre 7.691 prompts reales (509.509 tokens) de dominios diversos: fotorrealismo, Midjourney, SDXL, anime, chino natural, tipografia de poster y JSON. El puente es puramente token-wise y anade menos de 3 ms de overhead.

## Capacidades

- Codificacion de texto para generacion de imagen txt2img con MOSS-Image, sustituyendo al text encoder Qwen3.5-9B.
- Proyeccion de embeddings de 2048 a 4096 dimensiones mediante el puente `B2` con alineacion semantica calibrada.
- Procesamiento paralelo token-wise, sin atencion adicional en el puente, con overhead inferior a 3 ms.
- Soporte de prompts multilingues en la practica (el dataset de calibracion incluye chino e ingles), aunque no hay declaracion formal de idiomas.
- Compatibilidad con SD WebUI Forge - Neo mediante la extension incluida.
- Compatibilidad con checkpoints MOSS-Image cuantizados en `int8_convrot` y con el VAE de Flux2.
- No dispone de torre visual, `lm_head` ni `mtp`: no genera texto ni procesa imagenes como entrada.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking.

## Casos de uso

- Generacion de imagen en GPU de 12 GB: permite ejecutar MOSS-Image en int8 (5,16 GiB) junto al text encoder de 2B (2,17 GiB) y el VAE de Flux2 (0,16 GiB) de forma simultanea, con un pico de 9,50 GiB, eliminando el offloading text encoder-DiT que exige la version de 9B.
- Pipelines de txt2img en produccion con presupuesto de VRAM ajustado: reduce el peso del text encoder de 7,405 GiB a 2,117 GiB (3,5x menor) y la latencia de codificacion de 0,57 s a 0,192 s por prompt, lo que acelera la generacion por lotes.
- Integracion en SD WebUI Forge - Neo: la extension `SDUI-Forge-Neo-MOSS-Qwen3.5-2B.zip` se instala sin modificar el nucleo y expone el encoder en el desplegable de VAE / Text Encoder junto a checkpoints MOSS-Image.
- Flujos de trabajo con VAE img2img e inpaint: al omitir la torre visual ViT, el modo de referencia de vision encoder de `ai-toolkit` se desactiva sin avisos, mientras que img2img e inpaint estandar funcionan con normalidad.
- Despliegue en equipos con RTX 4070 o GPUs consumer equivalentes de 12 GB: escenario medido por el autor con 0,192 s por prompt y pico de 2,40 GiB para el encoder.
- Reutilizacion del puente `B2` independiente: el archivo `moss_qwen35_2b_bridge_v3.safetensors` (368 MiB) permite acoplar el puente a archivos Qwen3.5-2B en GGUF o BF16 sin cuantizar, para experimentar con distintas cuantizaciones del backbone.

## Benchmarks y rendimiento

Resultados del puente sobre 32 prompts estrictamente no vistos y comparativa de arquitecturas de puente:

| Puente | Taps | Prompts de entrenamiento | Tamano | Coseno media (Unseen-32) | Coseno minima (Unseen-32) | Showdown-4 media | L2 relativo medio |
|---|---|---|---:|---:|---:|---:|---:|
| `A0` lineal unica (2048 a 4096) | 1 | 2,6k | 16 MB | 0,85437 | 0,77771 | 0,85215 | 0,5105 |
| `A1` ridge multi-tap (8192 a 4096) | 4 | 2,6k | 64 MB | 0,87558 | 0,79298 | 0,87244 | 0,4729 |
| `B1` 4 taps + SwiGLU residual 2x | 4 | 2,6k | 136 MB | 0,88273 | 0,79707 | 0,87858 | 0,4579 |
| `C1` 4 taps + atencion bidireccional 2L | 4 | 2,6k | 178 MB | 0,87759 | 0,79419 | 0,87386 | 0,4684 |
| `A2` ridge ponderado 8 taps (16384 a 4096) | 8 | 7,7k | 128 MB | 0,88827 | 0,82801 | 0,88473 | 0,4487 |
| `D1` 8 taps + transformer causal-RoPE 3L | 8 | 7,7k | 400 MB | 0,88995 | 0,83250 | 0,88644 | 0,4572 |
| **`B2` 8 taps + SwiGLU residual 4x (enviado)** | **8** | **7,7k** | **368 MB** | **0,89775** | **0,83551** | **0,89237** | **0,4373** |

Fidelidad del backbone cuantizado frente a BF16 (Unseen-32): coseno medio 0,99953, coseno minimo 0,99936, L2 relativo 0,0308, cero NaN.

Rendimiento real en RTX 4070 de 12 GB con Forge-Neo:

| Metrica | Qwen3.5-9B int-quality | Qwen3.5-2B int-quality (B2) |
|---|---:|---:|
| Tamano de archivo | 7,405 GiB | 2,117 GiB (3,5x menor) |
| VRAM cargada del TE | 7,42 GiB | 2,17 GiB (pico 2,40 GiB) |
| Latencia de codificacion | 0,57 s/prompt | 0,192 s/prompt (3,0x mas rapido) |
| Co-residencia con MOSS INT8 (5,16 GiB) + Flux2 VAE (0,16 GiB) | Offload TE-DiT | Los tres caben (pico 9,50 GiB / 12 GB) |

No se han publicado resultados de benchmarks generales de LLM (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el text encoder: 2,17 GiB cargado, con pico de 2,40 GiB en la configuracion medida.
- VRAM total del pipeline completo: 9,50 GiB de pico con MOSS-Image int8 (5,16 GiB) y Flux2 VAE (0,16 GiB).
- GPU recomendada: RTX 4070 de 12 GB (escenario medido por el autor); cabe en cualquier GPU consumer con al menos 10 GB de VRAM libre para el pipeline completo.
- No cabe en GPUs de 8 GB con el pipeline completo; el encoder aislado si cabe.
- Opciones de despliegue: SD WebUI Forge - Neo mediante la extension incluida; el puente independiente permite acoplar a archivos Qwen3.5-2B en GGUF o BF16. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el modelo es un text encoder de difusion, no un LLM generativo.
- Latencia: 0,192 s por prompt en RTX 4070; overhead del puente inferior a 3 ms.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso | Tamano en disco |
|---|---|---|---|---|---|
| MOSS-Qwen3.5-2B-TextEncoder (este) | 1,882B (backbone) + puente B2 | no disponible | Apache 2.0 | Text encoder para MOSS-Image | 2,117 GiB |
| Qwen3.5-9B int-quality (encoder original) | 9B (no disponible el desglose) | no disponible | no disponible | Text encoder para MOSS-Image | 7,405 GiB |
| Qwen3.5-2B-Uncensored-HauhauCS-Aggressive (base) | 1,882B | no disponible | no disponible | LLM base | no disponible |

Frente al encoder de 9B, este modelo ocupa 3,5x menos disco, consume 5,25 GiB menos de VRAM y codifica 3,0x mas rapido, a cambio de una fidelidad de coseno media de 0,89775 en lugar de la paridad exacta del 9B. No se dispone de datos para comparar con otros text encoders de difusion (T5, CLIP, Llama) porque el puente esta calibrado especificamente para el espacio de embeddings de MOSS-Image.

## Limitaciones y advertencias

- El backbone deriva de una variante "Uncensored" de Qwen3.5-2B; el autor no documenta evaluaciones de sesgo ni de seguridad, y la ausencia de censura puede producir salidas no filtradas en prompts sensibles.
- La fidelidad frente al encoder de 9B es aproximada (coseno medio 0,89775, minimo 0,83551 en prompts no vistos): puede haber degradacion en prompts muy alejados de la distribucion de calibracion (los 7.691 prompts cubren fotorrealismo, anime, chino, tipografia y JSON).
- No hay torre visual ni `lm_head`: el modelo no sirve para generacion de texto, vision ni como LLM autonomo, solo como text encoder de MOSS-Image.
- La longitud de contexto no esta documentada; no se garantiza el comportamiento con prompts muy largos.
- Los idiomas soportados no estan declarados formalmente; la calibracion incluye chino e ingles, pero no hay evaluacion de otros idiomas.
- La licencia Apache 2.0 del paquete no cubre necesariamente el modelo base (HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive), cuya licencia no se especifica en la informacion disponible; conviene verificar antes de uso comercial.
- El modelo tiene 0 descargas y 1 like en Hugging Face: es un artefacto reciente y sin validacion comunitaria amplia.
- La integracion solo esta documentada para SD WebUI Forge - Neo; otros entornos (ComfyUI, A1111) no estan soportados oficialmente.
- El modo de referencia de vision encoder de `ai-toolkit` queda desactivado por la ausencia de la torre ViT; img2img e inpaint funcionan, pero no hay entrada de imagen al encoder.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/MOSS-Qwen3.5-2B-TextEncoder
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive
- MOSS-Image Base (OpenMOSS-Team): https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
