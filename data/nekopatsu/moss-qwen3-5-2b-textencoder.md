# NekoPatsu/MOSS-Qwen3.5-2B-TextEncoder

## Resumen

NekoPatsu/MOSS-Qwen3.5-2B-TextEncoder es un encoder de texto cuantizado y adaptado para servir como sustituto ligero del encoder Qwen3.5-9B en flujos de generacion de imagen con MOSS-Image. Lo publica el usuario NekoPatsu sobre el modelo base HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive, y su funcion es proyectar las representaciones de 2048 dimensiones del backbone de 2B al espacio de 4096 dimensiones que espera el pipeline de MOSS-Image (Base y SFT) mediante un puente residual denominado B2.

El paquete incluye un checkpoint INT8 de 2,117 GiB con 1,757 GiB de backbone Qwen3.5-2B en INT8 ConvRot-256 y un puente B2 embebido de 368 MiB, ademas de pesos de puente independientes y extensiones para SD WebUI Forge - Neo y ComfyUI (Beta). La motivacion practica es de memoria: reemplazar el TE de 9B (7,405 GiB en fichero) por uno de 2,117 GiB permite que MOSS-Image INT8, el TE y el VAE de Flux2 convivan simultaneamente en 12 GB de VRAM sin offloading entre TE y DiT.

Es relevante ahora porque los pipelines de difusion de ultima generacion dependen de encoders de texto grandes y el cuello de botella en GPUs de consumo es precisamente la VRAM del encoder. La propuesta reduce el tamano del TE unas 3,5 veces y la latencia de codificacion de prompts de 0,57 s a 0,192 s por prompt en una RTX 4070 de 12 GB, manteniendo una fidelidad media de coseno de 0,89775 frente a las representaciones del 9B en prompts no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen3.5-2B (capas de atencion completa e hibras) mas puente residual B2 de 8 taps con MLP SwiGLU 4x y Pre-RMSNorm |
| Parametros totales | 1,882B parametros puros de LLM en el backbone (BF16 de origen); no disponible el recuento del puente B2 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 por canal en embed_tokens y 150 capas lineales con ConvRot-256 (8,02 bits por peso); 36 proyecciones in_proj_a/b pequenas y normas en BF16 |
| Idiomas soportados | no disponible (los datos de calibracion incluyen prompts en ingles y chino, sin lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Qwen3.5-2B-Uncensored-MOSS-TE-int-quality.safetensors y moss_qwen35_2b_bridge_v3.safetensors) |

## Arquitectura y entrenamiento

El modelo combina dos piezas. Por un lado, el backbone Qwen3.5-2B cuantizado a INT8 con el esquema ConvRot-256: un INT8 por canal en embed_tokens, 150 capas lineales INT8 ConvRot-256 y 36 proyecciones in_proj_a/b pequenas junto con las normas en BF16, lo que da 1,757 GiB y una media de 8,02 bits por peso. Se eliminan lm_head, mtp y visual del modelo base para uso puro de texto a imagen. La fidelidad frente al BF16 original se mide en un conjunto Unseen-32 con una cosine media de 0,99953, minima de 0,99936 y error L2 relativo de 0,0308.

Por otro lado, el puente B2 resuelve el problema de proyectar 2048 dimensiones en 4096: una sola capa lineal alcanza un techo de rango del 50 %. El puente extrae 8 taps de espectro completo (embed_tokens, las salidas de las 6 capas de atencion completa L3, L7, L11, L15, L19 y L23, y la capa L21), lo que da 16.384 dimensiones, y las proyecta mediante un MLP residual SwiGLU 4x con Pre-RMSNorm. Se calibro despues de la cuantizacion sobre 7.691 prompts reales diversos (509.509 tokens) que incluyen fotorealismo, Midjourney, SDXL, anime, lengua china natural, tipografia de carteles y JSON. El puente es puramente token-wise, sin atencion bidireccional, y anade menos de 3 ms de sobrecoste. En el shootout sobre 32 prompts estrictamente no vistos, B2 obtiene cosine media de 0,89775 y minima de 0,83551, por delante de alternativas como la ridge ponderada de 8 taps (0,88827) o el transformer causal-RoPE de 3 capas (0,88995).

## Capacidades

- Codificacion de prompts de texto a representaciones de 4096 dimensiones compatibles con el espacio oculto de Qwen3.5-9B, para pipelines de MOSS-Image Base y SFT.
- Sustitucion directa (drop-in) del TE de 9B en flujos de txt2img, reduciendo el tamano de fichero 3,5 veces y la latencia de codificacion 3,0 veces.
- Proyeccion token-wise paralela con menos de 3 ms de sobrecoste, apta para inferencia de baja latencia.
- Integracion con SD WebUI Forge - Neo mediante la extension sd-forge-moss-qwen35-2b (seleccion del fichero en el desplegable VAE / Text Encoder).
- Integracion con ComfyUI (Beta) mediante los nodos MOSSQwen35_2BLoader y MOSSQwen35_2BBridge.
- Reutilizacion en pipelines descendentes que esperen estados ocultos de Qwen3.5-9B, segun el autor, incluso encadenados a modelos de video o audio como MiniMax-H3 en GPUs de 8 GB.
- No incluye torre visual ViT (eliminada deliberadamente para txt2img), por lo que el modo de referencia vision-encoder de ai-toolkit queda desactivado; img2img e Inpaint con VAE estandar funcionan con normalidad.
- No se declaran capacidades de tool calling, agentes, razonamiento multietapa ni modo pensamiento: el modelo se distribuye como encoder de texto para difusion, no como LLM generativo.

## Casos de uso

- Generacion de imagen en GPUs de 12 GB con MOSS-Image: al ocupar 2,17 GiB en carga (pico de 2,40 GiB), permite que el TE, el checkpoint MOSS-Image INT8 (5,16 GiB) y el VAE de Flux2 (0,16 GiB) sumen 9,50 GiB y convivan sin offloading entre TE y DiT.
- Compatibilidad hacia atras en workflows de ComfyUI ya existentes: los nodos Beta permiten cargar el TE de 2B y el puente B2 sin rehacer grafos que esperan estados ocultos de Qwen3.5-9B.
- Reduccion de latencia en granjas de inferencia: 0,192 s por prompt frente a 0,57 s del 9B, lo que multiplica el rendimiento en escenarios de generacion masiva de prompts o previsualizacion interactiva.
- Uso en GPUs de consumo de 8 GB: la reduccion de 5,29 GiB de VRAM respecto al TE de 9B permite encadenar este puente con modelos descendentes de video o audio en tarjetas modestas, segun la documentacion del autor.
- Iteracion rapida de prompts en estudios pequenos: la combinacion Forge-Neo mas MOSS-Image con ajustes recomendados (Euler, Simple, 32-50 pasos, CFG 3,5-4,5, Shift 5,0) sirve para ciclos de ajuste de estilo sin necesidad de hardware de datacenter.
- Experimentacion con texto en chino y tipografia de carteles: la calibracion del puente incluye prompts en chino natural y tipografia de poster, lo que favorece su uso en generacion de carteles y material grafico multilingue.
- Prototipado de pipelines que sustituyen un encoder de 9B por uno de 2B: el puente independiente moss_qwen35_2b_bridge_v3.safetensors (368 MiB) se puede enganchar a ficheros GGUF o BF16 de Qwen3.5-2B para evaluar la substitucion sin cuantizar el backbone.

## Benchmarks y rendimiento

Tabla comparativa de arquitecturas de puente sobre 32 prompts estrictamente no vistos (datos del autor):

| Arquitectura del puente | Taps | Prompts de entrenamiento | Tamano | Cosine media Unseen-32 | Cosine minima Unseen-32 | Media Showdown-4 | L2 relativo medio |
|---|---|---:|---:|---:|---:|---:|---:|
| A0 lineal simple (2048 a 4096) | 1 | 2,6k | 16 MB | 0,85437 | 0,77771 | 0,85215 | 0,5105 |
| A1 ridge multi-tap (8192 a 4096) | 4 | 2,6k | 64 MB | 0,87558 | 0,79298 | 0,87244 | 0,4729 |
| B1 4 taps + residual SwiGLU 2x | 4 | 2,6k | 136 MB | 0,88273 | 0,79707 | 0,87858 | 0,4579 |
| C1 4 taps + 2L atencion bidireccional | 4 | 2,6k | 178 MB | 0,87759 | 0,79419 | 0,87386 | 0,4684 |
| A2 ridge ponderada de 8 taps (16384 a 4096) | 8 | 7,7k | 128 MB | 0,88827 | 0,82801 | 0,88473 | 0,4487 |
| D1 8 taps + transformer causal-RoPE de 3 capas | 8 | 7,7k | 400 MB | 0,88995 | 0,83250 | 0,88644 | 0,4572 |
| B2 8 taps + residual SwiGLU 4x (publicado) | 8 | 7,7k | 368 MB | 0,89775 | 0,83551 | 0,89237 | 0,4373 |

Tabla de rentabilidad del backbone (Unseen-32, frente a BF16):

| Metrica | Valor |
|---|---|
| Cosine media | 0,99953 |
| Cosine minima | 0,99936 |
| Error L2 relativo | 0,0308 |
| Valores NaN | 0 |

Tabla de velocidad y VRAM en RTX 4070 de 12 GB con Forge-Neo:

| Metrica | Qwen3.5-9B int-quality | Qwen3.5-2B int-quality (B2) |
|---|---:|---:|
| Tamano de fichero | 7,405 GiB | 2,117 GiB (3,5x menor) |
| VRAM del TE cargado | 7,42 GiB | 2,17 GiB (pico 2,40 GiB) |
| Latencia de codificacion de prompt | 0,57 s/prompt | 0,192 s/prompt (3,0x mas rapido) |
| Coexistencia con MOSS INT8 (5,16 GiB) y VAE Flux2 (0,16 GiB) | Offloading TE-DiT | Los tres caben a la vez (pico 9,50 GiB en 12 GB) |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible: el modelo no se distribuye como LLM generativo, sino como encoder de representaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,17 GiB en carga y pico de 2,40 GiB para el TE de 2B; en fichero ocupa 2,117 GiB. El TE de 9B equivalente requiere 7,42 GiB. La diferencia de 5,29 GiB es la que permite ejecutar MOSS-Image INT8 (5,16 GiB) y VAE Flux2 (0,16 GiB) en paralelo.
- GPU recomendadas: RTX 4070 de 12 GB es la referencia medida por el autor. Con la cifra de pico de 9,50 GiB, un pipeline completo con MOSS-Image cabe en 12 GB y el autor afirma que tambien en 8 GB en determinados flujos encadenados.
- Compatibilidad con GPU de consumo: si, en tarjetas de 8 GB y 12 GB segun los datos del autor; el detalle de que configuraciones exactas caben en 8 GB no se especifica.
- Opciones de despliegue: SD WebUI Forge - Neo (extension sd-forge-moss-qwen35-2b), ComfyUI (Beta, nodos MOSSQwen35_2BLoader y MOSSQwen35_2BBridge). El puente independiente puede engancharse a ficheros Qwen3.5-2B en GGUF o BF16, lo que abre la via de llama.cpp y Ollama para el backbone. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: 0,192 s por prompt en RTX 4070 con Forge-Neo, frente a 0,57 s para el TE de 9B; sobrecoste del puente inferior a 3 ms. No se publica throughput en prompts por segundo para otros modelos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension de salida | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NekoPatsu/MOSS-Qwen3.5-2B-TextEncoder | 1,882B backbone + puente B2 | 4096 (proyectada desde 2048) | no disponible | Cosine media 0,89775 frente al TE de 9B; 0,192 s/prompt | Apache 2.0 | Hugging Face (0 descargas, 3 likes) |
| Qwen3.5-9B int-quality (referencia del pipeline) | no disponible en la informacion | 4096 | no disponible | 0,57 s/prompt; TE de 7,405 GiB | no disponible en la informacion | Usado como referencia por el autor |
| HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive (modelo base) | 1,882B | 2048 (espacio nativo) | no disponible | BF16 de origen; cuantizado a INT8 con cosine 0,99953 en este repo | Apache 2.0 | Hugging Face |
| Qwen3.5-2B nativo sin puente | no disponible en la informacion | 2048 | no disponible | No proyecta al espacio del 9B; requiere adaptacion del pipeline | no disponible en la informacion | no disponible |

## Limitaciones y advertencias

- El modelo no reproduce exactamente las representaciones del TE de 9B: la cosine media frente a ese espacio es de 0,89775 y la minima de 0,83551 en prompts no vistos, lo que implica diferencias perceptibles en la generacion de imagen respecto al pipeline original.
- Se distribuye como encoder de texto para difusion: no es utilizable como LLM generativo y carece de lm_head, capa mtp y torre visual ViT. Las capacidades de razonamiento, codigo o tool calling no estan disponibles.
- El modelo base emplea la denominacion "Uncensored" y un ajuste "Aggressive": no se publica informacion sobre filtrado de seguridad ni sobre sesgos, por lo que el comportamiento frente a contenido sensible no esta documentado.
- La cuantizacion INT8 ConvRot-256 es un esquema particular; el uso fuera de las integraciones soportadas (Forge-Neo y ComfyUI Beta) puede requerir implementar el deconvolutor ConvRot, o bien usar el puente independiente de 368 MiB con un backbone Qwen3.5-2B en BF16 o GGUF.
- Las extensiones para ComfyUI estan marcadas como Beta y la integracion en Forge-Neo es un script de extension; no hay garantia declarada de estabilidad en versiones futuras de ambos frontends.
- La lista de idiomas soportados no esta publicada: la calibracion cubre ingles y chino, pero no hay declaracion de cobertura linguistica formal.
- La longitud de contexto del encoder no se documenta, lo que limita la planificacion de prompts largos en produccion.
- El repositorio tiene 0 descargas y 3 likes en el momento de la ficha, y la model card esta parcialmente truncada en la seccion de instalacion de ComfyUI, lo que dificulta verificar el flujo completo de esa integracion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es una modificacion de Qwen3.5-2B sin documentar en la informacion disponible las condiciones intermedias del ajuste "Uncensored"; conviene verificar la trazabilidad de la licencia del upstream antes de un despliegue comercial.
- El autor recomienda ajustes concretos de muestreo (Euler, Simple, 32-50 pasos, CFG 3,5-4,5, Shift 5,0); desviarse de ellos puede degradar la calidad de forma no prevista.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/NekoPatsu/MOSS-Qwen3.5-2B-TextEncoder)
- [Modelo base: HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive](https://huggingface.co/HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive)
- [MOSS-Image Base (OpenMOSS-Team)](https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base)
- [README en chino del repositorio](https://huggingface.co/NekoPatsu/MOSS-Qwen3.5-2B-TextEncoder/blob/main/README_zh.md)
- Papel y blog del autor: no disponibles en la informacion proporcionada.
