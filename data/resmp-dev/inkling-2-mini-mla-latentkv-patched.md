# RESMP-DEV/Inkling-2-Mini-MLA-LatentKV-Patched

## Resumen

Inkling-2-Mini-MLA-LatentKV-Patched es un checkpoint experimental publicado por RESMP-DEV que aplica una modificación estructural (retrofit) sobre los pesos del modelo multimodal `thinkingmachines/Inkling-2-Mini`. Concretamente, sustituye las proyecciones de clave y valor de dos capas de atención completa (las capas 11 y 17) por una factorización de rango 512 al estilo MLA (Multi-head Latent Attention), de forma que la caché KV almacena el latente comprimido junto con los taps de la convolución corta, en lugar de las claves y valores completos. El resto de los pesos del modelo base se preserva bit a bit.

El modelo no ha sido entrenado tras el parche: los nuevos parámetros se inicializan mediante SVD truncada de las proyecciones originales y no se ha ejecutado ningún paso de preentrenamiento continuado, SFT ni RL. El propio autor advierte de que la calidad es peor que la del modelo base y de que no debe usarse en producción; se publica únicamente para que la comunidad pueda inspeccionar, reproducir y entrenar el parche.

La relevancia de este artefacto es fundamentalmente técnica: documenta con mediciones exactas el coste de comprimir la caché KV en un transformer con bucle (loop core de 6 a 17 con tres pasadas) y ofrece una ruta de "curación" (healing path) para quien quiera continuar el entrenamiento. El modelo base tiene 26.390.870.064 parámetros totales y el repositorio ocupa 52,9 GB en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (transformer con loop core, MoE, atención completa y sliding-window, parche MLA en capas 11 y 17) |
| Parametros totales | 26.390.870.064 (4.457.520 nuevos respecto al base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor extrapola cifras de caché a 1M de tokens, pero no declara la ventana nativa) |
| Tipos de cuantizacion | BF16 en este artefacto; el base está cuantizado en NVFP4/MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con código remoto propio (`modeling_inkling2_loop_patched.py`) |

## Arquitectura y entrenamiento

El modelo base `inkling2_loop` consta de 24 capas físicas con un núcleo recurrente que abarca las capas 6 a 17 y se recorre tres veces por forward, de modo que las capas parcheadas 11 y 17 se visitan en las posiciones 11/29/41 y 17/35/47. Dispone de capas de atención completa (5, 11, 17 y 23) y capas con sliding window, además de convoluciones cortas dinámicas, sesgos de posición relativa, attention sinks aprendidos y salida con gating. Es un modelo multimodal con pipeline image-text-to-text.

El parche reemplaza `k_proj` y `v_proj` de las capas 11 y 17 por una proyección latente `kv_a_proj` (de hidden size a rango 512) con escala por canal `kv_a_scale`, seguida de `kv_b_k` y `kv_b_v` que expanden de vuelta a las dimensiones de cabeza de clave y valor. La inicialización usa SVD truncada de las proyecciones concatenadas originales, lo que sitúa el operador cerca del modelo base al arrancar. Se conservan sin cambios `q_proj`, `o_proj`, el sesgo de posición relativa, los sinks, las convoluciones cortas y el gating de salida. No se ha ejecutado ningún entrenamiento posterior; el error de reconstrucción SVD es de 0,4785 y 0,4765 relativo para claves y de 0,5429 y 0,5195 para valores en las capas 11 y 17.

La innovación principal es la compresión de la caché KV: cada slot parcheado almacena el latente de rango 512 más 64 taps de convolución corta por token (576 elementos BF16, 1.152 bytes) frente a los 2.048 elementos (4.096 bytes) originales. A 1M de tokens, los seis slots parcheados (dos capas visitadas tres veces) pasan de 24.576 a 17.664 bytes por token, reduciendo la caché BF16 de 30,674 GiB a 14,223 GiB (7,111 GiB en FP8 y 4,000 GiB en NVFP4). Estas cifras a 1M son extrapolaciones exactas del layout medido, no un forward real a esa longitud.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con entrada multimodal.
- Razonamiento y generación de código y matemáticas: presumiblemente heredadas del base, aunque degradadas por el parche sin entrenar.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Multilingüismo: no disponible.
- Modo thinking: no disponible.
- Compresión de caché KV en las capas 11 y 17 mediante latente de rango 512, con reconstrucción de claves y valores tras la recuperación.

## Casos de uso

- Investigación sobre MLA y compresión de caché KV: el artefacto permite reproducir exactamente el retrofit y medir el impacto en cross-entropy antes y después del entrenamiento, sirviendo como línea base para estudiar factorizaciones de rango bajo en atención.
- Entrenamiento de curación (healing): partiendo de este checkpoint, un equipo puede ejecutar preentrenamiento continuado o SFT para recuperar la calidad del base y evaluar si la compresión de caché compensa el coste de entrenamiento.
- Estudio de arquitecturas con bucle: las capas 11 y 17 se visitan tres veces por forward, por lo que el artefacto es útil para analizar cómo interactúan los parches de atención con recurrencia física compartida.
- Benchmarking de kernels de atención: el layout medido (latente de 512 más 64 taps) permite validar implementaciones de `latent_kv` y comparar latencias frente a atención completa.
- Análisis de preservación de pesos: el manifiesto `patch_manifest.json` y la comparación tensor a tensor (1115 tensores idénticos, 0 diferencias) sirven como referencia para herramientas de conversión y auditoría de checkpoints.
- Docencia y divulgación: ejemplo reproducible de cómo se factoriza una proyección K/V con SVD y cómo se mide el daño en cross-entropy con muestras fijas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta medidas de cross-entropy en nats sobre muestras de 512 tokens con el artefacto en BF16:

| Variante | Muestra fija (`CE_SAMPLE.md`) | Prosa en inglés |
|---|---|---|
| Base `thinkingmachines/Inkling-2-Mini` | 1,680312 | 2,566605 |
| Este artefacto (`latent_kv`, SVD rango 512) | 1,734075 | 2,569875 |
| Daño | +0,053763 | +0,003270 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio pesa 52,9 GB, por lo que se necesita al menos una GPU de 80 GB (A100, H100) para cargar los pesos completos sin cuantizar.
- En FP8 el peso rondaría los 26 GB y en NVFP4 unos 13 GB, lo que permitiría ejecución en GPUs consumer de gama alta (RTX 4090 de 24 GB en FP8 con margen ajustado; RTX 5090 o similar en NVFP4).
- La caché KV a 1M de tokens requiere 14,223 GiB en BF16, 7,111 GiB en FP8 o 4,000 GiB en NVFP4 para los slots parcheados, además del resto de capas no comprimidas.
- Opciones de despliegue: `transformers` 5.24.1 o superior con `trust_remote_code=True` y `AutoModelForImageTextToText`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el código remoto propio probablemente requiera adaptaciones para esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Inkling-2-Mini-MLA-LatentKV-Patched | 26,39B | no disponible | Apache 2.0 | Experimental, sin entrenar |
| thinkingmachines/Inkling-2-Mini (base) | 26,39B | no disponible | Apache 2.0 (según este repo) | Entrenado, multimodal |
| Alternativas MLA de rango bajo | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (retrofit MLA sobre transformer con bucle) en la documentación proporcionada.

## Limitaciones y advertencias

- El checkpoint no está entrenado: la calidad es peor que la del modelo base, con un incremento de cross-entropy de +0,053763 en la muestra fija y +0,003270 en prosa.
- No debe usarse en producción bajo ninguna circunstancia; el propio autor lo desaconseja explícitamente.
- El error de reconstrucción SVD es alto (0,48-0,54 relativo en claves y valores), lo que indica que la factorización de rango 512 pierde información relevante antes de cualquier entrenamiento.
- Solo se comprimen dos de las cuatro capas de atención completa (11 y 17); las capas 5 y 23 y todas las sliding-window conservan la caché KV completa, por lo que el ahorro global es parcial.
- Las cifras de caché a 1M de tokens son extrapolaciones del layout medido, no medidas reales a esa longitud.
- Sesgos conocidos: no disponibles, pero al heredar el base sin entrenamiento adicional podrían persistir los del modelo original.
- Riesgo de alucinación: elevado por la degradación introducida y la falta de ajuste.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental y la degradación de calidad hacen inviable ese uso en la práctica.
- Requiere `transformers` 5.24.1 o superior y ejecución con código remoto de confianza; la carga en otros motores de inferencia no está soportada de forma documentada.

## Enlaces

- Hugging Face: https://huggingface.co/RESMP-DEV/Inkling-2-Mini-MLA-LatentKV-Patched
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
