# vikassridhar/Hy4.1-Flash-EXL3-TP2-DGX-Spark

## Resumen

Hy4.1-Flash-EXL3-TP2-DGX-Spark es un repositorio de código de inferencia experimental publicado por el usuario vikassridhar sobre el checkpoint cuantizado Xylolabs/Hy4.1-flash-EXL3-4.0bpw. No es un modelo entrenado desde cero ni un checkpoint nuevo: es un paquete de scripts y utilidades que permite ejecutar Hy4.1 Flash (un modelo de la familia Hy4.1, presumiblemente DeepSeek-V4.1-Flash según las referencias del benchmark) en dos nodos NVIDIA DGX Spark con GPU GB10, mediante tensor parallelism (TP2), cuantización EXL3 de 4,0 bits por peso y decodificación especulativa con capas draft DFly.

El objetivo es demostrar que un modelo grande cuantizado a 4 bpw puede servirse de forma distribuida entre dos GPUs GB10 (cada una con memoria unificada y arquitectura ARM64), con partición de canales MLP y MoE vía NCCL, streaming de tablas Engram desde almacenamiento local con caché de 512 MB y proyecciones MLA empaquetadas en FP16. El repositorio no incluye el checkpoint fusionado: el usuario debe descargar el checkpoint EXL3 completo en cada nodo y un fichero adicional de pesos draft del modelo donante orcarouter/Hy4.1-flash-abliterated-NVFP4.

Es relevante ahora porque documenta un caso práctico de despliegue de un modelo de contexto millón (1.048.576 tokens) en hardware de escritorio de gama alta, con mediciones reales de throughput (25–33 tok/s agregados, hasta 54,88 tok/s en prompts concretos) y advertencias explícitas sobre la falta de equivalencia bit a bit con la decodificación greedy sin especulación. La licencia del repositorio y del modelo base no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MLA (multi-head latent attention), capas MLP y MoE; decodificación especulativa con capas draft DFly |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE, sin datos de activación) |
| Longitud de contexto | 1.048.576 tokens (incluida la respuesta); máximo de salida 65.536 tokens |
| Tipos de cuantizacion | EXL3 4,0 bpw (pesos del target); NVFP4 en el donante (no usado para el target); proyecciones MLA en FP16 empaquetado |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (EXL3); fichero extra `model-extra-00001-of-00001.safetensors` del donante |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: redistribuye código de inferencia experimental que ejecuta el checkpoint Xylolabs/Hy4.1-flash-EXL3-4.0bpw sobre dos nodos DGX Spark con GPU GB10. La arquitectura subyacente es un transformer con atención MLA (multi-head latent attention), capas MLP y capas MoE. La inferencia usa ExLlamaV3 y reparte los canales MLP y MoE entre los dos rangos mediante NCCL (tensor parallelism TP2). Las tablas Engram se transmiten en streaming desde almacenamiento local con una caché de 512 MB, y las proyecciones MLA se implementan con kernels CUDA propios empaquetados en FP16.

La decodificación especulativa emplea capas draft extraídas del modelo donante orcarouter/Hy4.1-flash-abliterated-NVFP4 (solo el fichero `model-extra-00001-of-00001.safetensors`, 91 tensores DFly disjuntos verificados por `view.py`). El target verifica hasta cuatro tokens draft a la vez; el rango 0 difunde las decisiones draft y greedy, y el servidor compara los resultados finales antes de completar cada petición. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, porque el repositorio no documenta el entrenamiento del modelo base.

## Capacidades

- Generación de texto en streaming mediante una única petición HTTP, con temperatura fija a 0 (greedy) y sin modo thinking.
- Contexto de hasta 1.048.576 tokens de entrada más salida, con máximo de 65.536 tokens generados por respuesta.
- Decodificación especulativa con verificación de hasta cuatro tokens draft por paso.
- Recuperación exacta en contexto largo: se reporta una prueba de recuperación exacta a 32.768 tokens superada y la recuperación de tres códigos sintéticos a 524.288 y 1.048.512 tokens de entrada.
- Inferencia distribuida en tensor parallelism sobre dos GB10 con comunicación NCCL.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de visión, audio ni agentes multi-paso documentadas.
- Capacidades multilingües: no disponibles en la información proporcionada (el benchmark incluye un prompt de traducción, pero no se documenta cobertura de idiomas).

## Casos de uso

- Evaluación de despliegues de contexto millón en hardware de escritorio: el repositorio sirve para medir latencia de prefill (751, 1.104 y 1.182 tok/s estimados para 2K, 8K y 32K) y throughput de decodificación en dos GB10 antes de comprometer infraestructura mayor.
- Procesamiento de documentos muy largos con recuperación exacta: con 1.048.576 tokens de contexto y una prueba de recuperación exacta superada a 32.768 tokens, es adecuado para tareas de extracción de datos concretos en corpus extensos, siempre que se acepte temperatura 0 y ausencia de thinking.
- Generación de código en modo greedy: los prompts de código del benchmark (fecha ISO en Python, 413 tokens, 47,52 tok/s con 295 tokens draft aceptados) muestran que la especulación es especialmente eficaz en tareas de código estructurado.
- Traducción automática de un solo turno: el prompt de traducción del benchmark alcanzó 34,42 tok/s con 309 tokens draft aceptados sobre 512 generados, lo que lo hace viable para traducción por lotes sin concurrencia.
- Investigación sobre decodificación especulativa: el repositorio permite estudiar la tasa de aceptación de draft por tipo de tarea (desde 142/332 en descripción de arranque hasta 368/489 en aritmética) y comparar con la línea base greedy.
- Laboratorio de cuantización EXL3 a 4 bpw: sirve para validar la calidad y el rendimiento de EXL3 frente a otras cuantizaciones en un modelo MoE con MLA, aunque no como referencia bit a bit.
- Benchmarking reproducible de servidores de inferencia: incluye `benchmark.py` con clientes fijados por SHA-256 (MiaAI-Lab y TonyD2Wild) para comparar throughput de decode y prefill entre configuraciones.

## Benchmarks y rendimiento

Resultados medidos por el autor en 2 × GB10 con servidor caliente (streaming, concurrencia 1):

| Metrica | Valor |
|---|---|
| Mia essay, mediana decode | 25,08 tok/s |
| Mia essay, mediana primer token | 0,25 s |
| Tony agregado mixto | 33,20 tok/s sobre 2.602 tokens |
| Tony mediana convencional | 31,49 tok/s |
| Tony mediana script (upper middle) | 34,42 tok/s |
| Prefill estimado 2K (1.990 tokens reales) | 751 tok/s |
| Prefill estimado 8K (7.880 tokens reales) | 1.104 tok/s |
| Prefill estimado 32K (31.430 tokens reales) | 1.182 tok/s |

Desglose por prompt Tony:

| Prompt | Tokens salida | Draft aceptados | Primer token (s) | Decode tok/s |
|---|---:|---:|---:|---:|
| Fecha ISO en Python | 413 | 295 | 0,261 | 47,52 |
| Nevera | 481 | 250 | 0,235 | 28,57 |
| Propinas retail | 375 | 159 | 0,244 | 24,57 |
| Aritmética de tren | 489 | 368 | 1,091 | 54,88 |
| Descripción de arranque | 332 | 142 | 0,258 | 23,73 |
| Traducción | 512 | 309 | 0,255 | 34,42 |

No se reportan resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son mediciones del autor, no de los autores del modelo.

## Requisitos de hardware

- Dos nodos NVIDIA DGX Spark con GPU GB10 (ARM64), cada uno con su propio espacio NVMe local y una copia del checkpoint EXL3 completo.
- Memoria: no se indica VRAM exacta; el checkpoint EXL3 a 4,0 bpw se descarga completo en cada nodo y las tablas Engram se sirven en streaming con caché de 512 MB.
- No cabe en una sola GPU consumer: requiere dos GB10 con tensor parallelism TP2 y NCCL.
- Imagen de desarrollo ARM64 compatible aportada por el usuario; el contenedor probado no está alojado en el repositorio.
- Despliegue mediante ExLlamaV3 con extensiones CUDA compiladas por `prepare.sh` en cada nodo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 23,73–54,88 tok/s de decode según prompt; 25,08 tok/s de mediana en el ensayo Mia; prefill de 751 a 1.182 tok/s estimados entre 2K y 32K.
- Latencia de primer token: 0,235–0,261 s en la mayoría de prompts; 1,091 s en el prompt de aritmética de tren.
- Límites del servidor: cuerpo HTTP máximo de 16 MiB, una petición simultánea, sin autenticación ni TLS.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este repositorio con alternativas equivalentes. La información proporcionada no incluye parámetros totales, benchmarks académicos ni licencia del modelo base, por lo que cualquier comparación con otros modelos de la familia Hy4.1 o con despliegues EXL3 alternativos sería especulativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-EXL3-TP2-DGX-Spark | no disponible | 1.048.576 | 25–33 tok/s agregados en 2 × GB10 | no disponible | Hugging Face (repo público) |
| Xylolabs/Hy4.1-flash-EXL3-4.0bpw | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| orcarouter/Hy4.1-flash-abliterated-NVFP4 | no disponible | no disponible | no disponible | no disponible (gated) | Hugging Face (acceso restringido) |

## Limitaciones y advertencias

- Es código de inferencia experimental, no un checkpoint ni un servidor de producción multiusuario: una sola petición a la vez, sin autenticación, sin TLS y sin tool calling.
- Temperatura fija a 0 y sin modo thinking; no hay control de sampling.
- Advertencia de corrección del propio autor: el acuerdo entre rangos TP no reproduce la decodificación no especulativa. En dos ensayos internos de ocho prompts, solo 1/8 completaciones coincidió exactamente con la línea base greedy, y la propia línea base varió al repetirse. No debe usarse como referencia bit a bit.
- Las pruebas de contexto largo (recuperación de tres códigos a 524.288 y 1.048.512 tokens) no constituyen una evaluación amplia de calidad ni un benchmark de prefill en frío; un millón de tokens puede tardar muchos minutos.
- El fichero draft proviene de un modelo donante con acceso restringido (gated) y requiere aceptar licencias y autenticación previa con `hf auth login`; sus pesos NVFP4 no se usan.
- Los puertos HTTP y distribuidos deben mantenerse en una red aislada y de confianza; una petición ocupada puede retrasar los health checks.
- Los logs en bruto pueden contener hostnames locales, URLs y texto generado; revisar antes de compartirlos.
- Licencia del repositorio y del modelo base no disponibles: no se puede confirmar el uso comercial.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible, aunque al ser un modelo generativo sin modo thinking y a temperatura 0, el riesgo de alucinación persiste.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vikassridhar/Hy4.1-Flash-EXL3-TP2-DGX-Spark
- Checkpoint target EXL3: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw/tree/64ce14a20b3bf5836e819db0b2cc232310eef619
- Modelo donante draft (gated): https://huggingface.co/orcarouter/Hy4.1-flash-abliterated-NVFP4
- Fichero extra del donante: https://huggingface.co/orcarouter/Hy4.1-flash-abliterated-NVFP4/blob/73349a24c5c7e87dda50c89bf4e964286946cc2c/model-extra-00001-of-00001.safetensors
- Cliente de benchmark MiaAI-Lab: https://raw.githubusercontent.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks/1035d447827b390a0c5e188dbb744d1b74265940/tools/bench.py
- Cliente de benchmark TonyD2Wild: https://raw.githubusercontent.com/tonyd2wild/Inkling-2-Mini-NVFP4-DGX-Spark/2fe0eb57429013c0ccb1c6535339ae61a9e44d9a/bench/bench_decode.py
