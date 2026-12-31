# netprojects/Nemotron-Labs-Dory2.0-4B-MLX-bf16

## Resumen
Nemotron-Labs Dory 2.0 4B es un modelo de lenguaje de 4.000 millones de parámetros desarrollado por NVIDIA con una arquitectura "looped": un bloque compartido de 24 capas que se ejecuta entre una y cuatro veces por token. Esta construcción permite que un único checkpoint ajuste el equilibrio entre velocidad y precisión en tiempo de inferencia, sin necesidad de cargar un segundo modelo. Combina capas recurrentes Gated DeltaProduct con seis capas de atención y NVIDIA ha validado contextos de hasta 256.000 tokens.

La versión aquí documentada es un build comunitario de MLX en bf16 para Apple Silicon, publicado por netprojects (Paris Michalas, sin afiliación con NVIDIA). Mantiene los pesos bf16 originales y sirve como referencia para los otros builds cuantizados del mismo autor (6-bit, 8-bit y GGUF). El modelo piensa antes de responder por defecto, soporta tool calling y razonamiento multi-paso.

Es relevante ahora porque demuestra que un modelo de 4B puede alcanzar 94,6 en AIME25 y 65,5 en SWE-bench Verified con cuatro bucles, resultados inhabituales en esa escala de parámetros, y porque el mecanismo de bucles configurables permite desplegar el mismo modelo para tareas rápidas (1 bucle) o exigentes (4 bucles) en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer recurrente "looped": bloque compartido de 24 capas ejecutado 1-4 veces por token; capas recurrentes Gated DeltaProduct + 6 capas de atención |
| Parámetros totales | 4B (según el nombre del modelo y la model card; recuento no verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens (validado por NVIDIA) |
| Tipos de cuantización | bf16 (este build); el autor publica además 8-bit, 6-bit y GGUF (1,83 a 4,39 GB) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (MLX); GGUF en build alternativo |

## Arquitectura y entrenamiento
Dory 2.0 emplea una arquitectura de bucle recurrente: un bloque de 24 capas compartido se aplica N veces (1 a 4) por cada token generado. Dentro del bloque se mezclan capas recurrentes Gated DeltaProduct, un tipo de mecanismo de estado lineal con compuertas, con seis capas de atención estándar. El número de bucles se fija al cargar el modelo mediante `DORY2_LOOPS` o `n_recurrent_loops`, y puede cambiarse entre peticiones con `set_loops`, reiniciando la caché de prompt. Existe una opción de caché reducida (`DORY2_KV_CACHE=last_loop`) que mantiene una sola caché de atención por capa para que el consumo de memoria no crezca con los bucles.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. El autor del build indica que NVIDIA reporta que, con más bucles, el modelo razona mejor y además genera menos tokens totales. El build de netprojects incluye una implementación propia de la arquitectura en `dory2.py` para mlx-lm (requiere `--trust-remote-code`); según el autor, ejecutada en float32 coincide token a token con llama.cpp sobre el GGUF BF16 de NVIDIA en 1, 2 y 4 bucles (KL ≈ 0,000001).

## Capacidades
- Generación de texto y razonamiento con modo "thinking" activado por defecto (se puede desactivar con `enable_thinking: false` en la configuración de la plantilla de chat); las etiquetas think encapsulan el razonamiento, que se devuelve en el campo `reasoning`.
- Razonamiento matemático avanzado: AIME25 94,6, AIME26 93,4 e IMO-AnswerBench 82,8 con 4 bucles.
- Generación y resolución de código: LiveCodeBench v6 77,4, SciCode 35,2 y SWE-bench Verified 65,5 con 4 bucles.
- Tool calling / function calling: soportado y verificado en este build (las llamadas se devuelven en `tool_calls`).
- Uso agéntico y razonamiento multi-paso: Terminal-Bench 2.1 30,1 y τ³-Banking 19,7 con 4 bucles.
- Seguimiento de instrucciones: IFBench 76,0 con 4 bucles.
- Contexto largo: 256K tokens validados, con AA-LCR 73,0 a 4 bucles.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: número de bucles configurable (1-4) para ajustar velocidad frente a precisión; caché de atención compacta con `last_loop`.

## Casos de uso
- Asistente de programación en local para Mac: con 4 bucles y hasta 256K tokens de contexto, el modelo puede resolver tareas tipo SWE-bench (65,5) y mantener repositorios enteros en contexto usando mlx-lm con tool calling.
- Agente de terminal y automatización de tareas: Terminal-Bench 2.1 de 30,1 con 4 bucles permite usarlo como agente que ejecuta comandos e interpreta salidas; la opción de 1 bucle sirve para pasos rápidos y 4 para planificación.
- Atención al cliente y flujos con herramientas: τ³-Banking (19,7) mide conversaciones con llamadas a APIs bancarias simuladas; el modelo puede gestionar diálogos multi-turno con tool calling a través de `mlx_lm.server` en modo compatible con OpenAI.
- Razonamiento matemático y tutoría STEM: AIME25 94,6 e IMO-AnswerBench 82,8 con 4 bucles son adecuados para resolución paso a paso de problemas de olimpiada y explicaciones con razonamiento visible en el campo `reasoning`.
- Análisis de documentos largos: los 256K tokens de contexto y AA-LCR 73,0 permiten resumir y responder preguntas sobre contratos, informes o bases de código extensas sin trocear.
- Prototipado de investigación en Apple Silicon: al ser un modelo "looped" con implementación MLX propia, sirve para estudiar el efecto del número de bucles en calidad y latencia con un único checkpoint (64/46/29 tok/s a 1/2/4 bucles en un M5 Max).
- Evaluación de conocimiento profesional: GDPval (Elo 943 a 4 bucles) indica utilidad en tareas de conocimiento tipo trabajo de oficina, como redacción de informes y análisis estructurado.

## Benchmarks y rendimiento
Datos de NVIDIA para el modelo BF16 base, reproducidos en la model card de este build:

| Benchmark | 1 bucle | 2 bucles | 3 bucles | 4 bucles |
|---|---|---|---|---|
| GDPval (Elo) | 651 | 878 | 941 | 943 |
| τ³-Banking | 10,7 | 18,4 | 20,0 | 19,7 |
| Terminal-Bench 2.1 | 14,5 | 25,8 | 30,8 | 30,1 |
| HLE | 8,5 | 13,7 | 15,7 | 15,8 |
| GPQA | 65,7 | 72,5 | 74,6 | 75,6 |
| AIME25 | 74,8 | 91,4 | 93,2 | 94,6 |
| AIME26 | 72,8 | 89,6 | 91,4 | 93,4 |
| IMO-AnswerBench | 59,2 | 76,6 | 81,4 | 82,8 |
| SciCode | 20,3 | 32,4 | 35,2 | 35,2 |
| LiveCodeBench v6 | 57,8 | 72,8 | 76,0 | 77,4 |
| SWE-bench Verified | 47,1 | 61,5 | 64,1 | 65,5 |
| IFBench | 67,0 | 72,7 | 75,3 | 76,0 |
| AA-LCR | 57,0 | 69,2 | 72,2 | 73,0 |

Métricas del build MLX medidas por el autor en un MacBook Pro M5 Max (128 GB) el 23 de diciembre de 2026:

| Build | Descarga | Mismo siguiente token vs bf16 | KL vs bf16 | Velocidad 1/2/4 bucles (tok/s) | Memoria pico |
|---|---|---|---|---|---|
| 6-bit | 3,41 GB | 96,3 % | 0,0058 | 128 / 88 / 54 | 4,1 GB |
| 8-bit | 4,39 GB | 98,3 % | 0,0015 | 111 / 77 / 48 | 5,1 GB |
| bf16 (este) | 8,25 GB | referencia | referencia | 64 / 46 / 29 | 8,9 GB |
| GGUF | 1,83-4,39 GB | no disponible | no disponible | no disponible | no disponible |

La comparación de precisión se hizo sobre 8.192 posiciones de documentos y código no usados en la creación de los builds, a 2 bucles.

## Requisitos de hardware
- VRAM/memoria unificada estimada: 8,9 GB de pico para este build bf16 (8,25 GB de descarga); 5,1 GB para el 8-bit; 4,1 GB para el 6-bit. La opción `DORY2_KV_CACHE=last_loop` mantiene la caché al tamaño de 1 bucle sea cual sea el número de bucles.
- Hardware objetivo: Macs con Apple Silicon mediante MLX. El autor midió con un MacBook Pro M5 Max de 128 GB; el modelo cabe en cualquier Mac con al menos ~10 GB de memoria unificada disponible en bf16, o ~5 GB con el build 6-bit.
- GPU no Apple: no disponible en esta build; para CUDA o CPU hay que usar el GGUF de netprojects con llama.cpp o los pesos originales de NVIDIA.
- Despliegue: `mlx-lm==0.32.2` (CLI `mlx_lm.generate` y servidor `mlx_lm.server` compatible con OpenAI), con `--trust-remote-code`. Alternativa: GGUF con llama.cpp.
- Latencia y throughput: 64 / 46 / 29 tok/s a 1 / 2 / 4 bucles en bf16 y 128 / 88 / 54 tok/s en 6-bit, para una petición generando 128 tokens en un M5 Max. Más bucles reducen la velocidad por token, aunque NVIDIA indica que el modelo suele necesitar menos tokens para terminar.
- Parámetros de muestreo recomendados por NVIDIA: temperatura 1,0 y top_p 0,95.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables de la misma categoría en la información disponible. Como referencia interna del propio autor, los builds cuantizados del mismo modelo (6-bit, 8-bit, GGUF) ofrecen el mismo comportamiento con menor memoria y mayor velocidad a costa de una pequeña pérdida de fidelidad (96,3 % y 98,3 % de coincidencia en el siguiente token frente a bf16).

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs Dory 2.0 4B (bf16, NVIDIA) | 4B | 256K | OpenMDW-1.1 | Hugging Face (nvidia) |
| Dory 2.0 4B MLX bf16 (este build) | 4B | 256K | OpenMDW-1.1 | Hugging Face (netprojects) |
| Dory 2.0 4B MLX 6-bit / 8-bit | 4B | 256K | OpenMDW-1.1 | Hugging Face (netprojects) |
| Dory 2.0 4B GGUF | 4B | 256K | OpenMDW-1.1 | Hugging Face (netprojects) |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta tasa concreta; el modo de razonamiento activado por defecto añade latencia y tokens de pensamiento antes de responder.
- Idiomas: la model card no indica qué idiomas soporta el modelo; no asumir cobertura multilingüe.
- Licencia: OpenMDW-1.1 (etiqueta `license: other` en Hugging Face); revisar los términos en https://openmdw.ai/license/1-1/ antes de uso comercial.
- Código personalizado: requiere `--trust-remote-code` porque el repo incluye `dory2.py`, implementación propia de la arquitectura; auditar el código antes de ejecutarlo en producción.
- Solo Apple Silicon: este build depende de MLX y no funciona en CUDA ni en CPU convencional; para otros entornos usar el GGUF o los pesos de NVIDIA.
- El número de bucles no cambia los pesos, pero cambiar de bucle entre peticiones exige reiniciar la caché de prompt.
- El recuento de parámetros de 4B procede del nombre del modelo y de la model card; no está verificado en el repo.
- Este build es de un tercero (netprojects) no afiliado a NVIDIA; para producción conviene contrastar con los pesos oficiales.

## Enlaces
- Build MLX bf16 (este repo): https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-bf16
- Modelo base de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Build MLX 6-bit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Build GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-GGUF
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Autor del build: https://netprojects.com
