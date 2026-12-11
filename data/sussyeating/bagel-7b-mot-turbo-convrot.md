# SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot

## Resumen

BAGEL-7B-MoT-Turbo-ConvRot es una familia de checkpoints cuantizados en un solo fichero (single-file) para ComfyUI, derivados del modelo multimodal BAGEL-7B-MoT-Turbo, que a su vez procede del BAGEL-7B-MoT de ByteDance-Seed. El autor de esta distribucion es el usuario SUSSYEATING, que aplica una cuantizacion propia denominada ConvRot-256 sobre las 392 capas lineales del backbone Mixture-of-Transformers (MoT).

El modelo resuelve el problema de desplegar un modelo any-to-any (texto, imagen y razonamiento multimodal) en GPUs de consumo: la version BF16 ocupa 29,21 GB y pico 30,25 GB de VRAM, mientras que las variantes cuantizadas bajan a 16,18 GB (INT8), 13,73 GB (INT6) y 10,47 GB (INT4), con picos de 17,12, 14,69 y 11,41 GB respectivamente. Mantiene las cuatro capacidades del modelo base: text-to-image, text-to-image con etiquetas think, edicion de imagenes y comprension de imagenes.

La relevancia actual radica en que permite inferencia Turbo de 8 pasos Euler (num_timesteps = 9) con CFG = 1,0 en GPUs de 12 GB a 24 GB, con tiempos de 2,69 a 3,50 s por imagen de 1024x1024 en una RTX PRO 6000 Blackwell, y con una fidelidad medida frente al BF16 de hasta 38,48 dB PSNR en edicion de imagenes (INT8). La licencia es Apache 2.0 y el repositorio ocupa 40,4 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) multimodal con backbone de difusion y LLM; 392 capas lineales en el backbone |
| Parametros totales | 7B (heredados de BAGEL-7B-MoT) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 tensorwise (W8A8), INT6 w6a8_int8 g16 (W6A8), INT4 asym_w4a8_int8 g16 (W4A8), todas con ConvRot-256 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Transformers multimodal que combina un LLM autorregresivo con un decodificador de difusion, lo que permite generar texto e imagenes en un mismo espacio. La variante Turbo reduce el numero de pasos de denoising a 8 pasos Euler (num_timesteps = 9) con timestep_shift = 3,0 y CFG = 1,0, lo que elimina la necesidad de classifier-free guidance y acelera la inferencia. Esta distribucion concreta no entrena el modelo: aplica cuantizacion ConvRot-256 sobre las 392 capas lineales del backbone, manteniendo las activaciones en INT8 en las tres variantes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de esta distribucion es la cuantizacion ConvRot, que segun las metricas del autor preserva la calidad visual del BF16 con perdidas de PSNR de 0,4 a 1,5 dB en INT8 e INT6 en T2I, y degrada de forma mas notable en INT4 (23,53 dB frente a 32,05 dB en la escena Cabin). En comprension de imagenes, INT8 e INT6 producen descripciones identicas palabra por palabra al BF16.

## Capacidades

- Generacion de texto a imagen (text-to-image) a 1024x1024 con 8 pasos Euler y CFG = 1,0.
- Generacion de texto a imagen con razonamiento explicito mediante etiquetas think: el LLM escribe una expansion de razonamiento de 90 a 140 palabras antes del denoising.
- Edicion de imagenes (image-to-image) con cfg_img_scale = 1,0 y timestep_shift = 3,0.
- Comprension de imagenes: descripcion de escenas en texto; INT8 e INT6 replican la salida del BF16 palabra por palabra.
- Generacion multimodal any-to-any (pipeline_tag any-to-any).
- Integracion con ComfyUI mediante el nodo personalizado ComfyUI-BAGEL incluido en el repositorio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de imagenes en estaciones de trabajo con 12 GB de VRAM: la variante INT4 (10,47 GB en disco, 11,41 GB de pico en T2I) permite ejecutar text-to-image a 1024x1024 en GPUs consumer de gama media, con 3,47 s por imagen en RTX PRO 6000 Blackwell.
- Edicion de imagenes en produccion con GPUs de 16 GB: la variante INT6 (13,73 GB, pico de 15,70 GB en edicion) ofrece el mejor equilibrio calidad/VRAM, con 2,80 s por edicion y 35,62 dB PSNR frente al BF16.
- Prototipado rapido en ComfyUI: el flujo de instalacion (copiar ComfyUI-BAGEL a custom_nodes, colocar el checkpoint en models/bagel y el VAE FLUX en models/vae) permite tener un pipeline multimodal operativo con ajustes Turbo fijos (num_timesteps = 9, timestep_shift = 3,0, CFG = 1,0).
- Generacion con razonamiento visual: el modo text-to-image con etiquetas think genera una expansion de razonamiento de 90 a 140 palabras antes de denoising, util para escenas complejas donde se quiere control semantico explicito, aceptando variaciones de colocacion de objetos por decodificacion greedy.
- Descripcion automatica de imagenes (image understanding): con 1,63 a 1,86 s por imagen, las variantes INT6 e INT8 producen descripciones identicas al BF16, adecuadas para pipelines de altas prestaciones donde no se puede asumir el coste de VRAM del modelo completo.
- Despliegue en entornos con memoria limitada: la variante INT4 reduce el tiempo de carga a 6,51 s (frente a 16,38 s del BF16) y el peso en disco a 10,47 GB, lo que facilita el almacenamiento y la distribucion de checkpoints en infraestructuras con cuotas.
- Comparacion de fidelidad en investigacion: las metricas PSNR/SSIM/cosino por tier y semilla (42, 1337, 102) permiten evaluar el impacto de la cuantizacion en tareas concretas antes de elegir el tier de produccion.

## Benchmarks y rendimiento

Metricas medidas frente al BF16 Turbo a 1024x1024, num_timesteps = 9, timestep_shift = 3,0 y CFG = 1,0 en NVIDIA RTX PRO 6000 Blackwell (98 GB, PyTorch SDPA fallback):

| Tier | T2I Cabin PSNR / SSIM / Cos | T2I Watch PSNR / SSIM / Cos | Image Edit PSNR / SSIM / Cos | T2I + think Cos / SSIM |
|---|---|---|---|---|
| INT8 ConvRot (16,18 GB) | 32,05 dB / 0,9653 / 0,9967 | 32,48 dB / 0,9858 / 0,9984 | 38,48 dB / 0,9930 / 0,9996 | 0,7653 / 0,6405 |
| INT6 ConvRot (13,73 GB) | 32,22 dB / 0,9677 / 0,9974 | 30,98 dB / 0,9806 / 0,9974 | 35,62 dB / 0,9912 / 0,9990 | 0,7056 / 0,6016 |
| INT4 ConvRot (10,47 GB) | 23,53 dB / 0,8389 / 0,9708 | 25,89 dB / 0,9486 / 0,9892 | 28,18 dB / 0,9728 / 0,9943 | 0,8012 / 0,6741 |

| Tier | Tiempo de carga | T2I Watch | Image Edit | VRAM pico T2I / Edit | Comprension (understand_cabin) |
|---|---|---|---|---|---|
| BF16 Turbo (29,21 GB) | 16,38 s | 3,98 s | 3,09 s | 30,25 / 31,26 GB | 1,53 s (referencia) |
| INT8 ConvRot | 9,41 s | 3,35 s | 2,69 s | 17,12 / 18,13 GB | 1,74 s, identico palabra por palabra |
| INT6 ConvRot | 8,22 s | 3,50 s | 2,80 s | 14,69 / 15,70 GB | 1,63 s, identico palabra por palabra |
| INT4 ConvRot | 6,51 s | 3,47 s | 2,76 s | 11,41 / 12,42 GB | 1,86 s, descripcion precisa de 2 frases |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: INT8 17,12 GB en T2I y 18,13 GB en edicion; INT6 14,69 GB en T2I y 15,70 GB en edicion; INT4 11,41 GB en T2I y 12,42 GB en edicion.
- GPU recomendadas: RTX PRO 6000 Blackwell (98 GB) para las mediciones del autor; 24 GB para INT8; 16 GB para INT6; 12 GB para INT4.
- Cabe en GPU consumer: si, en tarjetas de 12 GB (INT4), 16 GB (INT6) y 24 GB (INT8); no se especifican modelos concretos mas alla de la RTX PRO 6000.
- Opciones de despliegue: ComfyUI con el nodo personalizado ComfyUI-BAGEL incluido en el repositorio; requiere comfy-kitchen con soporte ConvRot y el VAE FLUX oficial (ae.safetensors). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,35 s (INT8), 3,50 s (INT6) y 3,47 s (INT4) por imagen 1024x1024 en T2I; 2,69 s, 2,80 s y 2,76 s en edicion; tiempos de carga de 9,41 s, 8,22 s y 6,51 s. El autor indica hasta 15x mas rapido que el Base BF16 de 50 pasos y 2,6x menos VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Peso en disco | VRAM pico T2I | Licencia |
|---|---|---|---|---|---|
| BAGEL-7B-MoT-Turbo-ConvRot INT4 | 7B | safetensors single-file | 10,47 GB | 11,41 GB | Apache 2.0 |
| BAGEL-7B-MoT-Turbo-ConvRot INT6 | 7B | safetensors single-file | 13,73 GB | 14,69 GB | Apache 2.0 |
| BAGEL-7B-MoT-Turbo-ConvRot INT8 | 7B | safetensors single-file | 16,18 GB | 17,12 GB | Apache 2.0 |
| BAGEL-7B-MoT-Turbo (BF16) | 7B | safetensors | 29,21 GB | 30,25 GB | Apache 2.0 |
| BAGEL-7B-MoT (ByteDance-Seed) | 7B | safetensors | no disponible | no disponible | Apache 2.0 |

No se dispone de datos de rendimiento de modelos alternativos de otros autores en la informacion proporcionada, por lo que la comparativa se limita a los tiers de la propia familia y al modelo base.

## Limitaciones y advertencias

- La variante INT4 degrada la fidelidad de forma notable: 23,53 dB PSNR y 0,8389 SSIM en T2I Cabin frente a 32,05 dB y 0,9653 de INT8; en edicion baja a 28,18 dB frente a 38,48 dB.
- El modo text-to-image con etiquetas think no es determinista en la colocacion de objetos: variaciones minimas en la decodificacion greedy del texto desplazan la posicion de los objetos, aunque se preserva la semantica de la escena.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base.
- Los idiomas soportados no estan documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite al fichero LICENSE del repositorio; conviene verificar las condiciones del modelo base ByteDance-Seed/BAGEL-7B-MoT.
- Requiere dependencias especificas: comfy-kitchen con soporte ConvRot, el VAE FLUX oficial y el nodo ComfyUI-BAGEL; no es un checkpoint generico para otros runners.
- Las mediciones se han realizado en una unica GPU (RTX PRO 6000 Blackwell, 98 GB) con PyTorch SDPA fallback; el rendimiento en otras GPUs puede variar.
- No hay datos publicados de benchmarks estandar de razonamiento, codigo o matematicas.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot
- Modelo base Turbo: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo
- Modelo original ByteDance-Seed: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Directorio de nodo personalizado incluido en el repositorio: ComfyUI-BAGEL/
- Logs de metricas por ejecucion incluidas en el repositorio: metrics/
- Comparativas visuales incluidas en el repositorio: comparisons/
