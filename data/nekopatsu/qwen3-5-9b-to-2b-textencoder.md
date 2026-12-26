# NekoPatsu/Qwen3.5-9B-to-2B-TextEncoder

## Resumen

Qwen3.5-9B-to-2B-TextEncoder es un text encoder derivado de Qwen3.5-2B (base `HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive`) publicado por el usuario NekoPatsu. Su funcion es sustituir al text encoder nativo de 9B en pipelines de generacion de imagen MOSS-Image: proyecta las representaciones de 2048 dimensiones del backbone de 2B al espacio de 4096 dimensiones que espera el DiT de 9B mediante un puente residual denominado B2 (8-Tap Full-Spectrum + 4xSwiGLU Residual Bridge).

El objetivo es reducir el consumo de VRAM y latencia del text encoder. Segun la model card, el archivo combinado ocupa 2.117 GiB (frente a 7.405 GiB del encoder de 9B en INT8), lo que permite cargar MOSS-Image INT8, el text encoder de 2B y el VAE de Flux2 de forma simultanea en GPU de 12 GB. La cuantizacion del backbone es INT8 "ConvRot-256" por canales, con una fidelidad declarada frente a BF16 de `mean_cos = 0.99953`.

Es relevante para quienes despliegan pipelines de difusion con text encoders Qwen de 9B en hardware consumer (12 GB o 8 GB), ya que la ficha del autor reporta una latencia de 0.192 s/prompt frente a 0.57 s/prompt del 9B, y el puente B2 se calibra post-cuantizacion sobre 7,691 prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-2B) + puente residual 8-Tap con MLP SwiGLU (proyeccion 16384 -> 4096) |
| Parametros totales | Backbone: 1.882B parametros LLM (segun model card); puente: no disponible en parametros, 368 MiB en pesos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Backbone INT8 per-channel ConvRot-256 + 36 capas BF16 (8.02 bpw); puente B2 en BF16 (368 MiB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (archivo principal de 2.117 GiB); archivo de puente independiente safetensors (368 MiB) |

## Arquitectura y entrenamiento

El backbone es un modelo Qwen3.5-2B de 1.882B parametros, con vocabulario de 248,320 tokens identico al del Qwen3.5-9B, al que se le eliminan `lm_head`, `mtp` y `visual` para uso como text encoder puro en txt2img. La cuantizacion se aplica sobre `embed_tokens` (INT8 por canal) y 150 capas lineales (INT8 ConvRot-256), dejando 36 capas de normas y `in_proj_a/b` en BF16, con un coste efectivo de 8.02 bits por peso y 1.757 GiB. La fidelidad declarada frente a BF16 medido sobre 32 prompts no vistos es de `mean_cos = 0.99953`, `min_cos = 0.99936` y `rel_L2 = 0.0308`.

El puente B2 extrae 8 "taps" full-spectrum (`embed_tokens`, las salidas de las 6 capas de atencion completa L3, L7, L11, L15, L19, L23 y la capa L21, concatenando 16,384 dimensiones) y los proyecta a 4096 dimensiones mediante un MLP residual SwiGLU 4x con Pre-RMSNorm. Se calibro post-cuantizacion sobre 7,691 prompts reales (509,509 tokens: fotorrealismo, Midjourney, SDXL, anime, chino natural, tipografia de cartel, JSON). El criterio de seleccion fueron 32 prompts estrictamente no vistos: `mean_cos = 0.89775`, `min_cos = 0.83551`, `rel_L2 = 0.4373`. El autoinforme indica que el puente es token-wise y anade menos de 3 ms de overhead.

## Capacidades

- Generacion de representaciones de texto en el espacio de 4096 dimensiones de Qwen3.5-9B para alimentar el DiT de MOSS-Image (Base y SFT).
- Compatible como sustituto drop-in del text encoder de Qwen3.5-9B en pipelines que esperen sus hidden states (se cita, por ejemplo, el encadenado hacia video o audio como MiniMax-H3).
- Cuantizacion INT8 por canales con ConvRot-256 sobre el backbone para reducir huella en VRAM.
- Puente residual 8-Tap independiente en safetensors que puede acoplarse a ficheros Qwen3.5-2B GGUF o BF16 planos.
- Integraciones disponibles en SD WebUI Forge - Neo (extension sin cambios en el core) y ComfyUI (nodos `MOSSQwen35_2BLoader` y `MOSSQwen35_2BBridge`, version Beta).
- No incluye torre de vision ViT: la model card indica que se omite deliberadamente para uso txt2img, y que el modo vision-encoder de `ai-toolkit` queda desactivado. `img2img` e `Inpaint` siguen funcionando via VAE.
- Capacidades linguisticas declaradas: no disponibles (no se enumeran idiomas; la calibracion del puente incluye prompts en chino e ingles).
- Razonamiento explicito, tool calling, function calling y multi-step agentic: no disponibles.

## Casos de uso

- Generacion de imagen txt2img en GPU de 12 GB: sustituir el text encoder de 9B (7.405 GiB) por el combinado de 2B (2.117 GiB) permite mantener cargados de forma simultanea el text encoder (2.17 GiB, pico 2.40 GiB), MOSS-Image INT8 (5.16 GiB) y el VAE de Flux2 (0.16 GiB) con un pico de 9.50 GiB, sin offloading entre text encoder y DiT.
- Flujos en Forge - Neo: instalar la extension `SDUI-Forge-Neo-MOSS-Qwen3.5-2B.zip` y seleccionar `Qwen3.5-2B-Uncensored-MOSS-TE-int-quality.safetensors` en el desplegable VAE / Text Encoder; latencia reportada de 0.192 s/prompt con Euler, Simple, 32-50 pasos, CFG 3.5-4.5 y Shift 5.0.
- Nodos de ComfyUI: usar `MOSSQwen35_2BLoader` para cargar el encoder y `MOSSQwen35_2BBridge` para acoplar el puente a ficheros Qwen3.5-2B GGUF/BF16 en grafos personalizados.
- Experimentacion con hardware de 8 GB: la model card situa al modelo como opcion para encadenar pipelines de video o audio con text encoder de 2B, dado que la reduccion de VRAM libera entorno a 5.29 GiB.
- Comparacion de calidad de encoders: el puente se distribuye por separado (368 MiB) para investigar alineacion de hidden states entre modelos de tamaños distintos sin recargar el backbone de 9B.
- Reproduccion de resultados: las tablas de calibracion (Unseen-32 y Showdown-4) permiten verificar la alineacion medida con prompts fijos y distintos tipos de prompt.

## Benchmarks y rendimiento

Resultados internos autoinformados por el autor en la model card. No proceden de suites publicas externas.

Puente (32 prompts no vistos):

| Arquitectura del puente | Taps | Prompts de entrenamiento | Tamano | Unseen-32 Mean Cos | Unseen-32 Min Cos | Showdown-4 Mean | Mean Rel L2 |
|---|---|---|---|---|---|---|---|
| A0 Lineal unica (2048 -> 4096) | 1 | 2.6k | 16 MB | 0.85437 | 0.77771 | 0.85215 | 0.5105 |
| A1 Multi-Tap Ridge (8192 -> 4096) | 4 | 2.6k | 64 MB | 0.87558 | 0.79298 | 0.87244 | 0.4729 |
| B1 4-Tap + 2xSwiGLU Residual | 4 | 2.6k | 136 MB | 0.88273 | 0.79707 | 0.87858 | 0.4579 |
| C1 4-Tap + 2L BiDir Attention | 4 | 2.6k | 178 MB | 0.87759 | 0.79419 | 0.87386 | 0.4684 |
| A2 8-Tap Weighted Ridge (16384 -> 4096) | 8 | 7.7k | 128 MB | 0.88827 | 0.82801 | 0.88473 | 0.4487 |
| D1 8-Tap + 3L Causal-RoPE Transformer | 8 | 7.7k | 400 MB | 0.88995 | 0.83250 | 0.88644 | 0.4572 |
| B2 8-Tap + 4xSwiGLU Residual (distribuido) | 8 | 7.7k | 368 MB | 0.89775 | 0.83551 | 0.89237 | 0.4373 |

Velocidad y VRAM en RTX 4070 12 GB, Forge-Neo:

| Metrica | Qwen3.5-9B int-quality | Qwen3.5-2B int-quality (B2) |
|---|---|---|
| Tamano del fichero | 7.405 GiB | 2.117 GiB (3.5x menor) |
| VRAM cargada | 7.42 GiB | 2.17 GiB (pico 2.40 GiB) |
| Latencia de encodeo de prompt | 0.57 s/prompt | 0.192 s/prompt (3.0x mas rapido) |
| Co-residencia con MOSS INT8 (5.16 GiB) + Flux2 VAE (0.16 GiB) | Offloading TE y DiT | Los tres encajan (pico 9.50 GiB en 12 GB) |

Fidelidad del backbone cuantizado vs BF16 (Unseen-32): `mean_cos = 0.99953`, `min_cos = 0.99936`, `rel_L2 = 0.0308`, `n_nan = 0`.

No se han publicado resultados MMLU, HumanEval, GSM8K ni similares; este artefacto es un text encoder, no un modelo generativo de texto.

## Requisitos de hardware

- VRAM aproximada: 2.17 GiB cargado (pico 2.40 GiB) con el fichero INT8+B2; 2.117 GiB en disco. El puente independiente suma 368 MiB si se usa por separado.
- GPU recomendadas: la medicion del autor se realizo en RTX 4070 12 GB. La model card menciona tambien casos en GPU de 8 GB.
- Cabe en GPU consumer: si, en tarjetas de 8 GB y 12 GB cuando el resto del pipeline (MOSS-Image INT8 + VAE de Flux2) se mantiene en el mismo dispositivo; pico de 9.50 GiB con el conjunto completo.
- Opciones de despliegue: SD WebUI Forge - Neo (extension), ComfyUI (nodos Beta), y acople del puente a backbones Qwen3.5-2B GGUF/BF16. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0.192 s/prompt (0.57 s en el 9B de referencia); overhead del puente inferior a 3 ms. No se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NekoPatsu/Qwen3.5-9B-to-2B-TextEncoder (este) | 1.882B en backbone + puente de 368 MiB | no disponible | Unseen-32 Mean Cos 0.89775; 0.192 s/prompt | apache-2.0 | Hugging Face, extensiones Forge - Neo y ComfyUI |
| HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive | 1.882B | no disponible | no disponible | no disponible en la informacion aportada | Hugging Face |
| Qwen3.5-9B int-quality (text encoder de referencia) | 9B | no disponible | 0.57 s/prompt; 7.405 GiB en INT8 | no disponible en la informacion aportada | Uso en el mismo pipeline MOSS-Image |
| Alternativas publicas equivalentes de puente 9B -> 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El puente B2 es una aproximacion: la similitud coseno media en prompts no vistos es 0.89775 y la minima 0.83551, con `rel_L2 = 0.4373`. No es una equivalencia exacta con las hidden states del Qwen3.5-9B original, por lo que la salida de imagen puede diferir respecto a usar el encoder de 9B.
- Las cifras de calidad y velocidad son autoinformadas por el autor en la model card y no se han validado en suites externas.
- El backbone de partida es una variante "Uncensored" de terceros (HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive); su origen, datos de entrenamiento y filtros de seguridad no se detallan. Existe riesgo de generar contenido inapropiado en prompts sin moderacion.
- La torre de vision ViT se elimina deliberadamente: no hay capacidades visuales. Img2img e Inpaint dependen del VAE, no del text encoder.
- Los nodos de ComfyUI se publican en version Beta, y la extension de Forge - Neo esta marcada como sin cambios en el core; ambas pueden requerir revision de compatibilidad con versiones futuras.
- No se informan idiomas soportados ni longitud de contexto en la ficha, lo que limita evaluar el uso multilingue fuera de los tipos de prompt usados en la calibracion (ingles, chino, JSON, tipografia).
- La licencia del repositorio es apache-2.0, pero la del modelo base `HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive` no se especifica en la informacion aportada; conviene verificarla antes de uso comercial.
- El modelo tiene 0 descargas y 3 likes en el momento de la consulta; soporte de la comunidad y mantenimiento son limitados.
- No se documenta comportamiento con tool calling, function calling ni agentes; no debe asumirse ninguno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NekoPatsu/Qwen3.5-9B-to-2B-TextEncoder
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive
- Modelo objetivo (MOSS-Image): https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- README en chino referenciado en la model card: https://huggingface.co/NekoPatsu/Qwen3.5-9B-to-2B-TextEncoder/blob/main/README_zh.md
- Otros enlaces relevantes: no disponibles
