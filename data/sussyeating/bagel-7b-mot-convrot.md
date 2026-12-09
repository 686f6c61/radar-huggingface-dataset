# SUSSYEATING/BAGEL-7B-MoT-ConvRot

## Resumen

BAGEL-7B-MoT ConvRot es una familia de checkpoints cuantizados del modelo multimodal ByteDance-Seed/BAGEL-7B-MoT, publicada por el usuario SUSSYEATING. BAGEL es un modelo any-to-any de tipo Mixture-of-Transformers (MoT) que combina un transformer de lenguaje Qwen2 con una via de generacion por difusion, ademas de un codificador visual SigLIP y cabezas VAE. El modelo base resuelve tareas de comprension visual, generacion texto-a-imagen y edicion de imagenes dentro de una unica arquitectura de 7.000 millones de parametros.

La aportacion de esta publicacion no es el modelo en si, sino su compresion agresiva manteniendo un formato de un solo archivo compatible con ComfyUI. Se ofrecen cuatro niveles de precision (INT8, INT6, INT4 e INT2) aplicados sobre las 392 capas lineales acopladas del bloque MoT, empleando tecnicas como ConvRot (rotacion de Hadamard por bloques), SmoothQuant con separacion Split-MoT, GPTQ con compensacion de Hessian y, en el nivel mas bajo, entrenamiento consciente de cuantizacion (QAT) con flow-matching de extremo a extremo.

El interes practico reside en la reduccion de huella: se pasa de 29,21 GB en BF16 a 16,18 GB (INT8), 13,73 GB (INT6), 10,47 GB (INT4) o 7,20 GB (INT2). Esto permite ejecutar un modelo generativo multimodal en GPUs de consumo con VRAM limitada. El checkpoint INT2 es explicitamente una version en desarrollo (WIP) y no final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT): transformer Qwen2 + via de difusion, con codificador SigLIP y cabezas VAE |
| Parametros totales | 7B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (Act-Order GPTQ), INT6 (w6a8_int8), INT4 (asym_w4a8_int8 con codebook Lloyd-Max), INT2 (w2a8_int8 QAT, WIP); activaciones INT8 dinamicas ConvRot-256; escalas FP8 agrupadas (gs=16) en INT2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusion-single-file, un unico archivo por nivel) |

## Arquitectura y entrenamiento

El modelo base BAGEL-7B-MoT emplea una arquitectura Mixture-of-Transformers en la que un transformer de lenguaje Qwen2 y una via de generacion por difusion comparten un unico bloque acoplado. La publicacion cuantiza las 392 capas lineales de ese bloque MoT y conserva en BF16 el codificador visual SigLIP, los conectores, las cabezas VAE y los embeddings. Cada nivel de precision usa una receta distinta: INT8 aplica ConvRot (rotacion de Hadamard por bloques) junto con GPTQ en orden de activaciones; INT6 combina SmoothQuant con separacion Split-MoT, ConvRot y GPTQ con compensacion de Hessian, anadiendo descenso por coordenadas amortiguado; INT4 anade GPTQ secuencial sobre H_qq, refinamiento Lloyd-Max en dos pasadas y descenso por coordenadas amortiguado en CUDA.

El nivel INT2 es un checkpoint QAT en dos fases (Block-AP y Split-MoT con flow-matching de extremo a extremo), con escalas FP8 agrupadas de tamano 16, activaciones INT8 dinamicas ConvRot-256 y codebooks Lloyd-Max simetricos de cuatro entradas. Segun la model card, conserva razonamiento fluido con etiquetas think, comprension VLM y edicion de imagenes, mientras que la fidelidad texto-a-imagen sigue en mejora. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Comprension visual (VLM): descripcion e interpretacion de imagenes de entrada.
- Generacion texto-a-imagen: sintesis de imagenes de 1024x1024 con 50 pasos de difusion, cfg_text_scale=4.0 y timestep_shift=3.0.
- Edicion de imagenes: modificacion de imagenes de entrada manteniendo coherencia con la instruccion.
- Razonamiento multimodal con cadena de pensamiento: soporte de modo think con etiquetas think para generacion texto-a-imagen.
- Generacion de texto y razonamiento linguistico heredados del transformer Qwen2.
- Modelo any-to-any: entrada y salida en multiples modalidades (texto e imagen).
- Integracion nativa con ComfyUI mediante el nodo actualizado ComfyUI-BAGEL.
- Carga de pesos cuantizados con kernels comfy-kitchen y Triton.
- No se documenta en la informacion disponible soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Generacion de imagenes en estaciones de trabajo con GPU de consumo: el checkpoint INT4 (10,47 GB) o INT6 (13,73 GB) permite ejecutar un modelo generativo multimodal de 7B en GPUs con 12-16 GB de VRAM, usando ComfyUI como interfaz.
- Edicion fotografica asistida por instrucciones: el modelo acepta una imagen de entrada y una orden textual, y devuelve la imagen modificada; el nivel INT8 conserva un PSNR de 32,38 dB en la prueba de edicion, practicamente identico al BF16.
- Creacion de contenido visual con razonamiento previo: el modo think permite que el modelo razone la composicion antes de generar; util para prompts complejos donde se necesita planificacion.
- Prototipado de pipelines any-to-any en investigación: la disponibilidad de cuatro niveles de precision en un mismo formato permite medir el impacto de la cuantizacion sobre calidad y latencia sin cambiar de framework.
- Despliegue en entornos con VRAM restringida: el nivel INT2 (7,20 GB) posibilita ejecutar el modelo en GPUs de 8 GB, aunque con perdida notable de fidelidad en texto-a-imagen.
- Descripcion automatica de imagenes (captioning): la tarea de comprension visual se mantiene rapida (1,13-1,96 s) en todos los niveles, adecuada para indexado o accesibilidad.
- Evaluacion comparativa de tecnicas de cuantizacion: los informes de metricas incluidos (JSON por nivel) sirven como referencia para investigar ConvRot, SmoothQuant o QAT en modelos multimodales.

## Benchmarks y rendimiento

Metricas medidas en GPU G4 con ComfyUI v0.45.3 frente al BF16 sin cuantizar. Formato: tiempo / coseno / SSIM / PSNR.

| Nivel | VRAM pico (T2I / Edit) | t2i_cabin_s42 | t2i_watch_s1337 | t2i_think_s42 | edit_cabin_winter_s42 | understand_cabin |
|---|---|---|---|---|---|---|
| BF16 baseline | 30,30 / 31,32 GB | 36,60 s / ref | 31,58 s / ref | 34,72 s / ref | 40,48 s / ref | 1,59 s |
| INT8 ConvRot | 17,17 / 18,19 GB | 28,53 s / 0,99687 / 0,96509 / 32,21 dB | 25,96 s / 0,99041 / 0,95838 / 26,71 dB | 29,93 s / 0,86022 / 0,65112 / 15,18 dB | 33,97 s / 0,99611 / 0,95728 / 32,38 dB | 1,96 s |
| INT6 ConvRot | 14,74 / 15,76 GB | 29,35 s / 0,99627 / 0,96011 / 31,38 dB | 27,20 s / 0,97862 / 0,91515 / 23,32 dB | 30,86 s / 0,94435 / 0,80724 / 19,53 dB | 35,56 s / 0,99584 / 0,95983 / 32,46 dB | 1,73 s |
| INT4 ConvRot | 11,47 / 12,48 GB | 28,71 s / 0,98822 / 0,92394 / 28,02 dB | 26,78 s / 0,95403 / 0,84440 / 20,30 dB | 35,53 s / 0,71399 / 0,56152 / 12,12 dB | 35,08 s / 0,99254 / 0,94893 / 28,92 dB | 1,71 s |
| INT2 ConvRot QAT (WIP) | 8,24 / 9,25 GB | 29,42 s / 0,39500 / 0,29581 / 9,32 dB | 27,69 s / 0,58873 / 0,31820 / 9,96 dB | 34,71 s / 0,37770 / 0,39292 / 7,95 dB | 36,00 s / 0,89627 / 0,66833 / 16,95 dB | 1,13 s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia (texto-a-imagen / edicion): INT8 17,17 / 18,19 GB; INT6 14,74 / 15,76 GB; INT4 11,47 / 12,48 GB; INT2 8,24 / 9,25 GB; BF16 30,30 / 31,32 GB.
- GPU recomendadas: Ampere, Ada, Hopper o Blackwell con CUDA. Para INT8 se necesita una GPU de 24 GB (RTX 3090, RTX 4090, A5000). Para INT6, una de 16 GB (RTX 4060 Ti 16 GB, RTX 4080, A4000). Para INT4, una de 12-16 GB. Para INT2, una de 8-10 GB.
- Cabe en GPU de consumo: si, en todos los niveles cuantizados; INT8 requiere 24 GB, INT4 cabe en 12 GB e INT2 en 8 GB.
- Opciones de despliegue: ComfyUI >= v0.45.0 con el nodo ComfyUI-BAGEL y kernels comfy-kitchen/Triton. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia observada: generacion 1024x1024 en 50 pasos entre 25,96 y 36,00 s segun nivel y prompt; comprension visual entre 1,13 y 1,96 s. La cuantizacion reduce el tiempo de generacion respecto al BF16 en la mayoria de las pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAGEL-7B-MoT ConvRot (esta publicacion) | 7B | no disponible | safetensors cuantizado (INT8/6/4/2) | Apache 2.0 | Hugging Face, ComfyUI |
| ByteDance-Seed/BAGEL-7B-MoT (base) | 7B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Alternativas any-to-any de 7B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de la misma categoria, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- El checkpoint INT2 esta marcado explicitamente como WIP y no final; su fidelidad texto-a-imagen es baja (coseno 0,395-0,589, PSNR 9,32-9,96 dB) y no deberia usarse en produccion para generacion desde cero.
- El modo think degrada notablemente con la cuantizacion: el PSNR cae de 15,18 dB (INT8) a 19,53 dB (INT6) y 12,12 dB (INT4), frente a la referencia BF16.
- La cuantizacion INT4 pierde calidad en prompts especificos (t2i_watch: PSNR 20,30 dB), lo que sugiere sensibilidad al contenido.
- Riesgo de alucinacion inherente al modelo base en tareas de comprension y generacion; no se documentan mitigaciones especificas.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- Requiere ComfyUI >= v0.45.0 y kernels comfy-kitchen/Triton; no es portable a otros runtimes sin conversion.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben respetarse igualmente.
- El repositorio ocupa 47,6 GB por incluir los cuatro niveles; la descarga selectiva de un solo archivo es recomendable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-ConvRot
- Modelo base: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Nodo ComfyUI incluido en el repo: ./ComfyUI-BAGEL (ruta relativa dentro del repositorio)
- Script de evaluacion: ./scripts/eval_bagel_g4.py (ruta relativa dentro del repositorio)
- Informes de metricas: ./metrics/g4_bagel_bf16_stats.json, g4_bagel_int8_stats.json, g4_bagel_int6_stats.json, g4_bagel_int4_stats.json, g4_bagel_int2_stats.json
- No se han encontrado en la informacion disponible papers, blogs ni demos adicionales.
