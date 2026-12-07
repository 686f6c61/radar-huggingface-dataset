# sfumato-ai/Viggle-Remake-NVFP4

## Resumen

Viggle-Remake-NVFP4 es una compilación de pesos cuantizados en formato NVFP4 (FP4 nativo de Blackwell) del modelo Viggle-Remake, desarrollado por Sfumato AI. Viggle-Remake es un modelo de video-to-video orientado a la edición de vídeo y la sustitución de personajes (character replacement), construido sobre MiniMax-H3 como modelo base. Esta versión concreta reduce los pesos del DiT (Diffusion Transformer) a 12,83 GB por checkpoint mediante cuantización FP4, lo que permite ejecutar el modelo en GPUs Blackwell con memoria limitada.

El modelo resuelve el problema del coste de memoria de los modelos de difusión de vídeo de gran tamano. Al aplicar NVFP4 con escalas de bloque de 16 elementos (formato UE4M3), una rama de bajo rango SVDQuant de rango 32 en BF16 y GPTQ con realimentación de error de Schur, se consigue una huella de 12,83 GB por checkpoint manteniendo la fidelidad de reconstrucción verificada (cero NaN/Inf en 1.532 tensores por fichero). Es relevante porque permite desplegar edición de vídeo con reemplazo de personajes en hardware Blackwell de consumo (RTX 5090, sm_120) y en estaciones DGX Spark (sm_121).

La compilación incluye dos checkpoints, uno para la tarea de swap (sustitución de personaje) y otro para edit (edición de vídeo), ambos con la misma pipeline de calibración. El modelo está pensado para ejecutarse exclusivamente con la herramienta `tela`, el runtime C++/CUDA del propio autor, y no es compatible con GPUs de arquitecturas anteriores (RTX 30/40), para las que existe una variante INT4 separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) sobre MiniMax-H3, con cuantizacion NVFP4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 + escala UE4M3 por bloque de 16 + escala FP32 por tensor), rama BF16 de rango 32 (SVDQuant), activaciones MXFP8 opcionales (`dit=nvfp4a8`) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license |
| Formato de pesos | safetensors (dos checkpoints: `viggle-remake-swap-nvfp4.safetensors` y `viggle-remake-edit-nvfp4.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Viggle-Remake emplea una arquitectura DiT (Diffusion Transformer) derivada de MiniMax-H3, orientada a tareas de video-to-video: sustitución de personajes (swap) y edición de vídeo (edit). Esta compilación no reentrena el modelo, sino que cuantiza los pesos del DiT a FP4 nativo de Blackwell. Cada matriz de pesos se almacena en formato E2M1 (valores {0, ±0,5, ±1, ±1,5, ±2, ±3, ±4, ±6}), con una escala UE4M3 sin signo por cada bloque de 16 elementos y una escala FP32 por tensor.

El proceso de cuantización combina varias técnicas. Primero, una búsqueda multi-dominio de SmoothQuant y AWQ sobre las escalas de activación `mix50` (publicadas en la variante INT4) para minimizar el error conjunto de pesos y activaciones en FP4, dado que Viggle-Remake presenta picos de activación SwiGLU que divergen del MiniMax-H3 base. Segundo, una rama de bajo rango BF16 de rango 32 que absorbe las 32 direcciones singulares principales ponderadas por la Hessiana (SVDQuant y HSVDQuant). Tercero, GPTQ con realimentación de error de Cholesky a través de columnas, extendido con la técnica Four-Over-Six por bloque de 16 elementos. La calibración usa Hessianas de vídeo puro (`H_v`) capturadas en ejecuciones reales de denoising, evitando la contaminación de audio forzado, ya que Viggle-Remake copia el audio fuente de forma literal en lugar de sintetizarlo.

## Capacidades

- Edición de vídeo video-to-video: transformación de clips existentes manteniendo la estructura temporal.
- Sustitución de personajes (character swap): reemplazo de una persona o personaje en un vídeo por otro proporcionado como referencia, con control mediante pines temporales (`--pins`) y número de fotogramas.
- Edición guiada por prompt: modificación de elementos del vídeo (por ejemplo, eliminación de objetos) mediante instrucciones en texto.
- Procesamiento de múltiples referencias visuales de entrada (`--ref` para vídeo fuente e imágenes de referencia).
- Control de la trayectoria de denoising mediante nudos (`--knots`) para ajustar la fidelidad de la edición.
- Ejecución con activaciones de 8 bits (MXFP8, `dit=nvfp4a8`) sobre el mismo checkpoint para mayor fidelidad.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Sustitución de personajes en producción audiovisual: el checkpoint `swap` permite reemplazar un actor o personaje en un clip por otro de referencia, útil para dobles, prototipado de casting o corrección de continuidad, ejecutándose en una RTX 5090 con 12,83 GB de pesos.
- Edición de vídeo con eliminación de objetos: el checkpoint `edit` con prompt permite borrar elementos no deseados (por ejemplo, turbinas en un plano) manteniendo la coherencia temporal, gracias al control de nudos de denoising.
- Previsualización rápida en estación de trabajo Blackwell: investigadores que trabajan con DGX Spark (sm_121) pueden iterar sobre ediciones de vídeo sin depender de clústeres multi-GPU.
- Prototipado de efectos visuales: estudios pequenos pueden generar versiones alternativas de planos con personajes distintos antes de rodar, reduciendo coste de producción.
- Investigación en cuantización de modelos de difusión: sirve como referencia reproducible de una pipeline NVFP4 completa (SmoothQuant + AWQ + SVDQuant + GPTQ), con scripts de calibración publicados.
- Integración en pipelines automatizados de postproducción: mediante el runtime `tela` con parámetros de seed, pines y fotogramas fijos, se puede encadenar en scripts de render por lotes.
- Desarrollo de LoRAs cuantizados: la model card documenta cómo cuantizar checkpoints o LoRAs propios en NVFP4 con `tela quantize`, útil para equipos que quieran adaptar el modelo a dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mediciones de tiempos de render en Blackwell (sm_120 y sm_121) y las evaluaciones PSNR/SSIM se añadirán una vez medidas en hardware Blackwell. Los únicos datos de rendimiento publicados son los tiempos de exportación en una RTX 3090 (146,1 s para swap y 141,3 s para edit) y la verificación de integridad de los 1.532 tensores por fichero.

| Checkpoint | Tamano | Tensores | NaN / Inf | Tiempo de exportacion (RTX 3090) |
|---|---:|---:|---:|---:|
| `dit/viggle-remake-swap-nvfp4.safetensors` | 12,83 GB | 1.532 | 0 / 0 | 146,1 s |
| `dit/viggle-remake-edit-nvfp4.safetensors` | 12,83 GB | 1.532 | 0 / 0 | 141,3 s |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del DiT ocupan 12,83 GB por checkpoint; hay que sumar la memoria de activaciones, referencias de vídeo e imágenes, por lo que se recomienda al menos 24 GB de VRAM.
- GPU compatibles: exclusivamente Blackwell, es decir, sm_120 (RTX 5090, RTX PRO 6000) y sm_121 (DGX Spark GB10). No funciona en RTX 30/40; para esas GPUs existe la variante `sfumato-ai/Viggle-Remake-INT4`.
- Cabe en GPU de consumo: sí, en RTX 5090 (Blackwell, sm_120).
- Opciones de despliegue: únicamente el runtime `tela` (C++/CUDA, sin dependencias de Python) del autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de difusión de vídeo, no un LLM.
- Latencia y throughput: no disponibles; la model card indica que se publicarán cuando se midan en hardware Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware | Licencia |
|---|---|---|---|---|---|
| Viggle-Remake-NVFP4 (este) | no disponible | no disponible | NVFP4 + SVDQuant r32 + GPTQ | Blackwell sm_120/sm_121 | minimax-h3-community-license |
| sfumato-ai/Viggle-Remake-INT4 | no disponible | no disponible | INT4 (W4A8) | RTX 30/40 (p. ej. RTX 3090) | minimax-h3-community-license |
| Viggle/Viggle-Remake (original) | no disponible | no disponible | BF16 (sin cuantizar) | no disponible | minimax-h3-community-license |
| MiniMaxAI/MiniMax-H3 (base) | no disponible | no disponible | BF16 | no disponible | minimax-h3-community-license |

La comparativa se limita a las variantes del mismo modelo y su base, ya que no se dispone de datos de otros modelos de edición de vídeo en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad de hardware restringida: solo funciona en GPUs Blackwell (sm_120 y sm_121). En RTX 30/40 no arranca; hay que usar la variante INT4.
- Dependencia del runtime `tela`: no es un checkpoint estándar de diffusers ni de ComfyUI; requiere la herramienta propietaria del autor y su estructura de directorios (`~/.tela/models/diffusion_models/`).
- Licencia `minimax-h3-community-license`: es una licencia comunitaria, no open source estándar; es necesario revisar el fichero LICENSE antes de uso comercial.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar artefactos, inconsistencias temporales o deformaciones en la sustitución de personajes, especialmente con referencias pobres o movimientos complejos.
- Sin benchmarks publicados: no hay datos de PSNR/SSIM ni comparativas de calidad frente al modelo sin cuantizar en esta model card; la verificación se limita a integridad de tensores.
- Idiomas no documentados: no se especifica qué idiomas admiten los prompts de edición.
- La cuantización FP4 introduce pérdida de precisión frente a BF16; la rama SVDQuant y el GPTQ mitigan el error, pero no se garantiza paridad exacta con el modelo original.
- Audio: el modelo copia el audio fuente de forma literal; no sintetiza ni edita audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sfumato-ai/Viggle-Remake-NVFP4
- Modelo base Viggle-Remake: https://huggingface.co/Viggle/Viggle-Remake
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Variante INT4 para RTX 30/40: https://huggingface.co/sfumato-ai/Viggle-Remake-INT4
- Repositorio del runtime tela: https://github.com/sfumato-ai/tela
- Prompts de calibración: https://github.com/sfumato-ai/tela/tree/main/docs/calibration
- Metodología de calibración: https://github.com/sfumato-ai/tela/blob/main/docs/calibration.md
- Paper SmoothQuant: https://arxiv.org/abs/2211.10438
- Paper AWQ: https://arxiv.org/abs/2306.00978
- Paper SVDQuant: https://arxiv.org/abs/2411.05007
- Paper HSVDQuant: https://arxiv.org/abs/2610.11315
- Paper GPTQ: https://arxiv.org/abs/2210.17323
- Paper Four Over Six: https://arxiv.org/abs/2512.02010
- Comparativa visual INT8 vs W4A8: https://huggingface.co/sfumato-ai/Viggle-Remake-INT4#side-by-side-visual-comparison-int8-oracle-vs-w4a8-on-rtx-3090
