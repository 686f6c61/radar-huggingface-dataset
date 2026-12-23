# netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit

## Resumen

Nemotron-Labs Dory 2.0 4B es un modelo de lenguaje de 4.000 millones de parámetros desarrollado por NVIDIA Labs, con una arquitectura poco habitual: un bloque compartido de 24 capas que se ejecuta de una a cuatro veces por cada token (modelo "looped" o recurrente). Esta build concreta, publicada por NetProjects (Paris Michalas) y no afiliada a NVIDIA, es una cuantización a 8 bits en formato MLX optimizada para Apple Silicon, derivada del checkpoint oficial en BF16.

El modelo combina capas recurrentes Gated DeltaProduct con seis capas de atención, lo que le permite validar contextos de hasta 256K tokens. Su rasgo diferencial es que el número de bucles es un hiperparámetro de inferencia: no cambia los pesos, sino que permite intercambiar velocidad por precisión en tiempo de ejecución. NVIDIA reporta mejoras sustanciales al aumentar los bucles (por ejemplo, de 74,8 a 94,6 en AIME25 entre 1 y 4 bucles).

Es relevante ahora porque demuestra que un modelo de 4B puede alcanzar resultados competitivos en razonamiento matemático y tareas de agentes (65,5 en SWE-bench Verified con 4 bucles) sin necesidad de escalar parámetros, y porque la build MLX hace viable su ejecución local en Macs con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con bloque recurrente ("looped"): 24 capas compartidas, mezcla de capas recurrentes Gated DeltaProduct y 6 capas de atención |
| Parametros totales | 4B (según denominación del modelo; recuento no verificado en la información disponible) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | Hasta 256K tokens validados por NVIDIA |
| Tipos de cuantizacion | 8 bits (esta build); el proyecto ofrece también 6 bits, BF16 y GGUF |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (etiqueta `license: other` en Hugging Face) |
| Formato de pesos | safetensors (MLX), con código custom (`dory2.py`) incluido en el repo |

## Arquitectura y entrenamiento

Dory 2.0 emplea un diseño de bloques recurrentes en el que un único conjunto de 24 capas se aplica entre una y cuatro veces por token. Dentro de ese bloque, las capas combinan mecanismos recurrentes Gated DeltaProduct con seis capas de atención estándar, una configuración híbrida que busca reducir el coste de atención en contextos largos manteniendo capacidad de recuperación de información. El número de bucles se configura en inferencia mediante `n_recurrent_loops` o la variable de entorno `DORY2_LOOPS`, sin modificar los pesos.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se indica que el modelo "piensa antes de responder" por defecto (modo de razonamiento con etiquetas think) y que soporta tool calling. La build MLX de NetProjects ha sido validada contra el BF16 original: en float32 elige el mismo siguiente token en todas las posiciones comparadas a 1, 2 y 4 bucles, con una KL de aproximadamente 0,000001. Respecto al BF16, esta build de 8 bits coincide en el 98,3% de los siguientes tokens con una KL de 0,0015 sobre 8.192 posiciones de documentos y código no usados en la cuantización.

## Capacidades

- Generación de texto conversacional con modo de razonamiento activado por defecto (etiquetas think), desactivable mediante `enable_thinking: false`.
- Razonamiento matemático avanzado: AIME25, AIME26, IMO-AnswerBench y GPQA con resultados que escalan con el número de bucles.
- Generación y edición de código: LiveCodeBench v6, SciCode y SWE-bench Verified.
- Tool calling / function calling: las llamadas se devuelven en el campo `tool_calls` del servidor compatible con OpenAI de `mlx_lm`.
- Capacidades de agente y razonamiento multi-paso: evaluado en Terminal-Bench 2.1, τ³-Banking y GDPval.
- Seguimiento de instrucciones: IFBench.
- Contexto largo: hasta 256K tokens validados, con evaluación AA-LCR.
- Ajuste de precisión/velocidad en tiempo de ejecución mediante el número de bucles (1 a 4).
- Modo de caché KV reducido (`DORY2_KV_CACHE=last_loop`) para mantener el consumo de memoria de caché al nivel de 1 bucle independientemente del número de bucles.

## Casos de uso

- Asistente de programación local en Mac: con 4 bucles alcanza 65,5 en SWE-bench Verified y 77,4 en LiveCodeBench v6, por lo que puede resolver tareas de edición de código en un flujo de trabajo con tool calling ejecutado íntegramente en Apple Silicon.
- Agente de terminal automatizado: Terminal-Bench 2.1 (30,8 con 3 bucles) indica capacidad para operar herramientas de línea de comandos en tareas multi-paso; se desplegaría con `mlx_lm.server` y `DORY2_LOOPS=3` o 4.
- Tutor o resolutor matemático: AIME25 de 94,6 con 4 bucles permite usar el modelo para resolver y explicar problemas de competición, aprovechando el modo de razonamiento por defecto.
- Atención al cliente con contexto largo: la ventana de 256K tokens permite mantener conversaciones multi-turno con historial extenso o documentación adjunta; el modo `last_loop` de caché KV controla el consumo de memoria.
- Procesamiento de documentos largos: 73,0 en AA-LCR con 4 bucles lo hace adecuado para preguntas y respuestas sobre documentos extensos, con la ventaja de ejecutarse localmente sin enviar datos a la nube.
- Prototipado rápido en portátiles: con 1 bucle y 111 tok/s en un M5 Max, sirve para iterar sobre prompts y flujos de agente antes de pasar a 3-4 bucles para la versión final.
- Servidor local compatible con OpenAI: `mlx_lm.server` expone una API compatible con OpenAI con campos separados para razonamiento y tool calls, lo que facilita integrarlo en aplicaciones existentes sin cambiar el cliente.

## Benchmarks y rendimiento

Resultados publicados por NVIDIA para el modelo BF16 (recogidos en la model card de esta build):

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

Métricas de la cuantización de esta build frente al BF16 (medidas en un MacBook Pro M5 Max de 128 GB, 23 de diciembre de 2026):

| Build | Descarga | Mismo siguiente token que BF16 | KL vs BF16 | Velocidad 1/2/4 bucles (tok/s) | Memoria pico |
|---|---|---|---|---|---|
| 6 bits | 3,41 GB | 96,3% | 0,0058 | 128 / 88 / 54 | 4,1 GB |
| 8 bits (esta build) | 4,39 GB | 98,3% | 0,0015 | 111 / 77 / 48 | 5,1 GB |
| BF16 | 8,25 GB | referencia | referencia | 64 / 46 / 29 | 8,9 GB |

## Requisitos de hardware

- Memoria pico medida para esta build de 8 bits: 5,1 GB en un MacBook Pro M5 Max (128 GB), según la model card.
- Descarga del repositorio: 4,39 GB.
- Diseñada específicamente para Apple Silicon mediante MLX; no se proporcionan requisitos para GPU NVIDIA u otros aceleradores.
- Velocidad medida en M5 Max: 111 tok/s con 1 bucle, 77 tok/s con 2 y 48 tok/s con 4 (una petición generando 128 tokens).
- La build de 6 bits reduce la memoria pico a 4,1 GB y la de BF16 la eleva a 8,9 GB, lo que permite ajustar según la memoria unificada disponible.
- Opciones de despliegue: `mlx-lm==0.32.2` (CLI `mlx_lm.generate` y servidor `mlx_lm.server` compatible con OpenAI), con `--trust-remote-code` obligatorio para cargar `dory2.py`. Existe también una build GGUF para llama.cpp (1,83 a 4,39 GB).
- Muestreo recomendado por NVIDIA: temperature 1.0 y top_p 0.95.

## Comparativa con modelos similares

La model card de NVIDIA incluye una tabla completa que compara Dory 2.0 con Qwen3.5 y Gemma, pero los resultados de esos modelos no están incluidos en la información disponible. La comparativa siguiente se limita a las builds del propio proyecto:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dory 2.0 4B MLX 8 bits (esta build) | 4B | 256K | openmdw-1.1 | Hugging Face, MLX |
| Dory 2.0 4B MLX 6 bits | 4B | 256K | openmdw-1.1 | Hugging Face, MLX |
| Dory 2.0 4B MLX BF16 | 4B | 256K | openmdw-1.1 | Hugging Face, MLX |
| Dory 2.0 4B GGUF | 4B | 256K | openmdw-1.1 | Hugging Face, llama.cpp |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La licencia es `openmdw-1.1` (etiqueta `other` en Hugging Face); conviene revisar los términos completos en https://openmdw.ai/license/1-1/ antes de un uso comercial.
- Build no oficial: creada por NetProjects (Paris Michalas), sin afiliación con NVIDIA. No cuenta con el respaldo del desarrollador original del modelo.
- Los idiomas soportados no están documentados en la información disponible.
- Los benchmarks publicados corresponden al modelo BF16 de NVIDIA; esta build de 8 bits coincide en el 98,3% de los siguientes tokens, por lo que puede haber pequeñas desviaciones respecto a los números reportados.
- El modo de razonamiento está activado por defecto, lo que incrementa el número de tokens generados y la latencia si no se desactiva explícitamente.
- El número de bucles afecta a la latencia por token: pasar de 1 a 4 bucles reduce la velocidad de 111 a 48 tok/s en el hardware medido.
- Requiere `--trust-remote-code` para cargar código personalizado (`dory2.py`), lo que implica ejecutar código del repositorio.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de calibración o tasas de alucinación.
- No se documentan sesgos conocidos en la información disponible.
- El alcance del recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Build MLX 8 bits: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Build MLX 6 bits: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Build MLX BF16: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-bf16
- Build GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-GGUF
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com
