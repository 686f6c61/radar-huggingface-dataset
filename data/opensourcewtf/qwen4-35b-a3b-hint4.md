# OpensourceWTF/Qwen4-35B-A3B-HINT4

## Resumen

Qwen4-35B-A3B-HINT4 es un empaquetado cuantizado del modelo Qwen/Qwen4-35B-A3B publicado por el equipo Qwen, distribuido por el usuario OpensourceWTF bajo licencia Apache 2.0. Se trata de una cuantización híbrida que combina un tronco en HINT8v1 (int8 con rotación Hadamard) y expertos enrutados en HINT4v1 (4 bits con selectores de tabla), reduciendo el peso en disco de 113,6 GB (BF16) a 63,4 GB. El objetivo es permitir servir el modelo en hardware Apple de gama M5 con unidades matriciales int8 (NAX) mediante el plugin `qwen4_hint8` de mlx-serve.

El modelo base es un MoE de la familia Qwen4 con 40.581.572.243 parámetros totales según los safetensors del repositorio, aunque la nomenclatura "35B-A3B" indica aproximadamente 3 mil millones de parámetros activos por token. Incluye componentes arquitectónicos destacables como GatedDeltaNet, hiperconexiones, un cabezal MTP (multi-token prediction) y una torre de visión, lo que sugiere capacidades multimodales.

La relevancia de este pack radica en su estrategia de cuantización diferenciada por componente: mantiene en BF16 las partes sensibles (norms, routers, convoluciones, embeddings y la tabla n-gram de 41 GiB) mientras comprime agresivamente los expertos enrutados a 4 bits. El autor reporta una KLD media de 0,0399 frente al BF16 y un 92,08 % de coincidencia en el token top-1, con un prefill de 19.243 tokens/s en un M5 Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet, hiperconexiones, cabezal MTP y torre de vision (qwen4_moe) |
| Parametros totales | 40.581.572.243 |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | 32.768 tokens (ctx-size usado en los benchmarks); maximo nativo no disponible |
| Tipos de cuantizacion | HINT8v1 (int8 con rotacion Hadamard, 8,125 bits/peso) en tronco; HINT4v1 (HINT4L-G16, 4,375 bits/peso) en expertos enrutados; BF16 en normas, routers, convoluciones, embeddings, tabla n-gram y torre de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atención estándar (q/k/v/o_proj), capas GatedDeltaNet (in_proj_qkv, in_proj_z, out_proj, con in_proj_a y in_proj_b en BF16), hiperconexiones (input_mix_weight_down/up), un experto compartido, proyecciones key/value por capa, un cabezal MTP para predicción multi-token, una tabla n-gram de embedding por capa de 41 GiB y una torre de visión. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset del modelo base.

La innovación de este pack es el formato HINT. HINT8v1 rota cada bloque de 256 pesos con una transformada de Hadamard de 256 puntos y almacena códigos int8 con una escala f32 por bloque (`s = max(a/127, 1e-20)`), resultando en 8,125 bits por peso. HINT4v1 (HINT4L-G16) aplica la misma rotación y escalas, pero almacena códigos de 4 bits y añade un selector de 4 bits por cada grupo de 16 pesos que indexa una de 16 tablas int8, alcanzando 4,375 bits por peso. Los expertos enrutados se redondearon con GPTQ usando hessianos calculados a partir de 2.048 secuencias de RedPajama (la model card se interrumpe en este punto). Además, el pack está diseñado para funcionar con el drafter DFlash2 para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable (la model card menciona "thinking on" en los benchmarks).
- Generación de código: los benchmarks emplean celdas de prompts de programación de 17,7K tokens.
- Capacidades multimodales: el pack incluye una torre de visión en BF16, lo que sugiere soporte de entrada de imágenes.
- Predicción multi-token mediante cabezal MTP, que acelera la decodificación.
- Decodificación especulativa con el drafter DFlash2.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente, aunque el modo thinking y el contexto de 32K lo permiten.

## Casos de uso

- Asistencia de código en local sobre hardware Apple: el pack está optimizado para mlx-serve en GPUs M5 con unidades int8, permitiendo autocompletado y generación de código en un portátil o estación de trabajo Apple sin GPU dedicada, con un prefill de 19.243 tokens/s en M5 Ultra.
- Servicio de chat con contexto largo: con 32.768 tokens de ventana y un tiempo hasta el primer token de 0,93 s en prompts de 17,7K, es adecuado para conversaciones multi-turno con documentos extensos en entornos de desarrollo.
- Análisis de repositorios y revisión de código: la ventana de 32K permite procesar archivos y diffs grandes en una sola pasada, y el modo thinking favorece el razonamiento sobre dependencias.
- Prototipado de agentes con herramientas: el contexto de 32K y la decodificación especulativa con DFlash2 permiten ciclos de razonamiento-acción con latencia reducida, aunque el soporte de tool calling debe validarse.
- Investigación en cuantización: el pack sirve como referencia reproducible para estudiar el impacto de HINT4v1 frente a BF16 (KLD 0,0399, top-1 92,08 %), útil para trabajos sobre compresión de MoE.
- Despliegue en estaciones de trabajo con memoria unificada: con 90,6 GB de pico de memoria en M5 Ultra de 512 GB, encaja en configuraciones Apple de gama alta para inferencia privada sin conexión.
- Evaluación de modelos multimodales en local: la torre de visión en BF16 permite experimentar con tareas imagen-texto en hardware Apple, aunque el rendimiento específico de visión no está documentado.

## Benchmarks y rendimiento

Calidad frente a la release BF16 (Wikitext-2, 36 ventanas de 8.192 tokens, 294.876 posiciones):

| Metrica | BF16 (referencia) | HINT4v1 (este pack) |
|---|---:|---:|
| KLD media ± SE | referencia | 0,039902 ± 0,000900 |
| Coincidencia top-1 ± SE | referencia | 92,077 ± 0,126 % |
| Ratio PPL ± SE | referencia | 1,000231 ± 0,000700 |
| KLD p99 | referencia | 0,434170 |
| PPL | 6,730049 | 6,731602 |

Velocidad en la celda de codigo estandar (M5 Ultra 512 GB, mlx-serve, DFlash2, greedy, seed 1234, max_tokens 1.024):

| Prompt | Prefill (tok/s) | Decode (tok/s) | TTFT (s) | Tiempo total (s) | Tokens por ronda de verificacion | Memoria pico (GB) |
|---|---:|---:|---:|---:|---:|---:|
| p01 | 19.284,7 | 222,31 | 0,93 | 5,53 | 2,91 | 90,6 |
| p14 | 19.195,5 | 244,32 | 0,93 | 5,12 | 3,34 | 90,6 |
| p21 | 19.249,8 | 263,75 | 0,93 | 4,81 | 3,62 | 90,6 |
| Media | 19.243,3 | 243,46 | 0,93 | 5,15 | 3,29 | 90,6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El barrido de 1K a 128K está en progreso según la model card.

## Requisitos de hardware

- VRAM/memoria estimada: 90,6 GB de pico de memoria del proceso servidor en la configuración medida (M5 Ultra, contexto 32K, DFlash2). El repo ocupa 100 GB en disco y 63,4 GB el pack en disco.
- GPU recomendadas: Apple M5 Ultra con 512 GB de memoria unificada (configuración de referencia). El pack depende de las unidades matriciales int8 (NAX) de GPUs Apple de clase M5.
- GPU consumer: no cabe en GPUs consumer convencionales (RTX 4090 con 24 GB, etc.) por el tamaño del modelo. En Apple, requiere configuraciones de memoria unificada muy alta (M5 Ultra).
- Opciones de despliegue: mlx-serve con el plugin `qwen4_hint8` y el drafter DFlash2. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: prefill de 19.243 tok/s, decode de 243,46 tok/s, TTFT de 0,93 s y 3,29 tokens por ronda de verificación en la celda de 17,7K tokens sobre M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 40,58B totales | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-HINT4 (este pack) | 40,58B totales | 32.768 (usado en benchmarks) | safetensors HINT8v1 + HINT4v1 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-HINT8v1 | no disponible | no disponible | safetensors HINT8v1 | Apache 2.0 | Hugging Face (referenciado en la model card) |

No se dispone de datos de benchmarks estándar para comparar el rendimiento de tareas con alternativas de otros fabricantes. La comparación directa disponible es frente al BF16 del mismo modelo base (KLD 0,0399, top-1 92,08 %).

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KLD media de 0,0399 y p99 de 0,434 frente a BF16, con un 7,9 % de posiciones donde el token top-1 difiere de la referencia.
- El pack está diseñado específicamente para mlx-serve y GPUs Apple M5 con unidades NAX; no es portable a vLLM, llama.cpp u otros runtimes sin conversión.
- El requisito de memoria (90,6 GB de pico) limita el despliegue a estaciones Apple de gama muy alta; no es viable en GPUs consumer.
- La model card está incompleta: la sección de GPTQ se corta y el barrido de contexto 1K-128K está marcado como en progreso.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación del modelo base.
- El soporte de tool calling y de agentes multi-paso no está confirmado explícitamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que implica ausencia de validación comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B en su repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- mlx-serve: https://github.com/ddalcu/mlx-serve
- Tarjeta de rendimiento 16K: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4/resolve/main/assets/hint-16k-card.png
- Tarjeta de calidad KLD: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4/resolve/main/assets/hint-kld-card.png
