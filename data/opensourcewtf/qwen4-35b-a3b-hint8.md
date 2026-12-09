# OpensourceWTF/Qwen4-35B-A3B-HINT8

## Resumen

Qwen4-35B-A3B-HINT8 es un empaquetado cuantizado del modelo Qwen4-35B-A3B del equipo Qwen, publicado por el usuario OpensourceWTF. Se trata de una versión en formato HINT8v1 (int8 con rotación de Hadamard) diseñada específicamente para su despliegue en mlx-serve sobre las unidades matriciales int8 (NAX) de las GPU de clase M5 de Apple. El pack ocupa 78,8 GB en disco frente a los 113,6 GB de la release BF16 original, lo que supone una reducción de aproximadamente el 31 % del espacio.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 256 expertos enrutados y un experto compartido, con atención, capas GatedDeltaNet, hiperconexiones y una cabeza MTP (multi-token prediction). Los pesos safetensors suman 56.961.377.939 parámetros totales, aunque la designación comercial del modelo es "35B-A3B", lo que sugiere del orden de 3 mil millones de parámetros activos por token, si bien este dato no se confirma en la información disponible.

La relevancia de este pack es doble: por un lado, demuestra una ruta de cuantización int8 que preserva la calidad del BF16 con una divergencia KL media de 0,0246 y un 93,7 % de coincidencia en el token top-1; por otro, ofrece cifras de rendimiento concretas en hardware Apple de gama alta (19.488 tok/s de prefill y 259 tok/s de decodificación en un M5 Ultra con 512 GB). Es un artefacto orientado a inferencia local en Apple Silicon, no a despliegue en GPU NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet, hiperconexiones, experto compartido y cabeza MTP; torre de visión |
| Parámetros totales | 56.961.377.939 (según safetensors) |
| Parámetros activos | no disponible (la denominación comercial "A3B" sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible (las pruebas usan `--ctx-size 32768`) |
| Tipos de cuantización | HINT8v1 (int8 con rotación Hadamard de 256 puntos, 8,125 bits por peso); componentes auxiliares en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantización HINT8v1, plugin `qwen4_hint8` de mlx-serve) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados más un experto compartido por capa, combinada con capas de atención y capas GatedDeltaNet (un mecanismo de estado recurrente lineal). Incorpora además hiperconexiones (`input_mix_weight_down/up`), una tabla de embeddings por capa con n-gramas de 41 GiB, una torre de visión y una cabeza MTP para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La innovación principal de este pack es el formato HINT8v1: cada bloque de 256 pesos se rota mediante una transformada de Hadamard de 256 puntos antes de cuantizar a int8, almacenando un código int8 y una escala f32 por bloque (`s = max(a/127, 1e-20)`, redondeo al entero más cercano con desempate a par). Las matrices con 256 entradas mantienen una escala por fila. El conversor cuantizó 523 tensores, 18 de ellos en la cabeza MTP. Los expertos enrutados se apilan para los 256 expertos. Normas, routers, `A_log`/`dt_bias` de GatedDeltaNet, convoluciones, embeddings, la tabla n-grama y la torre de visión permanecen en BF16.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable (las pruebas usan thinking on).
- Generación de código: el benchmark de referencia es una celda de codificación de 17,7K tokens.
- Capacidades de visión, dado que el pack conserva la torre de visión en BF16.
- Decodificación especulativa mediante cabeza MTP y drafter DFlash2.
- Procesamiento de contextos largos (al menos 32K tokens en la configuración de servicio probada).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.

## Casos de uso

- Inferencia local de código en Apple Silicon: el pack está optimizado para mlx-serve sobre GPU M5, con 19.488 tok/s de prefill en prompts de 17,7K tokens, lo que lo hace adecuado para asistentes de código locales con contexto largo en un Mac Studio o Mac Pro con M5 Ultra.
- Autocompletado y generación en IDE con contexto extenso: la ventana de 32K tokens configurada y el prefill rápido permiten enviar archivos completos o varios ficheros como contexto sin penalización severa de latencia.
- Prototipado de investigación en cuantización: el pack incluye métricas detalladas de KLD, top-1 y ratio de perplejidad frente al BF16, lo que lo convierte en una referencia útil para estudiar el impacto de la cuantización int8 con rotación Hadamard.
- Análisis de documentos con componente visual: la torre de visión conservada en BF16 permite tareas de comprensión de imágenes y texto combinados, útil para procesar capturas, diagramas o documentación técnica.
- Despliegue de bajo consumo energético en hardware Apple: al usar las unidades int8 NAX de las GPU M5, ofrece un equilibrio entre rendimiento y eficiencia térmica adecuado para estaciones de trabajo locales.
- Evaluación comparativa de packs de cuantización: al existir un pack HINT4v1 del mismo modelo, permite comparar calidad y velocidad entre 4 y 8 bits en el mismo hardware y plugin.
- Servicio de razonamiento multi-turno con decodificación especulativa: la cabeza MTP y el drafter DFlash2 aceleran la generación en tareas de código y razonamiento, reduciendo el tiempo hasta el primer token a 0,92 s en las pruebas.

## Benchmarks y rendimiento

Calidad frente a la release BF16 (Wikitext-2, 36 ventanas de 8.192 tokens, 294.876 posiciones):

| Pack | KLD media ± EE | Mismo token top-1 ± EE | Ratio PPL ± EE | p99 KLD | PPL |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | referencia | referencia | referencia | referencia | 6,730049 |
| HINT8v1 (este pack, build anterior del plugin) | 0,024627 ± 0,000593 | 93,703 ± 0,108 % | 0,999172 ± 0,000469 | 0,258019 | 6,724474 |

Velocidad en celda de codificación estándar (M5 Ultra 512 GB, mlx-serve, plugin `qwen4_hint8`, drafter DFlash2, greedy, seed 1234, thinking on, max_tokens 1024):

| Prompt | Prefill (tok/s) | Decode (tok/s) | TTFT (s) | Wall time (s) | Tokens por ronda de verificación | Memoria pico (GB) |
|---|---:|---:|---:|---:|---:|---:|
| p01 | 19.515,7 | 290,38 | 0,92 | 4,44 | 4,15 | 88,6 |
| p14 | 19.446,7 | 224,59 | 0,92 | 5,48 | 2,99 | 88,7 |
| p21 | 19.500,4 | 262,74 | 0,92 | 4,81 | 3,64 | 88,6 |
| **Media** | **19.487,6** | **259,24** | **0,92** | **4,91** | **3,59** | **88,6** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 88,6 GB de memoria pico del proceso servidor en las pruebas, sobre un M5 Ultra con 512 GB.
- GPU recomendadas: GPU Apple de clase M5 con unidades matriciales int8 (NAX), en particular M5 Ultra. No se documenta soporte para GPU NVIDIA, AMD u otras.
- ¿Cabe en GPU de consumo? No en el sentido habitual: requiere memoria unificada de al menos ~89 GB más margen, lo que descarta Mac con menos de 96-128 GB. No hay datos para RTX 4090 ni similares.
- Opciones de despliegue: mlx-serve con el plugin de comunidad `qwen4_hint8`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,92 s, prefill de ~19.488 tok/s y decodificación media de 259 tok/s en M5 Ultra con 512 GB, con flags `--ctx-size 32768 --wired-margin-gib 2 --no-pld --prefix-cache-entries 0 --prefill-chunk 18432`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HINT8 (este pack) | 56,96B totales | 32K configurado (no confirmado como máximo) | HINT8v1 int8 | Apache 2.0 | Apple M5 (mlx-serve) |
| Qwen4-35B-A3B (BF16) | 56,96B totales | no disponible | BF16 | Apache 2.0 | Genérico |
| Qwen4-35B-A3B-HINT4v1 | no disponible | no disponible | HINT4v1 (4 bits) | Apache 2.0 | Apple M5 (mlx-serve) |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware muy específica: solo se ha validado en GPU Apple M5 con el plugin `qwen4_hint8` de mlx-serve; no hay soporte documentado para otras plataformas.
- La KLD de este pack se midió en una build anterior del plugin y no se ha vuelto a medir en la build servida, por lo que las cifras de calidad pueden diferir ligeramente en producción.
- El pack conserva componentes en BF16 (tabla n-grama de 41 GiB, torre de visión, normas, routers), lo que eleva el requisito de memoria muy por encima de lo que sugiere el tamaño int8.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de robustez.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado por la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base enlazada en la model card.
- La decodificación depende del texto generado: las comparaciones de velocidad entre packs solo son válidas sobre el mismo texto.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que es un artefacto reciente y sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- mlx-serve: https://github.com/ddalcu/mlx-serve
- Tarjeta de estadísticas 16K: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8/resolve/main/assets/hint-16k-card.png
- Tarjeta de estadísticas 16K (cuadrada): https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8/resolve/main/assets/hint-16k-card-1x1.png
- Tarjeta KLD: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8/resolve/main/assets/hint-kld-card.png
- Tarjeta KLD (cuadrada): https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8/resolve/main/assets/hint-kld-card-1x1.png
