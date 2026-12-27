# SUSSYEATING/BAGEL-7B-MoT-ConvRot

## Resumen

BAGEL-7B-MoT-ConvRot es un conjunto de checkpoints cuantizados en un solo archivo (`diffusion-single-file`) del modelo multimodal ByteDance-Seed/BAGEL-7B-MoT, publicados por el usuario SUSSYEATING. El modelo base es un Mixture-of-Transformers (MoT) de 7.000 millones de parametros que unifica comprension de imagen y texto con generacion de imagen, edicion de imagen y generacion intercalada texto-imagen, y ahora se distribuye en variantes INT8, INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`) cuantizadas mediante la tecnica ConvRot.

La cuantizacion se aplica unicamente a las capas lineales del backbone Mixture-of-Transformers, manteniendo en BF16 los codificadores de vision, los conectores, las normas y los embeddings. El resultado son checkpoints de 16,18 GB (INT8), 13,73 GB (INT6) y 10,47 GB (INT4) frente a los 29,21 GB del BF16 original, reducciones del 44,6 %, 53,0 % y 64,2 % respectivamente.

El interes practico esta en la reduccion de VRAM: la variante INT4 baja el pico de 30,30 GB a 11,47 GB en text-to-image y lo que permite ejecutar el modelo en GPUs consumer de gama alta dentro de ComfyUI mediante el nodo personalizado ComfyUI-BAGEL-ConvRot. El repositorio se ha actualizado el 26 de diciembre de 2026 y acumula 649 descargas con 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) multimodal; backbone transformer con capas lineales cuantizadas, codificadores de vision en BF16 |
| Parametros totales | 7.000 millones (modelo base BAGEL-7B-MoT) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 tensorwise, INT6 (`w6a8_int8`), INT4 asimetrico (`asym_w4a8_int8`) con ConvRot |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (misma que el modelo base) |
| Formato de pesos | safetensors de archivo unico para ComfyUI (int8_tensorwise, w6a8_int8, asym_w4a8_int8) |

Desglose de checkpoints:

| Variante | Archivo | Tamano | Reduccion vs 29,21 GB BF16 |
|---|---|---|---|
| INT8 ConvRot | `bagel-7b-mot-int8-convrot.safetensors` | 16,18 GB | -44,6 % |
| INT6 ConvRot | `bagel-7b-mot-int6-convrot.safetensors` | 13,73 GB | -53,0 % |
| INT4 ConvRot | `bagel-7b-mot-int4-convrot.safetensors` | 10,47 GB | -64,2 % |

## Arquitectura y entrenamiento

El modelo base BAGEL-7B-MoT emplea una arquitectura Mixture-of-Transformers (MoT) de 7.000 millones de parametros que combina un modelo de lenguaje y un generador de difusion en un unico backbone, con codificadores de vision separados que se mantienen en BF16. Esta ficha corresponde a una cuantizacion de ese backbone: las capas lineales se transforman con ConvRot (rotacion de pesos previa a la cuantizacion) para maximizar la precision numerica retenida en cada ancho de bit. Las normativas de cuantizacion son INT8 tensorwise, INT6 con pesos de 6 bits y activaciones de 8 bits (`w6a8_int8`) e INT4 asimetrico con activaciones de 8 bits (`asym_w4a8_int8`).

Los numeros de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO) no estan documentados en esta ficha: el entrenamiento original corresponde al modelo base de ByteDance Seed y esta informacion no se detalla aqui. La innovacion tecnica destacable es ConvRot aplicado al backbone MoT, que permite que la variante INT8 practicamente iguale la fidelidad del BF16 (coseno de 0,99687 en text-to-image) mientras reduce el tiempo de generacion de 36,60 s a 28,53 s en RTX PRO 6000 Blackwell 96 GB.

## Capacidades

- Generacion de texto a imagen (text-to-image) en resolucion 1024x1024.
- Edicion de imagen (image editing) con imagen de entrada.
- Comprension imagen-texto (image-text-to-text) y entrada/salida any-to-any.
- Generacion intercalada de texto e imagen.
- Razonamiento con cadena de pensamiento mediante etiquetas think, aplicable a la generacion (variante T2I think).
- Ejecucion en ComfyUI mediante el nodo personalizado ComfyUI-BAGEL-ConvRot, con soporte nativo de DynamicVRAM.
- Soporte de cuantizacion progresiva: INT8, INT6 e INT4 con calidad degradada controlada.
- Tool calling, function calling y capacidades de agente multi-paso: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Generacion de imagenes en local con GPUs consumer: la variante INT4 requiere un pico de 11,47 GB en text-to-image, lo que permite generar a 1024x1024 con 50 pasos en GPUs de gama alta con 12-16 GB de VRAM dentro de ComfyUI, sin recurrir a servicios en la nube.
- Edicion de imagenes fotograficas en pipelines de produccion: la variante INT6 conserva un coseno de 0,99584 y un PSNR de 32,46 dB frente al BF16 en edicion (caso edit_cabin_winter_s42) y reduce el pico a 15,76 GB, por lo que es adecuada para flujos de retoque por lotes donde se prioriza fidelidad sobre ahorro extremo de memoria.
- Prototipado de generacion guiada con razonamiento: la variante INT6 obtiene un coseno de 0,94435 en la variante think, lo que permite explorar cadenas de pensamiento antes de generar la imagen en aplicaciones de diseno asistido.
- Comprension y descripcion de imagenes: la ejecucion understand_cabin tarda 1,71 s en INT4 y 1,96 s en INT8, lo que la hace viable para clasificacion o etiquetado automatico de imagenes en un servicio de baja latencia.
- Demostraciones en entornos con memoria limitada: los checkpoints INT6 e INT4 caben en configuraciones de 16 GB con DynamicVRAM de ComfyUI, habilitando prototipos de cualquier-to-cualquier en portatiles o estaciones de trabajo modestas.
- Evaluacion comparativa de tecnicas de cuantizacion: los informes `bagel_int8.json`, `bagel_int6.json` y `bagel_int4.json` permiten reproducir metricas de fidelidad (coseno, SSIM, PSNR) frente al BF16 y comparar el impacto de cada ancho de bit en un caso concreto.

## Benchmarks y rendimiento

Mediciones publicadas en RTX PRO 6000 Blackwell 96 GB a 1024x1024, comparadas con el BF16 sin cuantizar (`bagel-7b-mot.safetensors`):

| Variante | Pico VRAM T2I / Edit | t2i_cabin_s42 (tiempo / cos / SSIM / PSNR) | t2i_watch_s1337 (tiempo / cos / SSIM / PSNR) | t2i_think_s42 (tiempo / cos / SSIM / PSNR) | edit_cabin_winter_s42 (tiempo / cos / SSIM / PSNR) | understand_cabin |
|---|---|---|---|---|---|---|
| BF16 baseline | 30,30 / 31,32 GB | 36,60 s / ref | 31,58 s / ref | 34,72 s / ref | 40,48 s / ref | 1,59 s |
| INT8 ConvRot | 17,17 / 18,19 GB | 28,53 s / 0,99687 / 0,96509 / 32,21 dB | 25,96 s / 0,99041 / 0,95838 / 26,71 dB | 29,93 s / 0,86022 / 0,65112 / 15,18 dB | 33,97 s / 0,99611 / 0,95728 / 32,38 dB | 1,96 s |
| INT6 ConvRot | 14,74 / 15,76 GB | 29,35 s / 0,99627 / 0,96011 / 31,38 dB | 27,20 s / 0,97862 / 0,91515 / 23,32 dB | 30,86 s / 0,94435 / 0,80724 / 19,53 dB | 35,56 s / 0,99584 / 0,95983 / 32,46 dB | 1,73 s |
| INT4 ConvRot | 11,47 / 12,48 GB | 28,71 s / 0,98822 / 0,92394 / 28,02 dB | 26,78 s / 0,95403 / 0,84440 / 20,30 dB | 35,53 s / 0,71399 / 0,56152 / 12,12 dB | 35,08 s / 0,99254 / 0,94893 / 28,92 dB | 1,71 s |

No se han publicado resultados de benchmarks de texto (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM pico en text-to-image: 17,17 GB (INT8), 14,74 GB (INT6), 11,47 GB (INT4); en edicion: 18,19 GB (INT8), 15,76 GB (INT6), 12,48 GB (INT4). El BF16 requiere 30,30 / 31,32 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (entorno de las mediciones publicadas); H100 80 GB y A100 80 GB para BF16 o despliegue con margen amplio; RTX 4090 24 GB suficiente para las tres variantes cuantizadas.
- GPUs consumer: las variantes INT8, INT6 e INT4 caben en RTX 4090 24 GB; INT4 e INT6 caben en GPUs de 16 GB con DynamicVRAM de ComfyUI; INT4 podria ajustarse en GPUs de 12 GB si el pico real de 11,47 GB se confirma con margen.
- Despliegue: ComfyUI >= v0.45.0 con el nodo personalizado ComfyUI-BAGEL-ConvRot, `comfy-kitchen` y kernels Triton; requiere GPU CUDA. Tambien necesita el VAE oficial de FLUX (`ae.safetensors`) en `ComfyUI/models/vae/`.
- Latencia y throughput: 28,53-29,35 s por imagen a 1024x1024 y 50 pasos en las tres variantes cuantizadas (INT8, INT6, INT4) frente a 36,60 s del BF16 en t2i_cabin_s42; 1,71-1,96 s en comprension frente a 1,59 s del BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pico VRAM (T2I) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAGEL-7B-MoT (BF16) | 7.000 M | no disponible | 30,30 GB | Apache 2.0 | Hugging Face |
| BAGEL-7B-MoT-ConvRot INT8 | 7.000 M (pesos int8) | no disponible | 17,17 GB | Apache 2.0 | Hugging Face |
| BAGEL-7B-MoT-ConvRot INT6 | 7.000 M (pesos int6) | no disponible | 14,74 GB | Apache 2.0 | Hugging Face |
| BAGEL-7B-MoT-ConvRot INT4 | 7.000 M (pesos int4) | no disponible | 11,47 GB | Apache 2.0 | Hugging Face |
| BAGEL-7B-MoT-Turbo (BF16) | 7.000 M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| BAGEL-7B-MoT-Turbo-ConvRot (INT8/6/4) | 7.000 M | no disponible | no disponible | Apache 2.0 | Hugging Face |

Alternativas de otros autores de la misma categoria: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo multimodal entrenado por ByteDance Seed, hereda los sesgos del modelo base.
- Riesgo de alucinacion: aplica el comportamiento del modelo base en generacion de texto e imagen; la cuantizacion anade ruido numerico que puede agravar artefactos en ediciones finas.
- Degradacion de calidad en variantes extremas: en INT4 el coseno de t2i_think_s42 cae a 0,71399 y el PSNR a 12,12 dB; en INT8 ese mismo caso ya baja a 0,86022 de coseno. La variante induce pensamiento es la mas sensible a la cuantizacion.
- Limitacion de contexto e idioma: no hay informacion sobre la ventana de contexto ni sobre idiomas soportados; no conviene asumir castellano de calidad sin validar.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; el archivo NOTICE detalla la atribucion al repositorio upstream ByteDance-Seed/BAGEL-7B-MoT.
- Dependencias de produccion: el modelo solo esta documentado para ComfyUI >= v0.45.0 con CUDA, `comfy-kitchen` y kernels Triton; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Requiere el VAE oficial de FLUX (`ae.safetensors`) en la carpeta de modelos; si falta, el nodo no carga.
- Repositorio con 649 descargas y 0 likes: soporte y mantenimiento no estan garantizados, y el autor es un publicador individual, no el laboratorio upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-ConvRot
- Modelo base: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Nodo ComfyUI: https://github.com/SUSSYEATING/ComfyUI-BAGEL-ConvRot
- ComfyUI Registry: https://registry.comfy.org/nodes/comfyui-bagel-convrot
- Variante Turbo BF16: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo
- Variante Turbo ConvRot: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot
