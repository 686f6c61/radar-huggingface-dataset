# szymon-walczak/Qwen4-35B-A3B-NVFP4-ThinkingCap-Infernix

## Resumen

Qwen4-35B-A3B-NVFP4-ThinkingCap-Infernix es un artefacto de inferencia cuantizado en NVFP4 (W4A16) construido por el usuario szymon-walczak a partir del fine-tune bottlecapai/ThinkingCap-Qwen4-35B-A3B, que a su vez deriva de la familia Qwen4 de 35B de parámetros totales con 3B activos (arquitectura MoE). El modelo no se distribuye en un formato estándar de Hugging Face, sino como un volumen propietario (`.infernix`) asociado al motor de inferencia Infernix, escrito desde cero en C++/CUDA y orientado a hardware NVIDIA DGX Spark (GB10, sm_121a, 128 GB de memoria unificada).

El objetivo de este build es reducir la profundidad de razonamiento ("lower reasoning") para obtener un asistente más ágil en flujos agénticos y de uso de herramientas, sacrificando profundidad de pensamiento por latencia y respuesta. La model card reporta 94/100 en la suite rápida de tool-eval-bench v3.3.0 y 100% de recuperación en needle-in-a-haystack hasta ~1M tokens, con velocidades de ~6.600 t/s en prefill y ~200 t/s en decodificación a 16K de contexto sobre un único DGX Spark.

El repo ocupa 66,1 GB e incluye pesos NVFP4 con expertos enrutados, un borrador MTP (multi-token prediction) y un volumen de n-gramas necesario para la decodificación especulativa. Su relevancia actual radica en demostrar un pipeline alternativo de cuantización (rotated-Hadamard NVFP4) y serving para modelos MoE grandes en memoria unificada, aunque con dependencias fuertes de hardware y software muy concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, con borrador MTP y volumen de n-gramas para decodificación especulativa |
| Parametros totales | 35B (según el nombre del modelo; confirmado en el identificador 35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1.048.576 tokens (1M), configurado con `--max-context 1048576` |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos densos en NVFP4 con rotación Hadamard; variante opcional W4A4 con `-a4x`) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | Propietario `.infernix` (~22 GB) más volumen de n-gramas `.infernix.ngram` (~20 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B de parámetros totales con 3B activos y ventana de contexto de 1M tokens. El artefacto final no es un checkpoint estándar: se ha convertido con el conversor de Infernix (`fastq_rht16`) a pesos NVFP4 con rotación Hadamard en las capas densas y bancos fundidos de expertos enrutados. El repo incluye además un borrador MTP para decodificación especulativa y un volumen de n-gramas (~20 GB) que acelera la generación en prompts con repetición o estructura, y que es regenerable desde el checkpoint base. Existe una variante opcional W4A4 (`-a4x`) que aumenta el prefill un 8,5% y `pp2048` un 5,5% a costa de una deriva KL medida de 0,06–0,09 frente al build W4A16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base ThinkingCap o en Qwen4. La única innovación documentada a nivel de este artefacto es la cuantización NVFP4 con rotación Hadamard y el motor Infernix, que implementa decodificación especulativa combinada (MTP + n-gramas), caché KV en int8, caché de prefijos persistente en disco y un modo `--fast-path screened-lm-head` con estado GDN en fp16.

## Capacidades

- Generación de texto y razonamiento en modo "thinking reducido", diseñado para respuestas rápidas en lugar de razonamiento profundo.
- Capacidad multimodal: el fichero `.infernix` declara incluir "text + vision + MTP drafter".
- Tool calling y function calling, con soporte explícito de `--tolerant-tool-calls` en el servidor.
- Uso agéntico y razonamiento multi-paso, validado con las suites tool-eval-bench v3.3.0 (quick y hardmode).
- Recuperación en contexto largo: needle-in-a-haystack al 100% (20/20) en 4 tamaños de haystack × 5 profundidades, hasta ~1M tokens.
- Decodificación especulativa con aceptación del 72–94% según tipo de prompt (código, estructurado, relleno).
- Endpoint compatible con OpenAI (la model card menciona "OpenAI-compat", el texto se corta en ese punto).
- Multilingüismo: no disponible.

## Casos de uso

- Asistentes de uso de herramientas en producción: el modelo reporta 94/100 en la suite rápida de tool-eval-bench y soporte de llamadas tolerantes a errores, por lo que es adecuado para agentes que encadenan llamadas a APIs con múltiples pasos y necesitan respuestas rápidas (turno mediano de 0,8 s en la suite rápida).
- Analítica sobre documentos extensos: con 1M de contexto y 100% de recuperación en NIAH hasta ~1M tokens, permite hacer preguntas sobre repositorios de código, contratos o bases de conocimiento sin troceado ni RAG.
- Generación de código asistida en IDE: la decodificación especulativa alcanza 239–255 t/s efectivos en prompts de código y estructurados a profundidad 0, con aceptación del 77–94%, lo que reduce la latencia percibida.
- Procesamiento de datos estructurados: la aceptación del 82% en prompts estructurados a 8K y 254 t/s efectivos lo hacen adecuado para generar JSON, SQL o formatos reglados en pipelines ETL.
- Investigación sobre cuantización NVFP4: este repo es un caso de estudio reproducible sobre rotación Hadamard, expertos fusionados y decodificación especulativa con n-gramas, útil para grupos que trabajen en inferencia de MoE en memoria unificada.
- Despliegue local en estaciones DGX Spark: pensado para un único nodo GB10 con 128 GB de memoria unificada, donde un MoE de 35B en FP16 no cabe pero la versión NVFP4 usa ~61 GiB con contexto de 1M y concurrencia 2.
- Servicio de chat multiusuario de baja concurrencia: con `--max-concurrency 2`, `--max-pending-requests 32` y caché de prefijos persistente, encaja en equipos pequeños o desarrollo interno más que en alta concurrencia.

## Benchmarks y rendimiento

Evaluación de calidad (tool-eval-bench v3.3.0, semilla 42):

| Suite | Puntuación | Detalle | Responsividad | Desplegabilidad |
|---|---|---|---|---|
| Quick | 94/100 | 62 passed / 6 partial / 1 failed (130/138 pts) | 88/100 (turno mediano 0,8 s) | 92/100 |
| Full hardmode | 93/100 | 97 passed / 8 partial / 4 failed (202/218 pts) | 72/100 (turno mediano 1,6 s) | 87/100 |
| Needle-in-a-haystack | 100% (20/20) | 4 tamaños × 5 profundidades, hasta ~1M tokens | no disponible | no disponible |

Rendimiento en prefill y decodificación (llama-benchy, pp2048 + tg128, hardware DGX Spark GB10):

| Profundidad | Concurrencia | pp t/s | tg t/s | TTFT (ms) |
|---:|---:|---:|---:|---:|
| 0 | 1 | 7.969 | 129,8 | 278 |
| 0 | 2 | 6.952 | 201,3 | 543 |
| 0 | 4 | 3.203 | 167,1 | 1.379 |
| 4.096 | 1 | 7.074 | 127,7 | 814 |
| 4.096 | 2 | 6.752 | 195,0 | 1.650 |
| 8.192 | 1 | 6.723 | 129,1 | 1.422 |
| 8.192 | 2 | 6.505 | 187,5 | 2.862 |
| 262.144 | 1 | 5.789 | 120,2 | no disponible |

Decodificación especulativa (tg=128, 3 ejecuciones, temperatura 0):

| Prompt | Profundidad | t/s efectivos | Aceptación α | τ | Win |
|---|---:|---:|---:|---:|---:|
| relleno | 0 | 141,6 | 81,1% | 2,5 | 2 |
| código | 0 | 239,1 | 94,1% | 4,6 | 4 |
| estructurado | 0 | 255,4 | 77,4% | 5,3 | 6 |
| relleno | 4K | 171,1 | 82,8% | 3,2 | 3 |
| código | 4K | 169,7 | 74,6% | 3,1 | 3 |
| estructurado | 4K | 201,7 | 82,2% | 3,9 | 4 |
| relleno | 8K | 131,9 | 72,3% | 2,3 | 2 |
| código | 8K | 176,8 | 78,5% | 3,3 | 3 |
| estructurado | 8K | 254,1 | 82,3% | 5,4 | 5 |

El techo de aceleración medido por la decodificación especulativa es de 2,6–5,5×. No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: ~61 GiB para la configuración por defecto (contexto de 1M, concurrencia 2) en el motor Infernix; los pesos ocupan ~22 GB y el volumen de n-gramas ~20 GB, con 16 GiB de caché de n-gramas en RAM según el comando de arranque.
- Hardware validado: NVIDIA DGX Spark con GB10, sm_121a y 128 GB de memoria unificada. No se documenta compatibilidad con otras GPU.
- GPU consumer: no disponible; el repo no declara ejecución verificada en RTX 4090 u otras tarjetas consumer, y el formato `.infernix` solo lo sirve el motor Infernix.
- Sistemas operativos y software: Linux aarch64, CUDA 13, CMake + Ninja, FFmpeg dev y libcurl dev. Commit exacto validado: `c6065921` del repositorio Infernix-dgx-spark-gb10.
- Opciones de despliegue: únicamente `infernix-serve`, con endpoint compatible con OpenAI en el puerto 8000. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, y el formato propietario impide usarlo con ellos sin reconversión.
- Latencia y throughput: TTFT de 278 ms a profundidad 0 y concurrencia 1, hasta 4.563 ms a 8K y concurrencia 4; decodificación de 120–201 t/s según profundidad y concurrencia; hasta 255 t/s efectivos con decodificación especulativa en prompts estructurados.
- En máquinas con menos memoria, la propia documentación recomienda reducir `--max-context`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-ThinkingCap-Infernix | 35B totales / 3B activos | 1M | 94/100 tool-eval, 100% NIAH, ~200 t/s decode | Apache-2.0 | Solo con motor Infernix en DGX Spark GB10 |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | no disponible en la información | no disponible | Hugging Face, formato estándar presumiblemente |
| Qwen4-35B-A3B (modelo original) | 35B / 3B activos | no disponible | no disponible en la información | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables ni de otras alternativas cuantizadas en NVFP4 con las que contrastar cifras concretas.

## Limitaciones y advertencias

- El artefacto es un formato propietario (`.infernix`): no se puede cargar con transformers, vLLM, llama.cpp ni Ollama, y exige compilar el motor Infernix en un commit concreto.
- La única plataforma validada es DGX Spark GB10 con Linux aarch64 y CUDA 13; el uso en otras GPU, incluida cualquier tarjeta consumer, no está documentado ni garantizado.
- La receta está deliberadamente ajustada a "lower reasoning": puede rendir peor en tareas de razonamiento profundo o matemáticas que el modelo base, y no hay benchmarks académicos (MMLU, GSM8K, HumanEval) que lo cuantifiquen.
- La variante W4A4 (opcional) introduce una deriva de calidad medible (KL 0,06–0,09) frente al build W4A16; conviene validar la tarea concreta antes de adoptarla.
- El volumen de n-gramas (~20 GB) es obligatorio para el comando de servicio documentado; si se pierde, hay que regenerarlo desde el checkpoint base.
- Las métricas de calidad proceden del propio autor (tool-eval-bench v3.3.0, semilla 42) y no de un tercero independiente; el número de evaluaciones es limitado.
- La model card se corta en la sección de notas ("OpenAI-compat"), por lo que parte de las advertencias del autor puede faltar en el texto disponible.
- No hay datos sobre idiomas soportados, sesgos conocidos ni sobre si la ventana de 1M mantiene calidad más allá de las pruebas de recuperación NIAH, que miden memoria literal y no razonamiento en contexto largo.
- Riesgo de alucinación: no disponible en la información proporcionada, aunque es inherente a los modelos de la familia.
- Licencia Apache-2.0 en el modelo base y en este derivado; conviene revisar si el modelo original Qwen4 impone condiciones adicionales que el autor haya podido omitir.

## Enlaces

- Hugging Face: https://huggingface.co/szymon-walczak/Qwen4-35B-A3B-NVFP4-ThinkingCap-Infernix
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Motor Infernix (repositorio del autor del motor): https://github.com/eugene-kamenev/Infernix-dgx-spark-gb10
- Repositorio Infernix (organización Wallawalla47, logos e información del motor): https://github.com/Wallawalla47/Infernix
- Cabecera de ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B/resolve/main/cap_header.png
