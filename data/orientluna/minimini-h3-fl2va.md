# OrientLuna/MiniMini-H3-FL2VA

## Resumen

MiniMini-H3-FL2VA es una versión compacta y cuantizada del modelo MiniMax-H3 de MiniMaxAI, orientada a la generación conjunta de vídeo y audio estéreo a 32 kHz. Desarrollada por el usuario OrientLuna, la ficha corresponde a la variante FL2VA (first-last-frame to video and audio), que admite generación de vídeo a partir de texto (T2V), de imagen (I2V) y de primer y último fotograma, siempre con audio sincronizado. El checkpoint ocupa 9,29 GiB y está pensado para GPUs de consumo de 16 GB, con configuraciones que comprimen todo el pipeline end-to-end en 12 GB e incluso 10 GB para clips cortos.

La relevancia de esta ficha radica en que demuestra que un modelo de difusión de vídeo con audio de gran tamaño puede ejecutarse en hardware asequible mediante cuantización SVDQuant de ancho completo (FFN de 14336 en los 50 bloques) con formato mixto W3A8/W4A8. No es un modelo autónomo: requiere el runtime OrbitX2V (versión 0.5.1 o superior, recomendada 0.5.5) y no funciona con el cargador estándar de ComfyUI. La versión v1.1 corrige el ritmo de cámara lenta mediante destilación con pérdida de velocidad y aceleración temporal, y verifica la compatibilidad con LoRA y adaptadores pi-H3 sin saltos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo y audio (derivado de MiniMax-H3, DiT de 50 bloques con FFN de 14336) |
| Parametros totales | No disponible (checkpoint cuantizado de 9,29 GiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | SVDQuant de ancho completo con formato mixto W3A8/W4A8 |
| Idiomas soportados | No disponible (el prompt de texto se procesa con codificador Qwen3-VL; el audio generado incluye voz, con mejor calidad en mandarín con el codificador de 32B) |
| Licencia | minimax-h3-community-license-agreement (licencia comunitaria, uso comercial sujeto a sus términos) |
| Formato de pesos | safetensors (`minimini-h3-fl2va-svdq-v1.1.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado de MiniMax-H3 FL2VA, un modelo de difusión que genera simultáneamente fotogramas de vídeo y audio estéreo a 32 kHz. La variante MiniMini mantiene el ancho completo del FFN original (14336) en los 50 bloques, pero aplica SVDQuant con precisión mixta W3A8/W4A8 para reducir el peso a 9,29 GiB. El pipeline completo emplea un codificador de texto Qwen3-VL de 32B (en formato NVFP4 AWQ), un VAE de vídeo en fp16 (o una variante rápida no causal de 24 capas en bf16) y un VAE de audio en fp32, todos ellos disponibles en el repositorio Comfy-Org/MiniMax-H3.

La versión v1.1 se redestiló con una pérdida de velocidad y aceleración temporal para corregir la cadencia de cámara lenta; según la model card, la relación de movimiento en la escena `cyberpunk_rain` pasó de 0,768× a 0,965× y el PSNR de 12,02 a 13,20 dB. Además, se verificó la compatibilidad con LoRA y adaptadores pi-H3 sin saltos (`zero_skipped_lora: true`) en RTX 4090, RTX 3080 de 20 GB y RTX 5060 Ti de 16 GB con CUDA 13.0. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de vídeo a partir de texto (T2V), de imagen (I2V) y de primer y último fotograma (FL2VA).
- Generación conjunta de audio estéreo a 32 kHz sincronizado con el vídeo.
- Generación de clips de hasta 5 segundos a 1024×576 y 124 fotogramas en GPUs de 16-20 GB.
- Clips cortos de 0,9 segundos a 640×384 y 22 fotogramas en GPUs de 10 GB mediante el adaptador pi-H3 de 4 pasos DWD.
- Compatibilidad con LoRA y adaptadores pi-H3 de ancho completo (14336) sin saltos de pesos.
- Ejecución dentro de ComfyUI mediante los nodos OrbitX2VLoadDiT, OrbitX2VLoRALoader y OrbitX2VApplyPiH3Adapter.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni agentes; es un modelo generativo de medios, no un modelo de lenguaje conversacional.

## Casos de uso

- Generación de vídeo publicitario a partir de un fotograma clave: el modelo produce un clip de 5 segundos con audio sincronizado a 1024×576 en una GPU de 16 GB, lo que permite prototipar anuncios sin infraestructura de centro de datos.
- Creación de contenido para redes sociales con audio integrado: la generación conjunta de vídeo y audio estéreo a 32 kHz evita el paso separado de sonorización y acelera la producción de piezas cortas.
- Interpolación entre primer y último fotograma: la variante FL2VA permite fijar el inicio y el final de una toma y generar la transición intermedia con sonido, útil para storyboards animados y transiciones en montaje.
- Prototipado de escenas cinematográficas en local: el flujo de trabajo de ComfyUI con 16 GB permite a estudios pequeños iterar sobre planos concretos (por ejemplo, una forja iluminada) con prompts detallados y un fotograma de referencia.
- Evaluación de pipelines de vídeo en investigación: al ser un derivado cuantizado de un modelo mayor, sirve para medir el impacto de SVDQuant W3A8/W4A8 en calidad visual y coherencia temporal frente al modelo original.
- Generación de clips cortos en equipos con 10-12 GB: con el adaptador pi-H3 de 4 pasos y el codificador ligero Plato's Key se pueden producir clips de 0,9 segundos o pipelines completos en 12 GB, adecuados para pruebas rápidas o demostraciones en portátiles con GPU.
- Integración en flujos de ComfyUI existentes: los nodos OrbitX2V permiten cargar el checkpoint junto con LoRA y adaptadores sin reescribir el grafo, lo que facilita incorporar el modelo a pipelines de generación ya montados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas internas de la destilación v1.1: relación de movimiento de 0,965× (frente a 0,768×) y PSNR de 13,20 dB (frente a 12,02 dB) en la escena `cyberpunk_rain`.

## Requisitos de hardware

- VRAM para inferencia: 16-20 GB para clips completos de 5 segundos (1024×576, 124 fotogramas) en T2V, I2V y FL2VA; con `--reserve-vram 3.5` en GPUs físicas de 16 GB.
- Pipeline completo en 12 GB: sustituyendo el codificador de texto de 32B por Plato's Key (TE-PK-Minimax-H3 con Qwen3.5-9B INT8 o 2B) mediante orbit-x2v 0.5.5 o superior, con al menos 24 GB de RAM de sistema.
- Clips cortos en 10 GB: 0,9 segundos a 640×384 y 22 fotogramas en T2V con pi-H3 de 4 pasos DWD.
- GPUs verificadas: RTX 4090, RTX 3080 de 20 GB y RTX 5060 Ti de 16 GB (Blackwell con CUDA 13.0).
- Entorno obligatorio: GPU NVIDIA con CUDA, ComfyUI actualizado con soporte `w3a8_int8`, `comfy-kitchen >= 0.2.42` y OrbitX2V 0.5.1 o superior (recomendado 0.5.5).
- Despliegue: no es compatible con el nodo estándar `Load Diffusion Model` de ComfyUI; requiere ComfyUI-OrbitX2V o OrbitX2V y los flujos de trabajo incluidos (`workflow_comfyui_16g.json`, `workflow_comfyui_12g_platos_key.json`, `workflow_comfyui_10g_pi_h3.json`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-FL2VA (este) | No disponible (checkpoint de 9,29 GiB) | No disponible | Métricas internas v1.1: movimiento 0,965×, PSNR 13,20 dB | Comunitaria MiniMax-H3 | Hugging Face y ModelScope |
| MiniMax-H3 (base) | No disponible | No disponible | No disponible | Comunitaria MiniMax-H3 | MiniMaxAI/MiniMax-H3 en Hugging Face |
| Modelos de vídeo con audio de código abierto comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es con el modelo base MiniMax-H3, del que este checkpoint es un derivado cuantizado; no se han encontrado en la información proporcionada otros modelos de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Requiere un runtime específico (OrbitX2V 0.5.1 o superior) y no funciona con el cargador estándar de ComfyUI; sin él, el checkpoint no se puede cargar.
- La licencia es la minimax-h3-community-license-agreement, no una licencia permisiva estándar; el uso comercial está sujeto a sus términos y debe revisarse antes de producción.
- El codificador de texto de 32B es necesario para voz en mandarín nítida; el codificador ligero Plato's Key está recomendado para visuales, efectos de sonido e inglés, pero no para voz en mandarín de alta calidad.
- La generación de voz en idiomas distintos del inglés y el mandarín no está documentada; los idiomas soportados figuran como no disponibles.
- El modelo es un derivado cuantizado con precisión W3A8/W4A8; la cuantización puede introducir degradación en detalles finos y coherencia temporal frente al modelo base, aunque no se han publicado métricas comparativas al respecto.
- Los clips de 5 segundos y 124 fotogramas requieren 16-20 GB de VRAM; en GPUs de 16 GB es necesario reservar 3,5 GB adicionales, lo que reduce el margen disponible.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo generativo de medios, la fidelidad al prompt y la coherencia física de las escenas dependen del prompt y del fotograma de referencia.
- El repositorio ocupa 20 GB en total, aunque el checkpoint principal pesa 9,29 GiB; hay que prever espacio para los modelos complementarios (VAE de vídeo, VAE de audio y codificador de texto).

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-FL2VA
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-FL2VA
- Repositorio ComfyUI-OrbitX2V: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Repositorio OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Codificador ligero Plato's Key: https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3
- Modelos complementarios: https://huggingface.co/Comfy-Org/MiniMax-H3
