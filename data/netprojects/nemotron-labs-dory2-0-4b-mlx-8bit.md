# netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit

## Resumen

Nemotron-Labs-Dory2.0-4B-MLX-8bit es una construcción cuantizada en 8 bits (formato MLX) del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por netprojects (Paris Michalas) para su ejecución en macOS con Apple Silicon. Se trata de un modelo de lenguaje de 4.000 millones de parámetros con arquitectura "looped" (con bucles recurrentes): comparte un bloque de 24 capas que se recorre entre 1 y 4 veces por token, lo que permite intercambiar velocidad por precisión sin cambiar de checkpoint. El modelo base lo desarrolla NVIDIA Labs y está optimizado para razonamiento y llamadas a herramientas.

La relevancia de esta versión concreta reside en su relación entre fidelidad y tamaño: el paquete pesa 4,39 GB y, según el autor, reproduce el siguiente token del modelo BF16 en el 98,3 % de las posiciones evaluadas, con una divergencia KL de 0,0015. Incluye una implementación MLX propia (dory2.py) que requiere `trust_remote_code`, y admite `mlx_lm` y `mlx-serve` en Apple Silicon. Soporta contexto validado de hasta 256K tokens y búsqueda en profundidad mediante un modo de razonamiento activado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con bloques recurrentes (looped): capas Gated DeltaProduct más 6 capas de atención; bloque compartido de 24 capas repetido de 1 a 4 veces |
| Parametros totales | 4B (según denominación del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens (validado por NVIDIA) |
| Tipos de cuantizacion | 8 bits (MLX); el ecosistema incluye además builds en 6 bits, bf16 y GGUF |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (https://openmdw.ai/license/1-1/) |
| Formato de pesos | MLX (safetensors) con código personalizado (`dory2.py`, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

Dory 2.0 utiliza una arquitectura looped en la que un bloque de 24 capas —compuesto por capas recurrentes Gated DeltaProduct combinadas con seis capas de atención— se ejecuta de una a cuatro veces por token. Este diseño permite que un único conjunto de pesos ajuste su capacidad computacional en tiempo de inferencia mediante el parámetro `n_recurrent_loops` (de 1 a 4), sin necesidad de descargar un segundo modelo. NVIDIA ha validado contextos de hasta 256K tokens.

El modelo está orientado al razonamiento y a la ejecución de herramientas: piensa antes de responder por defecto y soporta tool calling. Según el autor de esta build, NVIDIA reporta que con más bucles el modelo razona mejor y genera menos tokens para completar la tarea; en concreto, a cuatro bucles obtiene 94,6 en AIME25 y 65,5 en SWE-bench Verified. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Esta build MLX, realizada por Paris Michalas, replica con fidelidad el comportamiento del checkpoint BF16: ejecutada en float32 elige el mismo siguiente token en todas las posiciones comparadas.

## Capacidades

- Generación de texto, razonamiento matemático avanzado y resolución de problemas de competición (AIME25, AIME26, GPQA, IMO-AnswerBench).
- Razonamiento de tipo "thinking" activado por defecto, exportado en el campo `reasoning`; se puede desactivar con `enable_thinking: false`.
- Soporte de tool calling / function calling, con llamadas devueltas en el campo `tool_calls`; el autor confirma que funciona en esta build.
- Capacidad para agentes y tareas de múltiples pasos (τ³-Banking, Terminal-Bench 2.1, SWE-bench Verified).
- Elección del número de bucles (1 a 4) para intercambiar velocidad por precisión; el número de bucles no altera los pesos.
- Modo de caché KV optimizado (`last_loop`) que mantiene la memoria de caché en el tamaño equivalente a 1 bucle independientemente del número de bucles.
- Idiomas: no disponible.

## Casos de uso

- Razonamiento matemático y científico en local: el modelo alcanza 94,6 en AIME25 y 75,6 en GPQA a cuatro bucles, por lo que puede utilizarse en un Mac para resolver problemas de competición y de física sin enviar datos a la nube.
- Automatización de tareas de conocimiento (GDPval): con 4 bucles obtiene 943 de Elo, lo que lo hace adecuado para flujos de trabajo administrativos y análisis de documentos de forma local.
- Integración como agente de terminal y operaciones: Terminal-Bench 2.1 (30,8 a 3 bucles) y τ³-Banking (20,0 a 3 bucles) indican uso en pipelines agenticos de automatización de tareas en sistemas.
- Llamadas a herramientas en aplicaciones macOS: el backend `mlx_lm.server` expone una API compatible con OpenAI, permitiendo integrar el modelo en flujos que requieran `tool_calls` con contexto largo (hasta 256K tokens).
- Asistente de código fuera de línea: aunque SWE-bench Verified se reporta en 65,5 a 4 bucles (dato de NVIDIA en el checkpoint base), el modelo puede usarse en editor local para refactorización y generación de pruebas, aceptando la penalización de latencia.
- Pruebas y desarrollo de agentes con presupuesto de memoria limitado: la combinación de 8 bits (5,1 GB de memoria pico) y la caché `last_loop` permite desplegar un modelo de razonamiento con ventana muy larga en un MacBook.
- Evaluación comparativa de cuantizaciones: los datos de fidelidad (98,3 % de coincidencia de siguiente token, KL 0,0015) permiten usar esta build como referencia frente a 6 bits o GGUF en estudios de degradación por cuantización.

## Benchmarks y rendimiento

| Benchmark | 1 loop | 2 loops | 3 loops | 4 loops |
|---|---|---|---|---|
| GDPval (Elo) | 651 | 878 | 941 | 943 |
| τ³-Banking | 10,7 | 18,4 | 20,0 | 19,7 |
| Terminal-Bench 2.1 | 14,5 | 25,8 | 30,8 | 30,1 |
| HLE | 8,5 | 13,7 | 15,7 | 15,8 |
| GPQA | 65,7 | 72,5 | 74,6 | 75,6 |
| AIME25 | 74,8 | 91,4 | 93,2 | 94,6 |
| AIME26 | 72,8 | 89,6 | 91,4 | 93,4 |
| IMO-AnswerBench | 59,2 | — | — | — |

Datos reproducidos de la model card de NVIDIA. La tabla original aparece truncada en IMO-AnswerBench; no se dispone de más valores.

Métricas de fidelidad de esta build (respecto a BF16, a 2 bucles):

| Métrica | Valor |
|---|---|
| Coincidencia de siguiente token con BF16 | 98,3 % |
| Divergencia KL frente a BF16 | 0,0015 |
| Comparativa 6 bits | 96,3 % / 0,0058 |
| Comparativa bf16 | referencia / referencia |

## Requisitos de hardware

- Memoria pico de esta build: 5,1 GB (frente a 4,1 GB en 6 bits y 8,9 GB en bf16), medida en un MacBook Pro M5 Max.
- Descarga del repositorio: 4,39 GB.
- Rendimiento en Apple Silicon M5 Max (una petición, 128 tokens generados): 111 tok/s a 1 bucle, 77 tok/s a 2 bucles y 48 tok/s a 4 bucles. En 6 bits: 128 / 88 / 54 tok/s; en bf16: 64 / 46 / 29 tok/s.
- GPU: exclusivamente Apple Silicon (M-series); no es compatible de forma nativa con A100, H100 ni RTX 4090, que deberían usar los formatos MLX alternativos, GGUF o el modelo BF16 original.
- Opciones de despliegue: `mlx-lm` (0.32.2 o superior) con `--trust-remote-code`, `mlx_lm.generate`, `mlx_lm.server` (API compatible con OpenAI) y `mlx-serve` (desde la integración de la PR #2053, con inicio a 2 bucles configurable de 1 a 4). Existe además una build GGUF para llama.cpp.
- Ajuste de bucle: variable de entorno `DORY2_LOOPS` en CLI y servidores; `model_config={"n_recurrent_loops": N}` en Python; `DORY2_KV_CACHE=last_loop` para reducir memoria de caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Dory2.0-4B-MLX-8bit (esta build) | 4B | 256K | AIME25 94,6 y TC 98,3 % de fidelidad a BF16 (4 bucles; fidelidad a 2 bucles) | openmdw-1.1 | Hugging Face (MLX, Apple Silicon) |
| Nemotron-Labs-Dory2.0-4B-MLX-6bit | 4B | 256K | AIME25 94,6/idéntico base; 96,3 % de fidelidad, KL 0,0058; 3,41 GB | openmdw-1.1 | Hugging Face (MLX) |
| Nemotron-Labs-Dory2.0-4B-MLX-bf16 | 4B | 256K | Referencia; 8,25 GB, 64 tok/s a 1 bucle | openmdw-1.1 | Hugging Face (MLX) |
| Nemotron-Labs-Dory2.0-4B-GGUF | 4B | 256K | Formato para llama.cpp; 1,83–4,39 GB | openmdw-1.1 | Hugging Face (GGUF) |

No se dispone en la información proporcionada de comparaciones con modelos de otros proveedores.

## Limitaciones y advertencias

- Fidelidad cuantizada: se produce una degradación no nula respecto a BF16 (98,3 % de coincidencia de siguiente token y KL de 0,0015), con mayor riesgo de desviación en secuencias largas o contextos de 256K tokens.
- Memoria de caché: sin la opción `last_loop`, la caché KV crece con el número de bucles; en contextos muy largos puede ser relevante.
- Latencia: cada bucle adicional reduce el rendimiento drásticamente (de 111 a 48 tok/s a 1 y 4 bucles en M5 Max); en tareas de larga duración el coste por token puede ser alto.
- Datos de benchmarks y rendimiento: proceden de la model card de NVIDIA para el modelo base y de mediciones del autor en una sola máquina; no se han reproducido de forma independiente.
- Idiomas y sesgos: no se dispone de información sobre los idiomas soportados ni de evaluaciones de sesgo; se recomienda validar el comportamiento lingüístico antes de usarlo en producción.
- Código personalizado: requiere `trust_remote_code=True` para cargar `dory2.py`; conviene revisar el código antes de ejecutarlo en entornos de producción.
- Licencia: openmdw-1.1; posee condiciones específicas que deben revisarse y no se debe asumir uso comercial sin verificar los términos.
- Alcance del recuento de parámetros: el autor advierte que el recuento sin verificar no debe usarse para inferir el tamaño de los pesos ni la VRAM; los valores de memoria pico reportados son los medidos.
- Afiliación: esta build no está afiliada a NVIDIA; el modelo base y la arquitectura son propiedad de NVIDIA Labs.
- Plataforma: solo Apple Silicon; no puede desplegarse directamente en GPUs NVIDIA u otras plataformas sin emplear otros formatos.

## Enlaces

- https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-bf16
- https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-GGUF
- https://openmdw.ai/license/1-1/
- https://netprojects.com
- https://github.com/ddalcu/mlx-serve
- https://github.com/ddalcu/mlx-serve/pull/2053
