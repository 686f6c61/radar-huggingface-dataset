# SUSSYEATING/BAGEL-7B-MoT-ConvRot

## Resumen

BAGEL-7B-MoT-ConvRot es una familia de checkpoints cuantizados en un solo archivo de **BAGEL-7B-MoT**, el modelo multimodal *any-to-any* de ByteDance-Seed construido sobre una arquitectura Mixture-of-Transformers (MoT) de aproximadamente 7.000 millones de parametros. Esta version, publicada por SUSSYEATING, aplica cuantizacion ConvRot a las capas lineales del backbone mientras mantiene en BF16 los codificadores de vision, conectores, normalizaciones y embeddings. El resultado son tres variantes empaquetadas en ficheros `.safetensors` listos para usar en ComfyUI: INT8, INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`).

El modelo original resuelve la generacion y comprension multimodal unificada: texto a imagen, edicion de imagenes, comprension imagen-texto y generacion intercalada (texto e imagen en una misma secuencia), con un modo de razonamiento opcional mediante etiquetas think. La aportacion de esta publicacion es reducir los 29,21 GB del checkpoint BF16 hasta 10,47 GB en la variante INT4 (-64,2%), lo que baja el pico de VRAM de 30,30 GB a 11,47 GB en text-to-image y permite ejecutar el modelo en GPUs de consumo alto con cuantizacion agresiva.

Es relevante ahora porque, a fecha de enero de 2027, facilita el despliegue local de un modelo multimodal de 7.000 millones de parametros con edicion de imagen integrada en flujos ComfyUI, algo que en BF16 exige memoria de gama profesional. La carga se realiza a traves del nodo personalizado `ComfyUI-BAGEL-ConvRot`, que requiere ComfyUI >= v0.45.0 y kernels Triton.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT), multimodal any-to-any, con codificadores de vision y VAE FLUX externo |
| Parametros totales | ~7.000 millones (modelo base BAGEL-7B-MoT) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); vision encoders, conectores, normas y embeddings en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file, `diffusion-single-file`), compatibles con ComfyUI DynamicVRAM |

Tamanos de los checkpoints frente al BF16 de 29,21 GB:

| Variante | Fichero | Tamano | Reduccion | Esquema |
|---|---|---|---|---|
| INT8 ConvRot | `bagel-7b-mot-int8-convrot.safetensors` | 16,18 GB | -44,6 % | `int8_tensorwise` |
| INT6 ConvRot | `bagel-7b-mot-int6-convrot.safetensors` | 13,73 GB | -53,0 % | `w6a8_int8` |
| INT4 ConvRot | `bagel-7b-mot-int4-convrot.safetensors` | 10,47 GB | -64,2 % | `asym_w4a8_int8` |

## Arquitectura y entrenamiento

El modelo base BAGEL-7B-MoT emplea una arquitectura Mixture-of-Transformers, un diseno que separa expertos o subredes para distintas modalidades (texto e imagen) dentro de un backbone transformer comun. La cuantizacion de esta version solo afecta a las capas lineales del backbone MoT; los codificadores de vision, los conectores entre modalidades, las capas de normalizacion y los embeddings permanecen en BF16, lo que preserva la calidad de representacion visual y reduce la degradacion tipica de cuantizar componentes sensibles. La generacion de imagenes utiliza el VAE oficial de FLUX (`ae.safetensors`), que debe colocarse en `ComfyUI/models/vae/`.

La cuantizacion ConvRot aplicada es una transformacion de rotacion de pesos que redistribuye la varianza antes de cuantizar, lo que permite esquemas de baja precision como `w6a8_int8` y `asym_w4a8_int8` con perdidas menores que la cuantizacion ingénua. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en el modelo base. Las variantes ConvRot se acompanan de un conjunto de repositorios relacionados del mismo autor: una version BF16 Turbo de 8 pasos y su equivalente cuantizado.

## Capacidades

- Generacion de texto a imagen (T2I) con resolucion de trabajo de 1024x1024 en las evaluaciones publicadas.
- Edicion de imagenes: transformaciones guiadas por prompt sobre una imagen de entrada.
- Comprension imagen-texto (image-text-to-text) y respuesta a consultas visuales.
- Generacion intercalada de texto e imagen en una misma secuencia (any-to-any).
- Modo de razonamiento opcional mediante etiquetas think, que aplica cadena de pensamiento antes de generar la imagen.
- Flujos de trabajo ComfyUI con carga no destructiva via DynamicVRAM y kernels Triton.
- Soporte multilingue: no disponible.
- Tool calling / function calling: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- **Edicion de producto en e-commerce**: el modelo recibe una foto de catalogo y un prompt de edicion (cambio de fondo, color o iluminacion) y devuelve la imagen modificada. La variante INT8 mantiene SSIM de 0,957 y PSNR de 32,38 dB frente al BF16 en la prueba de edicion publicada, lo que es suficiente para produccion en linea.
- **Generacion de imagenes en escritorio ComfyUI**: un artista puede cargar la variante INT4 en una GPU de consumo alto con 12 GB de VRAM efectiva, generando a 1024x1024 en unos 28-35 s por imagen, con carga dinamica de pesos que evita copiar el modelo completo a memoria.
- **Understanding de imagenes para clasificacion y descripcion**: la variante INT4 tarda 1,71 s en la tarea de comprension `understand_cabin` frente a 1,59 s del BF16, por lo que es apta para pipelines de descripcion automatica o etiquetado masivo con throughput alto.
- **Generacion con cadena de pensamiento para prompts complejos**: el modo think permite al modelo razonar antes de dibujar; aunque la fidelidad cae en cuantizaciones bajas (cos 0,714 en INT4 frente a 0,944 en INT6 y 0,860 en INT8), la variante INT8 conserva calidad util para prompts con multiples restricciones espaciales.
- **Prototipado rapido en investigacion multimodal**: el tamano reducido del checkpoint INT4 (10,47 GB) permite iterar en una estacion de trabajo con una sola GPU, algo inviable con el BF16 de 30,30 GB de pico.
- **Generacion intercalada en interfaces conversacionales**: el modelo produce secuencias que mezclan texto e imagen, apto para asistentes que ilustran sus respuestas o documentacion tecnica generada automaticamente.
- **Canalizacion de prompts imagen-a-imagen**: reutilizacion de la imagen de entrada como condicion para reestilizar manteniendo la composicion original.

## Benchmarks y rendimiento

Evaluacion sobre RTX PRO 6000 Blackwell (96 GB) a 1024x1024 con 50 pasos, `cfg_text_scale=4.0` y `timestep_shift=3.0`, frente al BF16 de referencia.

| Variante | Pico VRAM T2I / Edit | `t2i_cabin_s42` Tiempo / Cos / SSIM / PSNR | `t2i_watch_s1337` Tiempo / Cos / SSIM / PSNR | `t2i_think_s42` Tiempo / Cos / SSIM / PSNR | `edit_cabin_winter_s42` Tiempo / Cos / SSIM / PSNR | Understanding `understand_cabin` |
|---|---|---|---|---|---|---|
| BF16 baseline | 30,30 / 31,32 GB | 36,60 s / ref | 31,58 s / ref | 34,72 s / ref | 40,48 s / ref | 1,59 s |
| INT8 ConvRot | 17,17 / 18,19 GB | 28,53 s / 0,99687 / 0,96509 / 32,21 dB | 25,96 s / 0,99041 / 0,95838 / 26,71 dB | 29,93 s / 0,86022 / 0,65112 / 15,18 dB | 33,97 s / 0,99611 / 0,95728 / 32,38 dB | 1,96 s |
| INT6 ConvRot | 14,74 / 15,76 GB | 29,35 s / 0,99627 / 0,96011 / 31,38 dB | 27,20 s / 0,97862 / 0,91515 / 23,32 dB | 30,86 s / 0,94435 / 0,80724 / 19,53 dB | 35,56 s / 0,99584 / 0,95983 / 32,46 dB | 1,73 s |
| INT4 ConvRot | 11,47 / 12,48 GB | 28,71 s / 0,98822 / 0,92394 / 28,02 dB | 26,78 s / 0,95403 / 0,84440 / 20,30 dB | 35,53 s / 0,71399 / 0,56152 / 12,12 dB | 35,08 s / 0,99254 / 0,94893 / 28,92 dB | 1,71 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Pico de VRAM medido en RTX PRO 6000 Blackwell (96 GB): BF16 usa 30,30 GB (T2I) y 31,32 GB (edicion); INT8 baja a 17,17 / 18,19 GB; INT6 a 14,74 / 15,76 GB; INT4 a 11,47 / 12,48 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell, A100 40/80 GB o H100 para BF16 y para las variantes cuantizadas con margen amplio. La variante INT4 cabe en GPUs de consumo de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) con margen justo; la INT6 cabe en GPUs de 24 GB (RTX 3090, RTX 4090); la INT8 requiere 24 GB dedicados al modelo o mas.
- Opciones de despliegue: exclusivamente ComfyUI (>= v0.45.0) con el nodo `ComfyUI-BAGEL-ConvRot` y soporte de DynamicVRAM; no se reportan integraciones con vLLM, llama.cpp, Ollama ni TGI porque el formato es single-file empaquetado para ComfyUI.
- Latencia medida: entre 25,96 s y 35,56 s por imagen a 1024x1024 con 50 pasos; en understanding entre 1,71 s y 1,96 s por consulta. El throughput no se reporta de forma explicita, pero se deduce de estos tiempos.
- Dependencias: `comfy-kitchen`, kernels Triton y un VAE FLUX externo (`ae.safetensors`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAGEL-7B-MoT-ConvRot (esta ficha) | ~7B + encoders | no disponible | Any-to-any, T2I, edicion, VQA | Apache 2.0 | Hugging Face, ComfyUI |
| ByteDance-Seed/BAGEL-7B-MoT (original BF16) | ~7B | no disponible | Any-to-any, T2I, edicion, VQA | Apache 2.0 | Hugging Face |
| SUSSYEATING/BAGEL-7B-MoT-Turbo | ~7B | no disponible | Any-to-any en 8 pasos | Apache 2.0 | Hugging Face |
| SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot | ~7B | no disponible | Any-to-any en 8 pasos, INT8/INT6/INT4 | Apache 2.0 | Hugging Face |

Frente al original BF16, esta variante reduce el checkpoint de 29,21 GB a 10,47-16,18 GB manteniendo una similitud coseno superior a 0,99 en las pruebas T2I con INT8. Frente a las variantes Turbo, que priorizan velocidad con 8 pasos, estas variantes ConvRot priorizan calidad y compatibilidad con el esquema de 50 pasos del modelo base.

## Limitaciones y advertencias

- La calidad cae de forma notable en INT4 para el modo think: cos 0,714 y PSNR 12,12 dB, frente a 0,860 / 15,18 dB en INT8. Para prompts con razonamiento, INT8 es la opcion recomendada.
- En INT4, la prueba `t2i_watch_s1337` baja a PSNR 20,30 dB y SSIM 0,844, lo que puede ser insuficiente para produccion fotografica.
- Solo se distribuye como single-file para ComfyUI; no hay soporte nativo para vLLM, llama.cpp u otros servidores de inferencia.
- Requiere el nodo personalizado `ComfyUI-BAGEL-ConvRot`, kernels Triton y un VAE FLUX externo; sin estas dependencias el modelo no carga.
- El modelo base no documenta en la informacion disponible los idiomas soportados ni la ventana de contexto, por lo que el rendimiento multilingue no puede evaluarse.
- Riesgo habitual de alucinacion y sesgos de modelos de generacion multimodal: no se han publicado evaluaciones de sesgo en los metadatos disponibles.
- La licencia Apache 2.0 permite uso comercial, pero al ser un derivado cuantizado de BAGEL-7B-MoT conviene revisar tambien las condiciones del modelo base y del VAE FLUX, que se distribuye por separado.
- El autor no publica hashes ni firmas de los checkpoints en la informacion disponible; conviene verificar la integridad al descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-ConvRot
- Modelo base: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Nodo ComfyUI: https://github.com/SUSSYEATING/ComfyUI-BAGEL-ConvRot
- Registro ComfyUI: https://registry.comfy.org/nodes/comfyui-bagel-convrot
- Variante Turbo BF16: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo
- Variante Turbo cuantizada: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot
- Informes de metricas incluidas en el repo: `metrics/bagel_bf16.json`, `metrics/bagel_int8.json`, `metrics/bagel_int6.json`, `metrics/bagel_int4.json`
