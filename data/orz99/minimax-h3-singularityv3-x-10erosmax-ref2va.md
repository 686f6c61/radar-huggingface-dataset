# orz99/Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA

## Resumen

Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA es un merge de pesos publicado por el usuario orz99 sobre la familia MiniMax-H3, un modelo de generacion conjunta de video y audio (pipeline `ref2va`, combinacion de referencia y audio-video) desarrollado originalmente por MiniMaxAI. El modelo fusiona dos checkpoints no turbo: DataifyResearch/Minimax-h3_Singularity_V3 (33,1B en INT8 ConvRot, sin podar) y TenStrip/10Eros-Max (20,1B en BF16, podado), aplicando una receta propia denominada PRISM de interpolacion geodesica polar y denoising espectral.

El resultado se poda al formato canonico de ComfyUI de 20,1B con AdaLN de rango 8 y se distribuye en dos variantes: pesos BF16 con AdaLN en FP32 (37,54 GiB) e INT8 ConvRot para ComfyUI (19,61 GiB, 200 capas cuantizadas). Ademas, el repositorio incluye una variante con TurboFusion de 8 pasos ya horneada, pensada para generacion rapida en ComfyUI con 8 pasos, sampler Euler, video flow shift 12 y audio flow shift 3.

Es relevante para desarrolladores que trabajan con generacion de video y audio en ComfyUI porque combina las dinamicas de movimiento, estetica HDR y sincronizacion audiovisual del modelo A con la precision BF16 y el condicionamiento hibrido ref2va/fl2va del modelo B, todo en un formato listo para cargar con UNETLoader sin necesidad de aplicar LoRAs turbo adicionales en la variante TurboFusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion conjunta de video y audio (familia MiniMax-H3), formato ComfyUI con AdaLN de rango 8; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 20,1B (version podada); el modelo fuente A tenia 33,1B sin podar |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | BF16 (AdaLN en FP32) e INT8 ConvRot (group_size=256, escala simetrica por fila [-127, 127]) |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license (hereda de MiniMax-H3 Community License Agreement) |
| Formato de pesos | safetensors (compatible con ComfyUI UNETLoader) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado desde cero, sino de un merge de dos checkpoints existentes mediante la receta PRISM. La interpolacion combina pesos con un schedule de profundidad en curva S coseno: `alpha_early=0.48` en bloques 0-24 y `alpha_deep=0.42` en bloques 25-49, donde alpha pondera el modelo B. Los multiplicadores por componente son `attn × 0.9`, `mlp × 1.12`, y 0.45 para `adaln`, `token_refiner`, `io_heads` y `norms`.

El denoising espectral aplica un SVD aleatorizado (rango 64, 2 iteraciones, `tail_gamma=0.65`, ancla en el modelo B) para atenuar el ruido de redondeo isotropico INT8 procedente del modelo A, conservando el subespacio BF16 del modelo B. La interpolacion es geodesica polar (SLERP direccional por filas combinado con interpolacion de norma en espacio logaritmico y mediacion de conflictos de signo con `damp=0.15`). El plegado AdaLN se realiza en FP64 con error relativo de proyeccion de 0.000528; `adaln_t_table` y `adaln_proj.*` se almacenan en FP32. La cuantizacion INT8 ConvRot usa Hadamard de Kronecker regular con `group_size=256`, `mse_clip` con 64 pasos y similitud coseno media por capa de 0.999961 (error L2 relativo medio del 0.8804%).

La variante TurboFusion hornea el LoRA `lightx2v/Minimax-H3-Turbo-Fusion` (8 pasos) con `lora_strength=1.0` y `adaln_lora_strength=1.0`, emparejando 259 tensores objetivo (backbone + 51 parches AdaLN de rango 2688 plegados en FP64), con error L2 relativo medio del 0.8865% tras cuantizacion.

## Capacidades

- Generacion de video con audio sincronizado mediante condicionamiento `ref2va` (referencia + audio-video).
- Condicionamiento hibrido `ref2va`/`fl2va` procedente del modelo B (10Eros-Max).
- Generacion de movimiento y coreografia de combate con enfasis en dinamicas aportadas por el modelo A.
- Estetica visual con profundidad HDR y sincronizacion audiovisual.
- Generacion de anatomia, poses y movimiento generalizado.
- Integracion directa en ComfyUI mediante UNETLoader y Load Diffusion Model con el text encoder y el VAE de audio/video estandar de MiniMax-H3.
- Modo turbo opcional (variante TurboFusion) para inferencia en 8 pasos.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Prototipado rapido de clips audiovisuales en ComfyUI: el modelo carga directamente con UNETLoader y se empareja con el text encoder y el VAE estandar de MiniMax-H3, lo que permite generar video con audio sin configuraciones adicionales de LoRA.
- Generacion de contenido con personaje de referencia: el condicionamiento `ref2va` permite mantener coherencia de identidad a partir de una referencia, util para demos de personajes o avatares.
- Escenas de accion y coreografia: los pesos heredados de Singularity V3 aportan dinamicas de movimiento y coreografia de combate, adecuados para clips de accion o videojuegos.
- Produccion con requisitos de estetica HDR: el modelo incorpora la profundidad HDR y estetica visual del modelo A, util para fondos y escenas con rango dinamico amplio.
- Inferencia acelerada en produccion con la variante TurboFusion: con 8 pasos, sampler Euler y flow shifts recomendados (12 video, 3 audio), reduce drasticamente el coste de generacion para iteracion rapida o previsualizacion.
- Despliegue en entornos con VRAM limitada: la variante INT8 ConvRot (19,61 GiB) permite cargar el modelo en GPUs de 24 GB con cuantizacion, frente a los 37,54 GiB del BF16.
- Fine-tuning o investigacion sobre merges: la receta PRISM documentada sirve como base reproducible para experimentar con fusiones de checkpoints ref2va.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad del merge y de la cuantizacion (similitud coseno media por capa de 0.999961, error L2 relativo medio del 0.8804% en INT8 y 0.8865% en la variante TurboFusion, error relativo de proyeccion AdaLN de 0.000528), no resultados de calidad de generacion frente a modelos comparables.

## Requisitos de hardware

- VRAM estimada: alrededor de 20 GB para la variante INT8 ConvRot (19,61 GiB de pesos) y unos 38 GB para la variante BF16 (37,54 GiB), mas overrides de memoria para VAE, text encoder y buffers de atencion.
- GPU recomendadas: para BF16, A100 80 GB, H100 80 GB o RTX 6000 Ada; para INT8, RTX 4090 (24 GB) o RTX 3090 (24 GB) con margen limitado.
- No cabe en GPUs consumer de 16 GB ni inferiores en ninguna de las dos variantes distribuidas.
- Opciones de despliegue: ComfyUI (UNETLoader / Load Diffusion Model), emparejado con el text encoder y VAE de audio/video estandar de MiniMax-H3.
- Ajustes recomendados en ComfyUI para la variante TurboFusion: 8 pasos, sampler Euler, video flow shift 12, audio flow shift 3; no apilar LightX2V Turbo Fusion, Pika Flex ni Larry Turbo v4.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA (este) | 20,1B podado (33,1B sin podar en fuente A) | No disponible | minimax-h3-community-license | Hugging Face (orz99) |
| DataifyResearch/Minimax-h3_Singularity_V3 | 33,1B (INT8 ConvRot, sin podar) | No disponible | minimax-h3-community-license (hereda de MiniMax-H3) | Hugging Face |
| TenStrip/10Eros-Max | 20,1B (BF16, podado) | No disponible | minimax-h3-community-license (hereda de MiniMax-H3) | Hugging Face |
| MiniMaxAI/MiniMax-H3 (base) | No disponible en la informacion proporcionada | No disponible | MiniMax-H3 Community License Agreement | Hugging Face |

La comparativa se limita a los modelos fuente del merge y al modelo base de la familia; no hay datos de rendimiento comparativo publicados en la informacion disponible. Frente a Singularity V3, este modelo reduce el tamano de 33,1B a 20,1B al podar al formato ComfyUI y cuantizar a INT8, y anade la contribucion BF16 y el condicionamiento hibrido ref2va/fl2va de 10Eros-Max.

## Limitaciones y advertencias

- La licencia MiniMax-H3 Community License Agreement restringe el uso y la distribucion en la Union Europea, Reino Unido, Estados Unidos y Corea del Sur; consultar el texto upstream antes de cualquier uso comercial o despliegue en produccion.
- El modelo deriva de MiniMaxAI/MiniMax-H3, DataifyResearch/Minimax-h3_Singularity_V3 y TenStrip/10Eros-Max; la model card atribuye ademas personaje transferido de LTX 2.3, Wan 2.2 y Krea 2, por lo que deben respetarse las atribuciones y avisos correspondientes.
- Es un merge experimental publicado por un usuario individual (orz99) sin descargas ni likes registrados en el momento de la ficha; no hay validacion comunitaria de la calidad de generacion.
- La variante TurboFusion ya incorpora los LoRA turbo horneados; apilar LightX2V Turbo Fusion, Pika Flex o Larry Turbo v4 sobre ella degrada la generacion segun advierte el autor.
- La cuantizacion INT8 ConvRot introduce un error L2 relativo medio de en torno al 0,88-0,89%, aceptable pero no nulo frente a BF16.
- El modelo fuente A estaba cuantizado en INT8 antes del merge, por lo que el redondeo original se atenua espectralmente pero no se elimina.
- No se documentan idiomas soportados, sesgos conocidos, riesgo de alucinacion de video ni longitudes maximas de contexto o duracion de clip; no disponible.
- El repositorio ocupa 122,7 GB por contener cuatro variantes de pesos; la descarga completa puede no ser necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orz99/Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA
- Modelo fuente A: https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3
- Modelo fuente B: https://huggingface.co/TenStrip/10Eros-Max
- LoRA Turbo Fusion: https://huggingface.co/lightx2v/Minimax-H3-Turbo-Fusion
- Video de ejemplo: https://huggingface.co/OliviaRossi/Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA/resolve/main/sample.mp4
- Licencia upstream (MiniMax-H3 Community License Agreement): consultar el repositorio de MiniMaxAI/MiniMax-H3 en Hugging Face; URL exacta no disponible en la informacion proporcionada.
