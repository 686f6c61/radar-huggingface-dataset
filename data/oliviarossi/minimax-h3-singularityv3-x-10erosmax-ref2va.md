# OliviaRossi/Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA

## Resumen

Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA es un modelo de generacion de video y audio condicionado por referencia (ref2va) obtenido mediante la fusion de dos checkpoints no-turbo de MiniMax-H3. Lo publica el usuario OliviaRossi en Hugging Face y combina DataifyResearch/Minimax-h3_Singularity_V3 (33,1B parametros en INT8, sin podar) con TenStrip/10Eros-Max (20,1B en BF16, ya podado). El resultado se poda a la arquitectura canonica de ComfyUI de 20,1B con AdaLN de rango 8 y se distribuye en dos variantes de pesos: BF16 con AdaLN en FP32 e INT8 ConvRot para ComfyUI, ademas de una version con TurboFusion de 8 pasos ya horneada.

La relevancia del modelo radica en su receta de fusion PRISM: una interpolacion polar-geodesica con denoising espectral (SVD aleatorizado de rango 64) que atenua el ruido de redondeo INT8 del modelo A mientras conserva el subespacio BF16 y los deltas estructurales del modelo B. El objetivo es combinar la dinamica de movimiento, estetica visual, profundidad HDR, coreografia de combate y sincronizacion audio-video de Singularity V3 con la anatomia y poses generalizadas, el condicionamiento hibrido ref2va/fl2va y la precision BF16 de 10Eros-Max.

El modelo esta pensado para su uso en ComfyUI con el text encoder y el VAE de audio/video estandar de MiniMax-H3. La licencia heredada, MiniMax-H3 Community License Agreement, restringe el uso y la distribucion en la UE, Reino Unido, Estados Unidos y Corea del Sur, lo que condiciona seriamente su adopcion en produccion en esos mercados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniMax-H3 ref2va (difusion video+audio condicionada por referencia), podada a formato ComfyUI canonico con AdaLN de rango 8 |
| Parametros totales | 20,1B (podado); el modelo A de origen tenia 33,1B sin podar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (AdaLN en FP32) e INT8 ConvRot (200 capas, group_size=256, escala simetrica por fila [-127, 127]) |
| Idiomas soportados | no disponibles |
| Licencia | minimax-h3-community-license (hereda MiniMax-H3 Community License Agreement) |
| Formato de pesos | safetensors (BF16 e INT8 ConvRot) |

## Arquitectura y entrenamiento

El modelo es una fusion de pesos (merge) de dos checkpoints de la familia MiniMax-H3 en su variante ref2va, orientada a generacion conjunta de video y audio condicionada por una referencia visual. La arquitectura subyacente es la de MiniMax-H3, un modelo de difusion para video y audio con bloques de atencion y MLP, AdaLN con proyecciones de tiempo y un token refiner. El checkpoint resultante se poda a 20,1B parametros en el formato canonico de ComfyUI con AdaLN de rango 8, y se almacena con la tabla AdaLN y las proyecciones en FP32 (sin time_embedder ni metadatos de config obsoletos).

La receta de fusion, denominada PRISM, aplica un schedule de profundidad en curva S coseno con alpha_early=0,48 en los bloques 0-24 y alpha_deep=0,42 en los bloques 25-49 (alpha es el peso del modelo B). Los multiplicadores por componente son attn x0,9, mlp x1,12, adaln=0,45, token_refiner=0,45, io_heads=0,45 y norms=0,45. El denoising espectral usa SVD aleatorizado con rango 64, niter=2, tail_gamma=0,65 y ancla en el modelo B, para atenuar el ruido isotropico de redondeo INT8 procedente del modelo A. La interpolacion polar-geodesica combina SLERP direccional por filas con interpolacion de norma en espacio logaritmico y mediacion de conflictos de signo (damp=0,15). El plegado de AdaLN se calcula en FP64 con un error relativo de proyeccion de 0,000528. La cuantizacion INT8 ConvRot emplea Hadamard de Kronecker regular con group_size=256 y escalado simetrico por fila con mse_clip y 64 pasos de clip; la similitud coseno media por capa es 0,999961 y el error L2 relativo medio del 0,8804%.

La variante TurboFusion 8-Step hornea el LoRA lightx2v/Minimax-H3-Turbo-Fusion (minimax_h3_ref2v_turbo_fusion_8step_v1.0_comfyui.safetensors) con lora_strength=1,0 y adaln_lora_strength=1,0 sobre 259 tensores objetivo (backbone mas 51 parches AdaLN de rango 2688 plegados en FP64 sobre adaln_t_table). No se dispone de datos sobre el entrenamiento original de MiniMax-H3 (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de video condicionada por referencia (ref2va) con salida de audio sincronizada.
- Condicionamiento hibrido ref2va/fl2va heredado del modelo B (10Eros-Max).
- Dinamica de movimiento, estetica visual, profundidad HDR, coreografia de combate y sincronizacion audio/video aportadas por Singularity V3.
- Anatomia y poses generalizadas aportadas por 10Eros-Max, con atribucion de personajes transferidos desde LTX 2.3, Wan 2.2 y Krea 2.
- Modo turbo de 8 pasos mediante TurboFusion horneado (Euler, video flow shift 12, audio flow shift 3).
- Compatibilidad con ComfyUI mediante UNETLoader / Load Diffusion Model, emparejado con el text encoder ref2va y el VAE de audio/video de MiniMax-H3.
- No se documentan capacidades de razonamiento, codigo, matematicas, tool calling ni agentes; el modelo es exclusivamente generativo audiovisual.

## Casos de uso

- Generacion de clips de video con audio sincronizado en ComfyUI: el modelo produce video y audio conjuntamente a partir de una referencia visual, usando el VAE de audio/video de MiniMax-H3 y el text encoder ref2va.
- Prototipado rapido de escenas con TurboFusion de 8 pasos: la variante horneada permite generar en 8 pasos con Euler y flow shifts 12/3, reduciendo el coste de iteracion en pipelines de previsualizacion.
- Creacion de contenido con coreografia de combate y movimiento dinamico: la contribucion de Singularity V3 esta orientada a dinamica de movimiento y coreografia, adecuada para escenas de accion.
- Transferencia de personajes y poses: la contribucion de 10Eros-Max aporta anatomia y poses generalizadas y condicionamiento hibrido ref2va/fl2va, util para mantener consistencia de personaje entre tomas.
- Postproduccion y doblaje visual con sincronizacion labial y de audio: la capacidad audio-video del modelo permite generar audio alineado con el video en una sola pasada.
- Despliegue en entornos de investigacion con GPU de 24 GB: la variante INT8 ConvRot de 19,61 GiB cabe en tarjetas consumer de gama alta, lo que facilita la experimentacion local en ComfyUI.
- Integracion en pipelines de generacion por lotes: los safetensors de 19,61 GiB (INT8) y 37,54 GiB (BF16) se cargan directamente con UNETLoader, lo que simplifica la automatizacion en ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos de calidad son los de la propia cuantizacion INT8 ConvRot: similitud coseno media por capa de 0,999961 y error L2 relativo medio del 0,8804% en la variante base, y 0,999961 / 0,8865% en la variante TurboFusion 8-Step. El plegado de AdaLN en FP64 reporta un error relativo de proyeccion de 0,0005279255382868653.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante INT8 ConvRot pesa 19,61 GiB y la BF16 37,54 GiB; a esos pesos hay que sumar el text encoder ref2va y el VAE de audio/video de MiniMax-H3, no incluidos en el repo (122,7 GB totales del repositorio, que incluye todas las variantes y el sample.mp4).
- GPU recomendadas: para BF16 se necesitan tarjetas con 48 GB o mas (A100 80GB, H100, L40S 48GB); para INT8 ConvRot, tarjetas de 24 GB o mas (RTX 4090, RTX 3090, A6000).
- Cabe en GPU consumer: si, la variante INT8 ConvRot de 19,61 GiB cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) siempre que el text encoder y el VAE se gestionen con offload o se carguen en secuencia.
- Opciones de despliegue: ComfyUI con UNETLoader / Load Diffusion Model es el unico flujo documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de video).
- Latencia y throughput estimados: no disponibles. La variante TurboFusion 8-Step reduce el numero de pasos a 8 (Euler, video flow shift 12, audio flow shift 3), pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA | 20,1B (podado; origen 33,1B) | no disponible | sin benchmarks publicados; coseno INT8 0,999961 | MiniMax-H3 Community License (restringe UE, UK, US, Corea del Sur) | Hugging Face, 69.026 descargas, 107 likes |
| DataifyResearch/Minimax-h3_Singularity_V3 | 33,1B sin podar (INT8 ConvRot) | no disponible | no disponible | MiniMax-H3 Community License | Hugging Face (modelo base A) |
| TenStrip/10Eros-Max | 20,1B (BF16, podado) | no disponible | no disponible | MiniMax-H3 Community License | Hugging Face (modelo base B) |
| MiniMaxAI/MiniMax-H3 | no disponible | no disponible | no disponible | MiniMax-H3 Community License | Hugging Face (modelo upstream) |

No se dispone de datos de benchmarks ni de especificaciones de contexto de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Restriccion de licencia critica: la MiniMax-H3 Community License Agreement restringe el uso y la distribucion en la Union Europea, Reino Unido, Estados Unidos y Corea del Sur. Antes de cualquier uso en produccion en esos mercados hay que consultar la licencia upstream.
- Riesgo de alucinacion y artefactos visuales: al ser un modelo de difusion de video y audio, puede generar artefactos, incoherencias temporales y desalineacion audio-video; no se han publicado evaluaciones cuantitativas de calidad.
- La variante TurboFusion 8-Step ya tiene horneados los LoRAs de LightX2V, Pika y Larry; no se deben apilar LightX2V Turbo Fusion, Pika Flex ni Larry Turbo v4 encima.
- El modelo no esta entrenado para tareas de texto, razonamiento, codigo ni tool calling; no debe usarse como LLM.
- Los datos de entrenamiento originales de MiniMax-H3 (tokens, composicion del dataset, RLHF/DPO) no estan disponibles, lo que limita la evaluacion de sesgos.
- El repositorio ocupa 122,7 GB e incluye varias variantes de pesos; hay que seleccionar el safetensors concreto (BF16 o INT8 ConvRot, base o TurboFusion) segun la VRAM disponible.
- Los modelos base incluyen atribucion de personajes transferidos desde LTX 2.3, Wan 2.2 y Krea 2; hay que respetar los terminos de atribucion y NOTICE del upstream.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue en prompts de texto.
- La fecha de creacion del repositorio (2026-12-19) y la actualizacion (2026-12-20) indican un modelo muy reciente, con poca validacion comunitaria mas alla de las 69.026 descargas y 107 likes.

## Enlaces

- Hugging Face: https://huggingface.co/OliviaRossi/Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA
- Modelo base A: https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3
- Modelo base B: https://huggingface.co/TenStrip/10Eros-Max
- LoRA TurboFusion: https://huggingface.co/lightx2v/Minimax-H3-Turbo-Fusion
- Modelo upstream: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Video de muestra: https://huggingface.co/OliviaRossi/Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA/resolve/main/sample.mp4
