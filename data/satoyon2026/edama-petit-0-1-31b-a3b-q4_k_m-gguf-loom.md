# satoyon2026/edama-petit-0.1-31b-a3b-Q4_K_M.gguf-loom

## Resumen

Edama Petit 0.1 31B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) con arquitectura híbrida `nemotron_h_moe`, que combina capas Mamba2 SSM, capas de atención sin RoPE y capas MoE-FFN. El modelo original procede de third-intelligence (`third-intelligence/edama-petit-0.1-31b-a3b-gguf`), y esta ficha corresponde al paquete de portabilidad para AMD Loom (`hrx-loom` 0.3.0), publicado por el usuario satoyon2026 el 24 de diciembre de 2026.

El repositorio no contiene los pesos del modelo, sino el paquete IR de Loom, el tokenizador y los metadatos; los pesos GGUF en cuantización Q4_K_M (22,5 GiB) se descargan desde el repositorio base mediante `model.json`. El objetivo del paquete es ejecutar el modelo en hardware AMD Strix Halo (gfx1151) mediante la librería `hrx-loom`.

Es relevante porque demuestra la viabilidad de ejecutar un MoE híbrido de 31B parámetros totales y unos 3B parámetros activos con contexto nativo de 262.144 tokens en una APU AMD de consumo, con una velocidad de decodificación de 70,37 tok/s, un 14% superior a llama.cpp ROCm en el mismo hardware, aunque con una velocidad de prefill inferior (0,62–0,69x).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h_moe` (híbrido single-mixer: Mamba2 SSM + atención sin RoPE + MoE-FFN) |
| Parametros totales | 31B (según el nombre del modelo; no se detalla el desglose exacto) |
| Parametros activos | ~3B (A3B; 6 de 128 expertos activos por token) |
| Longitud de contexto | 262.144 tokens nativos; pool KV por defecto de 327.680 posiciones (1,9 GiB) |
| Tipos de cuantizacion | Q4_K_M (GGUF); este paquete solo cubre Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (Q4_K_M, 22,5 GiB), descargados del repositorio base; el paquete contiene IR de Loom, tokenizador y metadatos |

Detalles adicionales de arquitectura: 52 capas totales (23 Mamba2 SSM, 6 de atención sin RoPE y 23 MoE-FFN), tamaño oculto de 2688, atención con 32 cabezas Q y 2 cabezas KV, `head_dim` 128, `kv_layers = 6`. En Mamba2: 64 cabezas, `head_dim` 64, `state_size` 128, 8 grupos, `conv_kernel` 4, `inner_size` 4096. En MoE: 128 expertos, 6 activos, ReLU² up-only, FFN compartido de 3712, sigmoid con `exp_probs_b` y escala 2,5. Estado recurrente: 47,6 MiB por fila. Memoria recomendada (`--memory_bytes`): 34 GB. Decodificación especulativa: desactivada. SDK: `hrx-loom` 0.3.0.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida `nemotron_h_moe` denominada «single-mixer», que alterna capas Mamba2 SSM y capas de atención sin RoPE junto con capas MoE-FFN. En concreto, de las 52 capas totales, 23 son Mamba2 SSM, 6 son de atención y 23 son MoE-FFN. La atención utiliza 32 cabezas Q y 2 cabezas KV con `head_dim` 128 y sin RoPE, lo que la hace adecuada para ventanas de contexto largas como los 262.144 tokens nativos. El bloque MoE cuenta con 128 expertos de los que se activan 6 por token (aproximadamente 3B parámetros activos de 31B totales), con activación ReLU² up-only, un FFN compartido de 3712 y combinación mediante sigmoid con el parámetro `exp_probs_b` y escala 2,5. La combinación de SSM y atención reduce el coste de memoria y cómputo del contexto largo respecto a un transformer denso equivalente.

No se dispone de información sobre los datos de entrenamiento (número de tokens, composición del dataset ni si hubo RLHF, DPO u otras técnicas de alineación) en la información proporcionada. El paquete de Loom documenta varios arreglos de portabilidad aplicados sobre la implementación del modelo, entre ellos la corrección del índice de ordinales KV para capas `single_mixer`, la guarda `live` en `g_ssm_conv` para evitar lecturas fuera de rango en tokens de padding, el ajuste del layout de pesos de `ssm_conv1d` al formato contiguo `[K, xbc]` de GGML, correcciones en las matemáticas de Mamba2 (actualización del estado antes de calcular `y`, aplicación de `silu(z)` antes del RMSNorm por grupos, desplazamiento a la izquierda en `g_ssm_hist_commit` y zero-init de historial y estado de escaneo) y correcciones en el MoE ReLU² (stride de `g_relu_sq`, escalado `g_row_scale_f16` faltante en prefill y eliminación de una activación ReLU² duplicada que producía ReLU⁴).

## Capacidades

- Generación de texto y razonamiento de modo explícito: la model card del paquete menciona coherencia con etiquetas think en tareas de QA y resumen de documentos largos.
- Archivado (modelo base) en pipeline `text-generation`.
- Capacidad de respuesta a preguntas (QA), según las verificaciones golden documentadas.
- Resumen de documentos largos gracias al contexto nativo de 262.144 tokens.
- Aritmética básica y tareas de respuesta directa (por ejemplo, multiplicaciones simples), según las verificaciones del paquete.
- Capacidades multilingües: no disponibles (no se indican idiomas soportados).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no verificado; la prueba `agent`/`agent_think_off` no se superó por un error `UnicodeEncodeError` de `cp932` en Windows en `agent_golden.py` (problema de registro, no del modelo).
- Modo thinking: sí, evidenciado por salidas con etiquetas think en las pruebas golden.
- Visión, audio ni otras modalidades: no disponibles.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 262.144 tokens de ventana nativa, lo que permite mantener el historial completo de una sesión sin truncar. Sin embargo, el paquete Loom advierte de que la concurrencia multi-fila no está resuelta, por lo que se requiere un proceso por secuencia o un enrutado estricto de un solo flujo por instancia.
- Resumen de documentos extensos: con 262.144 tokens de contexto, puede procesar informes completos, expedientes o libros técnicos en una sola pasada. Adecuado para flujos internos donde la latencia de prefill no es crítica (0,62–0,69x frente a llama.cpp ROCm).
- Asistente de código local en equipos con APU AMD Strix Halo: la combinación de 3B parámetros activos y cuantización Q4_K_M (22,5 GiB) permite ejecutarlo en una APU de consumo con 34 GB de memoria asignada, sin depender de GPU dedicada. Útil para autocompletado y consultas puntuales; la divergencia con llama.cpp en el corto plazo no invalida la corrección de las respuestas, pero conviene fijar el backend del proyecto.
- Evaluación y benchmarking de runtimes AMD: el paquete Loom incluye un triple `loom-fetch`/`loom-serve`/`curl` y métricas contra llama.cpp ROCm, lo que lo convierte en un banco de pruebas reproducible para medir decodificación y prefill en gfx1151. Específicamente útil para equipos que están integrando o evaluando `hrx-loom`.
- Investigación sobre arquitecturas híbridas SSM+MoE: el modelo es un caso real de `nemotron_h_moe` con 52 capas, 23 Mamba2 y 128 expertos, lo que permite estudiar el comportamiento de capas SSM en contextos largos, el efecto de la atención sin RoPE y la dinámica de enrutamiento MoE en inferencia local.
- Procesamiento batch offline de un solo flujo: para generación de contenidos o clasificación de textos donde se puede procesar secuencialmente sin paralelismo multi-fila, la velocidad de decodificación de 70,37 tok/s en Strix Halo es suficiente para lotes moderados.

## Benchmarks y rendimiento

Los benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) no se han publicado en la información disponible. Sí se han publicado mediciones de rendimiento de inferencia en AMD Strix Halo (gfx1151) comparando Loom con llama.cpp ROCm (build 1414, commit 7eac9b583, 1 slot, 8192 de contexto, mismo GGUF Q4_K_M, `--no-campaign`, thinking desactivado):

| Métrica | Loom (`pkg/model.json`) | llama.cpp ROCm (`b1414`) | Ratio Loom / llama.cpp |
|---|---:|---:|---:|
| Decode corto (300 tok) | 70,37 tok/s (warmup 72,13) | 61,68 tok/s (warmup 63,03) | 1,14x |
| Decode a contexto 2k | 68,42 tok/s (68,33 ± 0,16) | 60,66 tok/s (60,66 ± 0,03) | 1,13x |
| Prefill ~1,3k tokens | 693,9 tok/s (674,3–698,9) | 1001,0 tok/s (976,0–1014,0) | 0,69x |
| Prefill ~2,5k tokens | 693,6 tok/s (673,9–695,8) | 1118,4 tok/s (1076,0–1131,5) | 0,62x |
| Fallos `DATA_LOSS` | 0 | — | — |

Estado de verificación documentado por el autor del paquete:

| Comprobación | Estado | Notas |
|---|---|---|
| Serving extremo a extremo y estabilidad | PASS | 52 capas sirven correctamente con contexto nativo 262k y 0 fallos `DATA_LOSS` |
| `golden` (21 / 1259 / 2459 tok) | PASS | Razonamiento con etiquetas think coherente, QA y resumen de documentos largos |
| Penalizaciones de muestreo | PASS | Coinciden con llama.cpp en 3/3 ajustes; greedy penalizado reproducido |
| `compare` frente a llama.cpp | FAIL | 14 prompts: 0 coincidencias completas, mediana de 1 token coincidente, `max_gap` 15,083; respuestas correctas y coherentes que divergen tras 1–3 tokens dentro de las etiquetas think |
| `consistency` | FAIL | Registrado antes del arreglo de zero-init en estado fresco; la concurrencia multi-fila aún requiere manejo por fila/span en `g_ssm_scan` y `g_ssm_hist_commit` |
| `agent` / `agent_think_off` | No superado | Error `UnicodeEncodeError` de `cp932` en Windows en el registro de `agent_golden.py` |

## Requisitos de hardware

- Memoria: pesos Q4_K_M de 22,5 GiB; workspace de 6,2 GiB; estado recurrente de 47,6 MiB por fila; pool KV por defecto de 327.680 posiciones que ocupa 1,9 GiB. El valor recomendado de `--memory_bytes` es 34.000.000.000 (34 GB).
- GPU recomendadas: la única plataforma de la que hay datos reales es AMD Strix Halo (gfx1151). No hay datos publicados para A100, H100 ni RTX 4090.
- GPU de consumo: encaja en una APU AMD Strix Halo con 34 GB asignables. No hay información de ejecución en GPUs de consumo NVIDIA.
- Opciones de despliegue: el paquete está orientado a `hrx-loom` 0.3.0 (`loom-fetch` y `loom-serve` en `127.0.0.1:8160`, API compatible con `/v1/chat/completions`). El modelo base dispone de GGUF Q4_K_M, por lo que llama.cpp u otras herramientas compatibles con GGUF son una vía alternativa, aunque no se documentan instrucciones para ellas en esta ficha.
- Latencia y throughput estimados: decodificación de 70,37 tok/s en contexto corto y 68,42 tok/s a 2k en Strix Halo; prefill de 693,9 tok/s a ~1,3k tokens y 693,6 tok/s a ~2,5k tokens. Decodificación especulativa desactivada.
- Concurrencia: actualmente `g_ssm_scan` y `g_ssm_hist_commit` asumen una sola secuencia por epoch; las peticiones concurrentes multi-fila pueden mezclar estado SSM entre filas, por lo que el despliegue debe forzar un único stream por instancia o aplicar manejo por fila.

## Comparativa con modelos similares

No hay datos de benchmarks de calidad del modelo base en la información proporcionada, por lo que la comparación se limita a la pila de ejecución en el mismo hardware y modelo:

| Criterio | Loom 0.3.0 (este paquete) | llama.cpp ROCm b1414 |
|---|---|---|
| Decode (corto) | 70,37 tok/s | 61,68 tok/s |
| Decode @ 2k | 68,42 tok/s | 60,66 tok/s |
| Prefill ~1,3k | 693,9 tok/s | 1001,0 tok/s |
| Prefill ~2,5k | 693,6 tok/s | 1118,4 tok/s |
| Fallos `DATA_LOSS` | 0 | — |
| Paridad token a token | Divergencia tras 1–3 tokens dentro de las etiquetas think | Referencia |
| Estado de agente | No superado (error de registro `cp932` en Windows) | — |
| Concurrencia multi-fila | No resuelta en el paquete | No documentado |

Alternativas de modelos de tamaño comparable: no disponibles en la información proporcionada (no se indican modelos de 31B-A3B ni híbridos SSM+MoE comparables).

## Limitaciones y advertencias

- Concurrencia multi-fila: `g_ssm_scan` y `g_ssm_hist_commit` asumen una sola secuencia por epoch (usan la fila de `info[0]`). Las peticiones concurrentes multi-fila pueden mezclar estado SSM entre filas; solo las peticiones de un único flujo funcionan de forma limpia.
- Velocidad de prefill: el prefill es solo 0,62–0,69x el de llama.cpp ROCm, por lo que las tareas con prompts largos (RAG, documentos extensos) son más lentas en Loom que en llama.cpp, aunque la decodificación sea 1,13–1,14x más rápida.
- Paridad exacta: los prompts cortos producen respuestas correctas y coherentes («Paris», «391», planetas ordenados), pero divergen de llama.cpp tras 1–3 tokens dentro de las etiquetas think. La comprobación `compare` falla (0/14 coincidencias completas, `max_gap` 15,083).
- Coherencia (`consistency`): la comprobación falló antes del arreglo de zero-init en estado fresco; además, la concurrencia multi-fila requiere aún manejo por fila/span en `g_ssm_scan` y `g_ssm_hist_commit`.
- Agentes: la comprobación `agent`/`agent_think_off` no se superó por un error `UnicodeEncodeError` de `cp932` en el registro de `agent_golden.py` en Windows, no por un fallo del modelo; aun así, el soporte de agentes no está verificado.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar el repositorio base `third-intelligence/edama-petit-0.1-31b-a3b-gguf`.
- Idiomas no disponibles: no se documentan idiomas soportados ni calidad multilingüe.
- Sesgos y riesgo de alucinación: no se documentan sesgos conocidos ni evaluaciones de alucinación; como cualquier modelo de lenguaje, existe riesgo de alucinación en preguntas factuales, y el modo thinking con etiquetas think no está verificado como mecanismo de reducción de errores en este paquete.
- Pesos remotos: este repositorio no incluye los pesos; se descargan de una revisión concreta (`94af62071b3388c436c80df9ebef0b1c6d6541c2`) del repositorio base. Si esa revisión se elimina o cambia, el paquete deja de ser reproducible.
- Dependencia de hardware: las métricas y el soporte se centran en AMD Strix Halo (gfx1151); el rendimiento en otras GPU no está documentado.

## Enlaces

- Paquete Loom: https://huggingface.co/satoyon2026/edama-petit-0.1-31b-a3b-Q4_K_M.gguf-loom
- Repositorio base (GGUF): https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-gguf
- Repositorio base (finetune): https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-gguf
- Librería SDK: `hrx-loom` 0.3.0 (sin URL documentada)
- Paper, blog o demo adicionales: no disponibles
