# SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot

## Resumen

BAGEL-7B-MoT-Turbo-ConvRot es una familia de checkpoints cuantizados en un solo archivo (single-file) del modelo multimodal BAGEL-7B-MoT-Turbo, publicada por el usuario SUSSYEATING. Se trata de un modelo any-to-any basado en Mixture-of-Transformers (MoT) de aproximadamente 7.000 millones de parametros que combina comprension de imagen y texto con generacion y edicion de imagenes, orientado a un regimen de inferencia rapido de 8 pasos con `CFG = 1.0`.

La contribucion principal de esta publicacion es la cuantizacion mediante ConvRot de las capas lineales del backbone MoT en tres niveles: INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`), manteniendo en BF16 los codificadores de vision, conectores, normas y embeddings. Los archivos pesan 16,18 GB, 13,73 GB y 10,47 GB frente a los 29,21 GB del BF16 original, lo que reduce el pico de VRAM hasta 11,41 GB en el caso INT4 y permite ejecutar generacion y edicion a 1024x1024 en GPUs de 12 a 24 GB.

Es relevante ahora porque acerca un modelo multimodal de generacion y edicion de imagenes con modo de razonamiento (etiquetas think) a hardware de consumo, mediante un nodo personalizado de ComfyUI (ComfyUI-BAGEL-ConvRot) y kernels CUDA de `comfy-kitchen`, con requisito de ComfyUI >= v0.45.0. El repositorio tiene 40,4 GB, 201 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) multimodal any-to-any, con backbone de difusion para generacion de imagen y componentes de comprension imagen-texto; etiqueta `diffusion-single-file` |
| Parametros totales | ~7B (segun la denominacion BAGEL-7B; no se detalla el desglose en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`), todos con ConvRot; capas de vision, conectores, normas y embeddings en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en archivo unico (single-file), cargable mediante libreria `diffusion-single-file` y el nodo ComfyUI-BAGEL-ConvRot |

Tamano de cada checkpoint:

| Nivel | Archivo | Tamano | Reduccion vs BF16 (29,21 GB) | Pico VRAM (T2I / Edit) | Formato |
|---|---|---|---|---|---|
| INT8 ConvRot | `bagel-7b-mot-turbo-int8-convrot.safetensors` | 16,18 GB | -44,6% | 17,12 / 18,13 GB | `int8_tensorwise` |
| INT6 ConvRot | `bagel-7b-mot-turbo-int6-convrot.safetensors` | 13,73 GB | -53,0% | 14,69 / 15,70 GB | `w6a8_int8` |
| INT4 ConvRot | `bagel-7b-mot-turbo-int4-convrot.safetensors` | 10,47 GB | -64,2% | 11,41 / 12,42 GB | `asym_w4a8_int8` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mixture-of-Transformers de la familia BAGEL, un diseno multimodal que procesa conjuntamente texto e imagen con un backbone de difusion para la parte generativa. La variante Turbo del modelo base opera con un regimen de muestreo reducido: `num_timesteps = 9` (8 pasos Euler), `CFG = 1.0` y `timestep_shift = 3.0`, lo que elimina la guia por classifier-free y reduce el coste de inferencia frente a los 50 pasos de la version Base citada en el repositorio.

La novedad tecnica de esta publicacion es el metodo ConvRot, aplicado a las capas lineales del backbone MoT. Los codificadores de vision, conectores, capas de normalizacion y embeddings se mantienen en BF16 para preservar la fidelidad de la representacion visual, mientras que las lineales pesadas se cuantizan en tres esquemas distintos: INT8 tensorwise, W6A8 con activaciones INT8 e INT4 asimetrico W4A8 con activaciones INT8. El autor no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo etapas de RLHF o DPO en esta model card; toda la informacion detallada corresponde al proceso de cuantizacion y evaluacion.

## Capacidades

- Generacion de texto a imagen (text-to-image) a 1024x1024 en modo Turbo de 8 pasos con `CFG = 1.0`.
- Generacion con razonamiento previo: el modelo redacta un plan de aproximadamente 90-140 palabras con etiquetas think antes del proceso de denoising.
- Edicion de imagenes (image editing), incluida la transformacion de escenas completas, por ejemplo de cabana a la hora dorada a cabana en crepusculo invernal nevado.
- Traduccion de imagen a imagen (image-to-image).
- Comprension imagen-texto (image-text-to-text): descripcion de imagenes y respuesta a preguntas sobre ellas.
- Flujo any-to-any al combinar las capacidades anteriores.
- Ejecucion integrada en ComfyUI mediante nodo personalizado, con soporte nativo de DynamicVRAM.
- Rendimiento de comprension: 1,74 s (INT8), 1,63 s (INT6) y 1,86 s (INT4) en la tarea `understand_cabin`, frente a 1,53 s en BF16.
- No se documenta soporte de tool calling ni de uso como agente multi-paso.

## Casos de uso

- Edicion de imagen en produccion con presupuesto de VRAM limitado: con el checkpoint INT4 el pico en edicion es de 12,42 GB, por lo que puede ejecutarse en tarjetas de 16 GB o 24 GB manteniendo 1024x1024 y 8 pasos, adecuado para pipelines de retoque o variacion de fotografias de producto.
- Generacion de ilustraciones en estaciones de trabajo de consumo: el checkpoint INT8 cubre el rango de 18-24 GB con una fidelidad frente a BF16 de 32,05 dB de PSNR y 0,9653 de SSIM en el caso de cabana alpina, lo que permite generar material para prototipado visual sin GPU de centro de datos.
- Prototipado rapido en ComfyUI: la integracion mediante ComfyUI-BAGEL-ConvRot y DynamicVRAM permite cargar el modelo en 6,51 s (INT4) o 9,41 s (INT8) y obtener imagenes en torno a 3,4 s por generacion a 1024x1024, muy util para iteracion de prompts.
- Descripcion automatica de imagenes y moderacion asistida: el modelo genera descripciones precisas; en INT8 e INT6 la salida coincide palabra por palabra con la de BF16 en la prueba `understand_cabin`, lo que lo hace util para etiquetado de catalogos y generacion de alt text.
- Transformacion de escenas de interior y exterior: la prueba documentada de cabana en hora dorada a crepusculo invernal muestra que el modelo conserva la geometria y la composicion al cambiar iluminacion y estacion, aplicable a estudios de arquitectura y escenografia virtual.
- Generacion con planificacion previa: las etiquetas think permiten que el modelo planifique la composicion antes de denoising, util para escenas con multiples objetos y relaciones espaciales, como un robot regando girasoles.
- Despliegue en equipos con 12 GB de VRAM: el archivo INT4 de 10,47 GB con pico de 11,41 GB en text-to-image es la opcion habilitada para tarjetas de 12 GB, a costa de una caida apreciable de fidelidad (23,53 dB de PSNR y 0,8389 de SSIM en el caso de cabana).

## Benchmarks y rendimiento

Las mediciones se realizaron en una RTX PRO 6000 Blackwell de 96 GB a 1024x1024, con `num_timesteps = 9` (8 pasos Euler), `timestep_shift = 3.0` y `CFG = 1.0`, tomando BF16 Turbo como referencia.

Fidelidad de imagen frente a BF16 Turbo:

| Nivel | T2I Cabin (PSNR / SSIM / Sim. coseno) | T2I Watch (PSNR / SSIM / Sim. coseno) | Edicion de imagen (PSNR / SSIM / Sim. coseno) | T2I con think (Sim. coseno / SSIM) |
|---|---|---|---|---|
| BF16 Turbo | referencia | referencia | referencia | referencia |
| INT8 ConvRot | 32,05 dB / 0,9653 / 0,9967 | 32,48 dB / 0,9858 / 0,9984 | 38,48 dB / 0,9930 / 0,9996 | 0,7653 / 0,6405 |
| INT6 ConvRot | 32,22 dB / 0,9677 / 0,9974 | 30,98 dB / 0,9806 / 0,9974 | 35,62 dB / 0,9912 / 0,9990 | 0,7056 / 0,6016 |
| INT4 ConvRot | 23,53 dB / 0,8389 / 0,9708 | 25,89 dB / 0,9486 / 0,9892 | 28,18 dB / 0,9728 / 0,9943 | 0,8012 / 0,6741 |

En el modo T2I con etiquetas think, el autor advierte de que ligeros cambios de redaccion en el plan de razonamiento alteran la colocacion de objetos, aunque se mantienen el significado de la escena y la nitidez.

Velocidad, VRAM y comprension:

| Nivel | Tiempo de carga | T2I Watch | Edicion de imagen | Pico VRAM (T2I / Edit) | Comprension (`understand_cabin`) |
|---|---|---|---|---|---|
| BF16 Turbo | 16,38 s | 3,98 s | 3,09 s | 30,25 / 31,26 GB | 1,53 s (referencia) |
| INT8 ConvRot | 9,41 s | 3,35 s | 2,69 s | 17,12 / 18,13 GB | 1,74 s (coincidencia exacta) |
| INT6 ConvRot | 8,22 s | 3,50 s | 2,80 s | 14,69 / 15,70 GB | 1,63 s (coincidencia exacta) |
| INT4 ConvRot | 6,51 s | 3,47 s | 2,76 s | 11,41 / 12,42 GB | 1,86 s (descripcion precisa) |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K, GenEval, etc.) en la informacion disponible; las cifras anteriores son comparativas internas frente al propio modelo BF16.

## Requisitos de hardware

- VRAM estimada: 11,41 GB de pico en text-to-image y 12,42 GB en edicion para INT4; 14,69 / 15,70 GB para INT6; 17,12 / 18,13 GB para INT8; 30,25 / 31,26 GB para el BF16 de referencia.
- GPU del fabricante empleada en la evaluacion: RTX PRO 6000 Blackwell de 96 GB. El autor indica que la familia esta pensada para GPUs de 12 a 24 GB, sin listar modelos concretos de consumo.
- Cabe en GPU de consumo de 12 GB con el checkpoint INT4 (pico 11,41-12,42 GB, muy cerca del limite en edicion); con 16 GB caben INT6 y, en text-to-image, INT8 (18,13 GB de pico queda fuera de 16 GB en edicion); con 24 GB cabe INT8 en ambos modos.
- Despliegue: exclusivamente via ComfyUI con el nodo ComfyUI-BAGEL-ConvRot, ComfyUI >= v0.45.0 y kernels CUDA de `comfy-kitchen`. No se documentan rutas para vLLM, llama.cpp, Ollama o TGI.
- VAE necesario: el VAE oficial de FLUX (`ae.safetensors`) en `ComfyUI/models/vae/`.
- Latencia: carga de 6,51 s (INT4), 8,22 s (INT6) y 9,41 s (INT8); generacion de 3,35-3,50 s por imagen a 1024x1024; edicion de 2,69-2,80 s; comprension de 1,63-1,86 s.
- Requisito adicional: GPU NVIDIA con soporte CUDA para `comfy-kitchen`; no se menciona compatibilidad con ROCm, Metal ni CPU.

## Comparativa con modelos similares

Dado que la informacion proporcionada solo cubre la propia familia BAGEL de SUSSYEATING y no hay datos de modelos de terceros comparables, la comparativa se limita a los tres niveles de cuantizacion y al BF16 de referencia.

| Modelo | Parametros | Tamano en disco | Pico VRAM (T2I / Edit) | Licencia | Fidelidad vs BF16 (Cabin PSNR / SSIM) |
|---|---|---|---|---|---|
| BAGEL-7B-MoT-Turbo (BF16) | ~7B | 29,21 GB | 30,25 / 31,26 GB | Apache 2.0 (heredada) | referencia |
| BAGEL-7B-MoT-Turbo-ConvRot INT8 | ~7B | 16,18 GB | 17,12 / 18,13 GB | Apache 2.0 | 32,05 dB / 0,9653 |
| BAGEL-7B-MoT-Turbo-ConvRot INT6 | ~7B | 13,73 GB | 14,69 / 15,70 GB | Apache 2.0 | 32,22 dB / 0,9677 |
| BAGEL-7B-MoT-Turbo-ConvRot INT4 | ~7B | 10,47 GB | 11,41 / 12,42 GB | Apache 2.0 | 23,53 dB / 0,8389 |

Tambien existe en el repositorio del autor la variante BAGEL-7B-MoT-ConvRot, que cuantiza el modelo Base de 50 pasos en lugar de Turbo; no se aportan metricas de esa variante en esta model card. Modelos comparables de terceros (por ejemplo, otros modelos any-to-any de ~7B): no disponible.

## Limitaciones y advertencias

- Los resultados de calidad son mediciones internas frente al BF16 del propio autor, no benchmarks estandar; faltan cifras de MMLU, HumanEval, GSM8K o evaluaciones de generacion como GenEval o TIFA.
- La cuantizacion INT4 degrada notablemente la fidelidad en text-to-image: 23,53 dB de PSNR y 0,8389 de SSIM en el caso de cabana alpina, muy por debajo de INT6 e INT8. Debe evitarse en flujos donde se exija maxima fidelidad.
- En el modo con etiquetas think, la similitud coseno y el SSIM frente a BF16 bajan a entre 0,70 y 0,80 de similitud coseno y entre 0,60 y 0,67 de SSIM, por cambios de redaccion del plan que alteran la colocacion de objetos. El determinismo es menor en este modo.
- El pico de VRAM en edicion del formato INT4 (12,42 GB) supera los 12 GB nominales de algunas GPU, por lo que en tarjetas de 12 GB puede producirse falta de memoria segun el entorno y el uso de DynamicVRAM.
- Dependencia estricta de ComfyUI >= v0.45.0, del nodo ComfyUI-BAGEL-ConvRot y de kernels CUDA de `comfy-kitchen`; no hay soporte documentado para otros servidores de inferencia ni para CPU.
- Es necesario descargar el VAE de FLUX (`ae.safetensors`) por separado; su ausencia impide la carga.
- Idiomas soportados y posibles sesgos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion en comprension de imagen: no documentado, pero el INT4 ofrece descripciones precisas en lugar de coincidencia exacta con BF16 en la prueba `understand_cabin`, lo que sugiere menor fidelidad semantica.
- El repo es una publicacion de tercero (usuario SUSSYEATING) sobre el modelo BAGEL; la licencia Apache 2.0 puede no cubrir necesariamente las obligaciones del modelo base original, no detalladas aqui. Conviene verificar la licencia del modelo base antes de uso comercial.
- Estado del repositorio: 0 likes y 201 descargas, con fecha de creacion 2026-11-20, lo que indica una publicacion reciente y de adopcion limitada; no se documenta soporte ni mantenimiento prolongado.

## Enlaces

- Repositorio del modelo: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot
- Modelo base BF16 Turbo: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo
- Variante cuantizada del Base: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-ConvRot
- Nodo de ComfyUI: https://github.com/SUSSYEATING/ComfyUI-BAGEL-ConvRot
- Registro en ComfyUI Registry: https://registry.comfy.org/nodes/comfyui-bagel-convrot
- Informes de metricas citados en la model card (rutas relativas del repo): `./metrics/bagel_turbo_bf16.json`, `./metrics/bagel_turbo_int8.json`, `./metrics/bagel_turbo_int6.json`, `./metrics/bagel_turbo_int4.json`
- Comparativas visuales citadas en la model card (rutas relativas del repo): `./comparisons/t2i_cabin_s42_4way.png`, `./comparisons/t2i_watch_s1337_4way.png`, `./comparisons/t2i_think_s42_4way.png`, `./comparisons/edit_cabin_winter_s102_4way.png`
- Paper: no disponible
- Demo publica: no disponible
