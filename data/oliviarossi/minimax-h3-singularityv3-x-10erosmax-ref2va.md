# OliviaRossi/Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA

## Resumen

Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA es un modelo de generacion conjunta de video y audio (pipeline `ref2va`, referencia a video con audio) obtenido mediante un merge espectral de dos checkpoints de la familia MiniMax-H3. Lo publica el usuario OliviaRossi en Hugging Face y combina el modelo DataifyResearch/Minimax-h3_Singularity_V3 (33.1B en INT8 ConvRot, sin podar) con TenStrip/10Eros-Max (20.1B en BF16, podado), ambos en la variante `ref2va` no turbo.

El resultado se poda al formato canonico de ComfyUI de 20.1B con rango 8 en AdaLN y se distribuye en dos variantes: BF16 (37.54 GiB) e INT8 ConvRot (19.61 GiB, 200 capas cuantizadas). El merge emplea una receta propia denominada PRISM, que combina denoising espectral por SVD aleatorizado, interpolacion polar-geodesica con SLERP direccional por filas e interpolacion de normas en espacio logaritmico, y plegado de AdaLN en FP64.

Su relevancia practica radica en que ofrece un checkpoint listo para cargar en ComfyUI con `UNETLoader` junto al text encoder y el VAE de audio/video estandar de MiniMax-H3, sin LoRA turbo incorporado, y con pesos tanto en BF16 como en INT8 para reducir requisitos de memoria. La licencia heredada (MiniMax-H3 Community License) restringe el uso y la distribucion en la UE, Reino Unido, EE. UU. y Corea del Sur.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; checkpoint de difusion MiniMax-H3 con AdaLN (rango 8) y token refiner, formato canonico ComfyUI de 20.1B |
| Parametros totales | 20.1B tras poda (los modelos fuente eran 33.1B sin podar y 20.1B podado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (con AdaLN en FP32) e INT8 ConvRot (Kronecker Hadamard, `group_size=256`, escala simetrica por fila `[-127, 127]`, `mode=mse_clip`, `clip_steps=64`) |
| Idiomas soportados | No disponible |
| Licencia | MiniMax-H3 Community License (etiquetada como `other`); restringe uso y distribucion en UE, Reino Unido, EE. UU. y Corea del Sur |
| Formato de pesos | safetensors (BF16: 37.54 GiB; INT8 ConvRot: 19.61 GiB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base MiniMax-H3 (tipo de bloque, atencion, mecanismo de condicionamiento temporal mas alla de AdaLN) ni sobre los datos de entrenamiento, numero de tokens o si hubo RLHF/DPO. Lo que si documenta la model card es el proceso de fusion: un merge PRISM de dos checkpoints `ref2va` no turbo.

La receta PRISM aplica un schedule de profundidad en curva S coseno con `alpha_early=0.48` (bloques 0-24) y `alpha_deep=0.42` (bloques 25-49), donde alpha es el peso del modelo B (10Eros-Max). Los multiplicadores por componente son `attn x 0.9`, `mlp x 1.12`, `adaln=0.45`, `token_refiner=0.45`, `io_heads=0.45` y `norms=0.45`. El denoising espectral usa SVD aleatorizado (`rank=64`, `niter=2`, `tail_gamma=0.65`, `anchor=model_b`) para atenuar el ruido de redondeo isotropico INT8 del modelo A manteniendo el subespacio BF16 del modelo B. La interpolacion polar-geodesica combina SLERP direccional por filas con interpolacion de normas en espacio logaritmico y mediacion de conflictos de signo (`damp=0.15`). El plegado de AdaLN se calcula en FP64 con `projection_rel_f_err=0.0005279255382868653`, almacenando `adaln_t_table` y `adaln_proj.*` en FP32 y eliminando `time_embedder.*` y metadatos `config` obsoletos. La cuantizacion INT8 ConvRot reporta una similitud coseno media por capa de 0.999961 y un error L2 relativo medio del 0.8804%.

## Capacidades

- Generacion de video condicionada por referencia (`ref2va`, reference-to-video-with-audio).
- Generacion conjunta de audio y video con sincronizacion audio/video, segun la contribucion declarada del modelo A.
- Condicionamiento hibrido `ref2va`/`fl2va` heredado del modelo B.
- Dinamica de movimiento, estetica visual, profundidad HDR y coreografia de combate (atribuidos al modelo A en la model card).
- Anatomia, poses y movimiento generalizados (atribuidos al modelo B).
- Integracion con ComfyUI mediante `UNETLoader` / Load Diffusion Model, emparejado con el text encoder `ref2va` estandar y el VAE de audio/video de MiniMax-H3.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Generacion de video a partir de imagenes o clips de referencia en ComfyUI: el checkpoint se carga directamente con `UNETLoader` y el pipeline `ref2va` estandar, sin necesidad de aplicar LoRA turbo, lo que simplifica flujos de trabajo de referencia a video con audio.
- Produccion de clips con audio sincronizado: al heredar la sincronizacion audio/AV del modelo A, es adecuado para generar escenas donde el audio debe acompanar a la accion visual (dialogo, efectos, musica).
- Prototipado de secuencias de accion y coreografia: la contribucion declarada de dinamica de movimiento y coreografia de combate lo orienta a escenas de accion con movimiento complejo.
- Flujos de postproduccion y edicion asistida: el condicionamiento hibrido `ref2va`/`fl2va` permite partir de referencias visuales existentes para generar variaciones manteniendo coherencia de anatomia y pose.
- Despliegue con restricciones de VRAM: la variante INT8 ConvRot de 19.61 GiB reduce el consumo de memoria frente a la BF16 de 37.54 GiB, facilitando su ejecucion en GPUs de gama alta con menos memoria.
- Experimentacion en investigacion de merges de modelos: la receta PRISM documentada (SVD espectral, SLERP polar-geodesico, plegado AdaLN) sirve como referencia reproducible para estudiar tecnicas de fusion de checkpoints de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la calidad de la cuantizacion INT8 ConvRot: similitud coseno media por capa de 0.999961 y error L2 relativo medio del 0.8804%, ademas de un error relativo de proyeccion del plegado AdaLN de 0.0005279255382868653.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, los pesos ocupan 37.54 GiB en BF16 y 19.61 GiB en INT8 ConvRot, a lo que hay que sumar el text encoder `ref2va`, el VAE de audio/video y las activaciones de inferencia.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, la variante INT8 (19.61 GiB) es la opcion practica para GPUs con 24 GB o mas; la BF16 (37.54 GiB) requiere GPUs de 48 GB o mas.
- Cabe en GPU consumer: la variante INT8 es la candidata para GPUs consumer de 24 GB (por ejemplo, RTX 4090), condicionada por el overhead del text encoder y el VAE; la BF16 no cabe en GPUs consumer de 24 GB.
- Opciones de despliegue: ComfyUI con `UNETLoader` / Load Diffusion Model; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI no aplican a este tipo de modelo de difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA | 20.1B (podado) | No disponible | Sin benchmarks publicados | MiniMax-H3 Community License | Hugging Face (770 descargas, 15 likes) |
| DataifyResearch/Minimax-h3_Singularity_V3 | 33.1B (sin podar, INT8 ConvRot) | No disponible | Sin benchmarks publicados | No disponible en la informacion | Hugging Face |
| TenStrip/10Eros-Max | 20.1B (podado, BF16) | No disponible | Sin benchmarks publicados | No disponible en la informacion | Hugging Face |

Los dos modelos fuente son los unicos comparables documentados; no se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Restriccion geografica de licencia: la MiniMax-H3 Community License restringe el uso y la distribucion en la UE, Reino Unido, EE. UU. y Corea del Sur; debe consultarse la licencia upstream antes de cualquier uso.
- Al ser un merge de dos checkpoints con multiplicadores por componente y denoising espectral, el comportamiento resultante no esta validado con benchmarks publicados; el rendimiento real frente a los modelos fuente es desconocido.
- La variante INT8 ConvRot introduce un error L2 relativo medio del 0.8804% respecto a los pesos de referencia, lo que puede afectar a la fidelidad en escenas de alta complejidad.
- No se documentan sesgos conocidos ni tasas de alucinacion, pero al tratarse de un modelo generativo de video y audio existen riesgos de artefactos visuales, incoherencias temporales y desincronizacion audio/video.
- No hay informacion sobre idiomas soportados ni sobre el comportamiento del text encoder asociado.
- El modelo no incluye LoRA turbo; requiere pasos base estandar o aplicar un LoRA LightX2V/turbo por separado, lo que afecta a los tiempos de generacion.
- Los creditos de atribucion indican que 10Eros-Max incluye personajes transferidos de LTX 2.3, Wan 2.2 y Krea 2, lo que puede implicar obligaciones adicionales de atribucion.
- El repo ocupa 61.4 GB en total, por lo que la descarga y el almacenamiento requieren planificacion.

## Enlaces

- Hugging Face: https://huggingface.co/OliviaRossi/Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA
- Modelo base A: https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3
- Modelo base B: https://huggingface.co/TenStrip/10Eros-Max
- Modelo upstream: MiniMaxAI/MiniMax-H3 (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
