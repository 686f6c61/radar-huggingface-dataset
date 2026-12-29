# OrientLuna/MiniMini-H3-SingularityV3-10ErosMax-4-bit

## Resumen
MiniMini-H3-SingularityV3-10ErosMax es una cuantizacion de un solo archivo del modelo de generacion de video a partir de imagen y audio (image-to-video) MiniMax-H3, en su variante Ref2VA y en dos versiones: la base de 20 pasos y la de 8 pasos TurboFusion8s. La publica el usuario OrientLuna a partir del modelo original de MiniMaxAI y del refinamiento de OliviaRossi, con una arquitectura de cuantizacion propia denominada ConvRot-LDLQ hybrid_w6 (48 capas en w6a8_int8 y 152 capas en asym_w4a8_int8). El objetivo es reducir el peso del checkpoint de 37,54 GiB en BF16 a 12,84 GiB (un 65,8% menos) para que pueda ejecutarse en GPUs de consumo con 14-16 GB de VRAM, manteniendo la generacion sincronizada de video y audio estéreo a 32 kHz. Su relevancia practica radica en que ambos checkpoints se cargan directamente en ComfyUI estándar sin nodos personalizados, lo que elimina barreras de despliegue para creadores con hardware limitado. La informacion disponible no detalla numero de parametros ni arquitectura interna del modelo base, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniMax-H3, pipeline image-to-video con generacion de video y audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ConvRot-LDLQ hybrid_w6 (w6a8_int8 y w4a8_int8), calibracion Hessiana multi-escena de rango completo desde BF16 |
| Idiomas soportados | no disponible |
| Licencia | Other: minimax-h3-community-license-agreement |
| Formato de pesos | safetensors (un archivo por checkpoint, 12,84 GiB cada uno) |

## Arquitectura y entrenamiento
La ficha corresponde a una cuantizacion derivada del modelo MiniMax-H3 (Ref2VA) y del refinamiento Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA, no a un modelo entrenado desde cero. La cuantizacion emplea el esquema ConvRot-LDLQ en configuracion hybrid_w6: 48 capas marginales o de cola en w6a8_int8 y 152 capas en w4a8_int8 asimetrico, con calibracion Hessiana multi-escena de rango completo tomada directamente de los pesos BF16. Se distribuyen dos checkpoints: la variante base de 20 pasos y la variante acelerada TurboFusion8s de 8 pasos. Segun la verificacion del autor frente a la fuente BF16 (flag --compare-source BF16), el modelo pasa las comprobaciones con ok=true, cero errores y cero avisos, con SQNR medio de 23,02 dB y coseno de 0,9964 en la variante de 20 pasos (muestreo de 24 capas) y SQNR medio de 22,94 dB y coseno de 0,9963 en la de 8 pasos (200 de 200 capas). No se dispone de informacion sobre datos de entrenamiento, tokens, composicion del dataset ni fases de RLHF o DPO.

## Capacidades
- Generacion de video a partir de imagen (pipeline image-to-video) con salida de video y audio estéreo sincronizado (32 kHz AAC) en las pruebas del autor.
- Generacion de video con control por referencia (Ref2VA).
- Dos regimenes de velocidad: 20 pasos para mayor calidad y 8 pasos (TurboFusion8s) para inferencia acelerada.
- Compatibilidad nativa con ComfyUI estandar mediante el nodo Load Diffusion Model, sin nodos personalizados.
- Compatibilidad con el ecosistema OrbitX2V y ComfyUI-OrbitX2V para offload por streaming en configuraciones con poca VRAM.
- No se documentan capacidades de razonamiento, codigo, matematicas, tool calling, agentes ni modo de pensamiento; se trata de un modelo de generacion y no de un modelo de lenguaje conversacional.

## Casos de uso
- Prototipado de video generativo en local: el checkpoint de 12,84 GiB se carga en ComfyUI estandar y permite generar clips de 124 fotogramas a 832x480 y 24 fps en una GPU de 16 GB, con audio sincronizado incluido, lo que sirve para iterar prompts sin coste de API.
- Produccion rapida con la variante de 8 pasos: TurboFusion8s reduce el tiempo de denoising a 86,6 s (10,82 s por paso) frente a 149,0 s del profesor BF16 en una RTX 3080 de 20 GB, lo que acelera ciclos de revision y renderizado de borradores.
- Despliegue en estaciones de trabajo de gama media: al requerir 14,02 GiB de VRAM pico en la variante de 8 pasos y 12,88 GiB en la de 20 pasos, el modelo es viable en tarjetas de 16 GB como la RTX 5060 Ti sin recurrir a servidores en la nube.
- Anidacion de audio y video en una sola pasada: el pipeline Ref2VA genera audio estéreo a 32 kHz junto con el video, util para cortos publicitarios o piezas sociales donde la sincronizacion tonal importa y no se quiere un modelo de audio separado.
- Integracion en pipelines creativos con ComfyUI-OrbitX2V: el offload por streaming permite encadenar generacion, upscaling y postprocesado en el mismo grafo de nodos, reduciendo la friccion entre equipos de arte y desarrollo.
- Evaluacion comparativa de compresion de modelos: con metricas publicadas de PSNR de video, correlacion v_corr, envolvente de audio aEnv y rms_ratio frente al profesor BF16 o INT8, el repositorio sirve como referencia para estudiar el impacto de la cuantizacion híbrida W4/W6 en difusion multimodal.

## Benchmarks y rendimiento
Los datos disponibles son de verificacion de cuantizacion e inferencia sobre escenas Ref2VA no vistas (832x480, 124 fotogramas, 24 fps, audio estéreo AAC 32 kHz):

Escena holdout a 20 pasos (RTX 5060 Ti 16 GB, profesor INT8-ConvRot de 19,61 GiB):

| Escena | Variante | Tamano | Tiempo DiT | VRAM pico | PSNR video | v_corr | aEnv | rms_ratio |
|---|---|---|---|---|---|---|---|---|
| kagura_yorozuya | hybrid_w6 | 12,84 GiB | 243,6 s | 12,88 GiB | 24,32 dB | 0,9621 | 0,9524 | 0,896 |
| scene_d_v4 | hybrid_w6 | 12,84 GiB | 247,9 s | 12,90 GiB | 21,21 dB | 0,9322 | 0,9847 | 0,851 |
| scene_d_bridge | hybrid_w6 | 12,84 GiB | 243,4 s | 12,88 GiB | 14,00 dB | 0,5361 | -0,4688 | 1,026 |

Escena holdout a 8 pasos TurboFusion8s (RTX 3080 20 GB, profesor BF16 de 37,54 GiB):

| Escena | Variante | Tamano | Tiempo DiT | VRAM pico | PSNR video | v_corr | aEnv | rms_ratio |
|---|---|---|---|---|---|---|---|---|
| scene_d_bridge | hybrid_w6 | 12,84 GiB | 86,6 s (10,82 s/it) | 14,02 GiB | 20,54 dB | 0,8874 | 0,9363 | 0,987 |
| scene_d_v4 | hybrid_w6 | 12,84 GiB | 123,4 s (15,42 s/it) | 14,03 GiB | 20,11 dB | 0,9061 | 0,9475 | 1,097 |
| kagura_yorozuya | hybrid_w6 | 12,84 GiB | 85,0 s (10,63 s/it) | 14,02 GiB | 15,01 dB | 0,6766 | 0,2462 | 1,501 |

Notas del autor: en scene_d_bridge a 20 pasos las candidatas cuantizadas divergieron en trayectoria de muestreo frente al profesor INT8, con calidad de pixel limpia y sonoridad de audio equivalente (rms_ratio de 1,026); en kagura_yorozuya a 8 pasos el modelo genero una rama de pose alternativa a la del BF16. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM pico medida en las pruebas del autor: 12,88-12,90 GiB con la variante de 20 pasos en RTX 5060 Ti 16 GB y 14,02-14,03 GiB con la variante TurboFusion8s en RTX 3080 20 GB.
- El checkpoint de 12,84 GiB cabe en GPUs de consumo de 16 GB o superiores, como la RTX 5060 Ti 16 GB; no cabe en tarjetas de 8 o 12 GB sin offload por streaming.
- Despliegue compatible con ComfyUI estandar (nodo Load Diffusion Model), con soporte opcional de ComfyUI-OrbitX2V y la CLI OrbitX2V para offload de baja VRAM.
- Componentes companion requeridos segun el autor: encoder de texto qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors, VAE de video minimax_h3_video_vae_fp16.safetensors y el componente de audio (nombre no completo en la informacion disponible).
- Rendimiento medido: 85,0-123,4 s de denoising con 8 pasos (10,63-15,42 s por paso) frente a 146,1-149,0 s del BF16; 243,4-247,9 s con 20 pasos; aceleracion de 1,72-1,74 veces en estado estacionario respecto al BF16 en RTX 3080.
- No se dispone de datos de throughput en vLLM, llama.cpp, Ollama o TGI; el pipeline es image-to-video y se ejecuta sobre ComfyUI u OrbitX2V.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-SingularityV3-10ErosMax hybrid_w6 (esta ficha) | no disponible | no disponible | 8 pasos: 86,6-123,4 s; PSNR 15,01-20,54 dB frente al BF16 | minimax-h3-community-license-agreement | Hugging Face, 12,84 GiB por checkpoint |
| Profesor BF16 MiniMax-H3 Ref2VA TurboFusion8s | no disponible | no disponible | 8 pasos: 146,1-149,0 s; referencia de calidad | minimax-h3-community-license-agreement (base) | Hugging Face, 37,54 GiB |
| Profesor INT8-ConvRot de MiniMax-H3 Ref2VA | no disponible | no disponible | 20 pasos: 248,2-250,8 s; VRAM pico 12,78-12,79 GiB | minimax-h3-community-license-agreement (base) | Hugging Face, 19,61 GiB |

No se dispone de comparaciones con otros modelos generativos de video de terceros en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion introduce divergencias de trayectoria de muestreo: en scene_d_bridge a 20 pasos el PSNR de video cae a 14,00 dB y v_corr a 0,5361 frente al profesor INT8, y en kagura_yorozuya a 8 pasos el PSNR baja a 15,01 dB con una branch de pose alternativa y rms_ratio de 1,501, por lo que la salida puede diferir sensiblemente del modelo original.
- Los valores de aEnv negativos (-0,4688) en escenas con divergencia indican que la envolvente de audio puede correlacionar de forma inversa con la del profesor; no se garantiza fidelidad de audio en todos los casos.
- La licencia minimax-h3-community-license-agreement no es una licencia comercial estandar; conviene revisar sus terminos antes de uso en produccion o distribucion.
- No se especifican sesgos conocidos ni limites de idioma en la informacion disponible.
- El riesgo de alucinacion visual (artefactos, poses inesperadas o contenido inconsistente) no es cuantificable con los datos publicados; la validacion en escenas no vistas se limito a tres casos.
- El repositorio se publico el 29 de diciembre de 2026 con 0 descargas y 0 likes, por lo que no existe comunidad ni soporte verificado mas alla del autor.
- Requiere componentes companion de gran tamano (encoder de texto Qwen3-VL de 32B y VAE de video), cuyos requisitos de VRAM adicionales no se detallan en la informacion disponible.
- No se puede asumir compatibilidad con pipelines estandar distintos de ComfyUI u OrbitX2V.

## Enlaces
- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-SingularityV3-10ErosMax-4-bit
- Modelo base original: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base refinado: https://huggingface.co/OliviaRossi/Minimax-H3-SingularityV3-x-10ErosMax-Ref2VA
- Repositorio OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- ComfyUI-OrbitX2V: https://github.com/OrientLuna/ComfyUI-OrbitX2V
