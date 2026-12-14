# SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot

## Resumen

BAGEL-7B-MoT-Turbo-ConvRot es una coleccion de checkpoints cuantizados en un unico archivo (single-file) del modelo multimodal BAGEL-7B-MoT-Turbo, publicada por el usuario SUSSYEATING. El modelo subyacente es una variante "Turbo" derivada de ByteDance-Seed/BAGEL-7B-MoT, un modelo any-to-any que combina generacion de imagen, edicion de imagen y comprension visual en una sola red. Esta version aplica cuantizacion ConvRot a las capas lineales del backbone Mixture-of-Transformers, manteniendo codificadores de vision, conectores, normalizaciones y embeddings en BF16.

El objetivo de esta publicacion es hacer viable la inferencia del modelo en GPUs de consumo de 12 a 24 GB de VRAM, reduciendo el peso de 29,21 GB (BF16) hasta 10,47 GB en la variante INT4. Se ofrecen tres niveles: INT8, INT6 (w6a8_int8) e INT4 (asym_w4a8_int8), todos empaquetados como safetensors de un solo archivo para su uso con ComfyUI mediante el nodo personalizado ComfyUI-BAGEL.

La relevancia actual radica en que permite ejecutar un modelo multimodal de 7B con modo de razonamiento (etiquetas think), generacion en 8 pasos Euler y edicion de imagen con CFG=1.0 en hardware asequible, con perdida de fidelidad visual moderada en INT8/INT6 y mas acusada en INT4. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) multimodal, any-to-any |
| Parametros totales | 7B (segun denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (int8_tensorwise), INT6 (w6a8_int8), INT4 (asym_w4a8_int8); ConvRot en lineales del backbone, BF16 en vision/connectors/norms/embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

El modelo base es BAGEL-7B-MoT, una arquitectura Mixture-of-Transformers que unifica generacion y comprension multimodal en un unico backbone transformer. La variante Turbo reduce el numero de pasos de difusion necesarios a 8 pasos Euler (num_timesteps=9), con timestep_shift=3.0 y CFG=1.0, lo que acelera drasticamente la inferencia frente a la version Base de 50 pasos. Incluye un modo de razonamiento previo al denoising en el que el modelo genera un plan de aproximadamente 90 a 140 palabras (etiquetas think) antes de producir la imagen.

La innovacion de esta publicacion es la cuantizacion ConvRot aplicada a las capas lineales del backbone, manteniendo en BF16 los codificadores de vision, conectores, normalizaciones y embeddings. Esto preserva la calidad en las partes mas sensibles del modelo mientras reduce el peso del backbone. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card no lo detalla.

## Capacidades

- Generacion de texto a imagen (text-to-image) con 8 pasos Euler y CFG=1.0.
- Edicion de imagen (image-to-image) con cfg_img_scale=1.0.
- Comprension de imagen (image understanding), con descripciones precisas.
- Modo de razonamiento previo al denoising mediante etiquetas think, que genera un plan textual de 90 a 140 palabras.
- Pipeline any-to-any: combinacion de texto e imagen como entrada y salida.
- Integracion nativa con ComfyUI mediante el nodo ComfyUI-BAGEL y soporte DynamicVRAM.
- Ejecucion en GPUs de 12 a 24 GB gracias a las tres variantes de cuantizacion.

## Casos de uso

- Generacion de imagenes en estaciones de trabajo con GPU de consumo: la variante INT4 (10,47 GB) permite generar imagenes de 1024x1024 en GPUs de 12 GB de VRAM con un pico de 11,41 GB en text-to-image.
- Edicion de imagenes fotograficas: con cfg_img_scale=1.0 y 8 pasos, la variante INT8 alcanza 38,48 dB de PSNR frente al BF16 en la comparacion de edicion, adecuada para retoques que requieran alta fidelidad.
- Previsualizacion rapida en pipelines creativos: con num_timesteps entre 6 y 7 se obtienen vistas previas rapidas antes de un render final de mayor calidad.
- Descripcion automatica de imagenes (image captioning): la comprension de imagen funciona con coincidencia palabra por palabra en INT8 e INT6 y descripcion precisa en INT4, util para indexado de archivos multimedia.
- Prototipado de flujos any-to-any en ComfyUI: el nodo personalizado y el soporte DynamicVRAM permiten encadenar generacion, edicion y comprension en un mismo grafo sin salir de ComfyUI.
- Investigacion sobre cuantizacion post-entrenamiento: los informes de metricas adjuntos (PSNR, SSIM, similitud coseno) permiten estudiar el impacto de INT8, INT6 e INT4 en un modelo multimodal con modo de razonamiento.
- Generacion con planificacion textual: el modo think resulta util para escenas complejas donde se necesita que el modelo planifique la composicion (por ejemplo, "robot rojo regando girasoles") antes de denoising.

## Benchmarks y rendimiento

Metricas de fidelidad de imagen frente a BF16 Turbo (1024x1024, num_timesteps=9, timestep_shift=3.0, CFG=1.0, RTX PRO 6000 Blackwell 96 GB):

| Variante | T2I Cabin (PSNR / SSIM / Cos) | T2I Watch (PSNR / SSIM / Cos) | Image Edit (PSNR / SSIM / Cos) | T2I + think (Cos / SSIM) |
|---|---|---|---|---|
| BF16 Turbo | referencia | referencia | referencia | referencia |
| INT8 ConvRot | 32,05 dB / 0,9653 / 0,9967 | 32,48 dB / 0,9858 / 0,9984 | 38,48 dB / 0,9930 / 0,9996 | 0,7653 / 0,6405 |
| INT6 ConvRot | 32,22 dB / 0,9677 / 0,9974 | 30,98 dB / 0,9806 / 0,9974 | 35,62 dB / 0,9912 / 0,9990 | 0,7056 / 0,6016 |
| INT4 ConvRot | 23,53 dB / 0,8389 / 0,9708 | 25,89 dB / 0,9486 / 0,9892 | 28,18 dB / 0,9728 / 0,9943 | 0,8012 / 0,6741 |

Metricas de velocidad, VRAM y comprension:

| Variante | Tiempo de carga | T2I Watch | Image Edit | VRAM pico (T2I / Edit) | Comprension de imagen |
|---|---|---|---|---|---|
| BF16 Turbo | 16,38 s | 3,98 s | 3,09 s | 30,25 / 31,26 GB | 1,53 s (referencia) |
| INT8 ConvRot | 9,41 s | 3,35 s | 2,69 s | 17,12 / 18,13 GB | 1,74 s, coincidencia palabra por palabra |
| INT6 ConvRot | 8,22 s | 3,50 s | 2,80 s | 14,69 / 15,70 GB | 1,63 s, coincidencia palabra por palabra |
| INT4 ConvRot | 6,51 s | 3,47 s | 2,76 s | 11,41 / 12,42 GB | 1,86 s, descripcion precisa |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: INT8 entre 17,12 y 18,13 GB; INT6 entre 14,69 y 15,70 GB; INT4 entre 11,41 y 12,42 GB (segun tarea de text-to-image o edicion).
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB para las mediciones publicadas; en consumo, GPUs con 12 a 24 GB de VRAM son el objetivo declarado por el autor.
- Cabe en GPU de consumo: si, en INT4 con 12 GB o mas, e INT8/INT6 con 16 a 24 GB.
- Opciones de despliegue: ComfyUI (>= v0.45.0) con el nodo ComfyUI-BAGEL y kernels CUDA comfy-kitchen; requiere el VAE oficial de FLUX (ae.safetensors).
- Latencia y throughput: en RTX PRO 6000 Blackwell, text-to-image en 3,35 a 3,50 s e image edit en 2,69 a 2,80 s para las variantes cuantizadas; carga en 6,51 a 9,41 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAGEL-7B-MoT-Turbo-ConvRot (este) | 7B | no disponible | safetensors (INT8/INT6/INT4) | Apache 2.0 | Hugging Face, ComfyUI |
| SUSSYEATING/BAGEL-7B-MoT-Turbo | 7B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| SUSSYEATING/BAGEL-7B-MoT-ConvRot | 7B | no disponible | cuantizado (Base, 50 pasos) | Apache 2.0 | Hugging Face |
| ByteDance-Seed/BAGEL-7B-MoT | 7B | no disponible | safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos multimodales de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La variante INT4 degrada notablemente la fidelidad visual: PSNR de 23,53 dB en T2I Cabin frente a 32,05 dB de INT8, con SSIM de 0,8389.
- En modo think, la fidelidad baja en todas las variantes (similitud coseno entre 0,70 y 0,80), ya que pequenos cambios de redaccion del plan alteran la colocacion de objetos.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni riesgo de alucinacion en la model card.
- La licencia Apache 2.0 permite uso comercial, pero se debe consultar el archivo NOTICE para la atribucion a ByteDance-Seed/BAGEL-7B-MoT.
- Requiere ComfyUI >= v0.45.0 y una GPU CUDA con kernels comfy-kitchen; no funciona en CPU ni en entornos sin esas dependencias.
- Es un artefacto de cuantizacion de un modelo de terceros; la calidad final depende del modelo base Turbo y de sus propias limitaciones, no detalladas aqui.
- El repositorio tiene 40,4 GB y solo 152 descargas, con 0 likes: es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot
- Modelo base Turbo (BF16): https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo
- Variante cuantizada del Base (50 pasos): https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-ConvRot
- Modelo original de ByteDance-Seed: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
