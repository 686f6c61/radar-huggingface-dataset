# qwegnai/ERNIE-5.5-Flash-Preview-QWP-Mixed-Fast

## Resumen

ERNIE-5.5-Flash-Preview-QWP-Mixed-Fast es un paquete de pesos cuantizados publicado por el usuario `qwegnai` sobre el modelo base `baidu/ERNIE-5.5-Flash-Preview`, un modelo de lenguaje de arquitectura MoE con 280.000 millones de parametros totales y 14.000 millones activos por token. El paquete no es un safetensors ni un GGUF: usa el contenedor propietario `QWP1` y solo carga en el motor de inferencia Qwegn (Swift 6.2 + Metal 4), disenado para Apple Silicon.

La relevancia de esta variante radica en la compresion agresiva: reduce el modelo a 77,91 GiB en disco con una media de 2,36 bits por parametro mediante una mezcla de cuantizacion HQ4, HQ8 y cuantizacion vectorial Hadamard esferica (SHVQ) en los expertos enrutados del MoE. Segun el autor, el paquete se mantiene residente al 100 % en un Mac de 128 GB de memoria unificada hasta 1M de tokens de contexto, e incluye un drafter especulativo `DSpark` y un indice `FlashIndexer`.

El modelo esta pensado para inferencia local en hardware Apple de gama alta, no para servidores GPU convencionales, y su licencia es Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ernie5_5_moe`: 43 capas (37 HCA 128:1 + SWA de 128 tokens + 6 MLA-DSA con decoupled-RoPE), 1 capa densa L0 y 42 capas MoE L1-L42 |
| Parametros totales | 280.000 millones |
| Parametros activos | 14.000 millones por token (512 expertos enrutados, top-10 + 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Mezcla: HQ4_G32_M5, HQ8_G32, SHVQ15_G64, SHVQ3_G64, BF16 y F32; media de 2,36 bits por parametro |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `QWP1` (`model.qwp`, `dspark.qwp`, `flashindexer.qwp`); no compatible con safetensors, GGUF ni MLX |

Datos adicionales del paquete: 65.605 tensores, 77,91 GiB en disco (83.658.416.304 bytes), arena GPU de 76,37 GiB, `dspark.qwp` de 4,39 GiB y `flashindexer.qwp` de 3,00 MiB. Vocabulario de 201.216 tokens, dimension oculta 4096, `moe_latent_size=2048`, `MultiMax` en `lm_head` y formato nativo `chatv2p3` con soporte paralelo de `<ernie:tool_call>`.

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de 43 capas con 37 capas de Heavily Compressed Attention (HCA, ratio 128:1) combinadas con atencion de ventana deslizante de 128 tokens, mas 6 capas MLA-DSA con decoupled-RoPE y un `FlashIndexer` basado en transformada de Walsh-Hadamard de 64 cabezas. El bloque MoE usa 512 expertos enrutados con sigmoide de doble particion, top-10 activos mas un experto compartido de 2048 de dimension intermedia, y un esquema de 4 flujos con Sinkhorn-20 mHC.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO; la model card del paquete cuantizado no lo detalla. La innovacion tecnica destacable de este paquete es la cuantizacion vectorial esferica con tablas de consulta (SHVQ) aplicada a los expertos enrutados: los `gate_proj` y `up_proj` usan SHVQ15_G64 (1,75 bpw) y los `down_proj` SHVQ3_G64 (3,25 bpw), mientras que las proyecciones densas y de atencion usan HQ4_G32_M5 (5,0 bpw) y la cabeza de salida HQ8_G32 (8,5 bpw). El paquete incluye ademas un drafter especulativo `DSpark` para decodificacion especulativa y un indice QLSA v1.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo de razonamiento configurable (`--reasoning low` reportado por el autor, con etiquetas think en la model card).
- Generacion de codigo, con resultados reportados de 82/100 en Code-100 (46/50 HumanEval, 36/50 MBPP) en modo `--reasoning low`.
- Tool calling y function calling mediante el formato nativo `<ernie:tool_call>` y `chatv2p3`.
- Razonamiento multi-paso y flujos agenticos (60/88 en evaluacion agentica reportada).
- Recuperacion en contexto largo: 3/3 needles verbatim entre 16K y 126K tokens.
- Decodificacion especulativa con `DSpark` y cache de prefijo caliente (930,4x reportado).
- No se mencionan capacidades de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac de 128 GB: el paquete cabe residente al 100 % hasta 1M de tokens, lo que permite mantener conversaciones multi-turno con historial extenso sin reenvio de contexto ni fragmentacion.
- Analisis de documentos largos en ingles o chino: con 1M de tokens de contexto y recall verbatim reportado a 126K, se puede indexar y consultar documentacion tecnica o contractual extensa en local.
- Generacion de codigo en local con tool calling: el soporte nativo de `<ernie:tool_call>` y el rendimiento reportado en HumanEval/MBPP permiten integrarlo en flujos de edicion asistida tipo IDE sin salida a la nube.
- Pipelines agenticos de varios pasos: la evaluacion agentica reportada (60/88) y el modo de razonamiento configurable lo hacen apto para tareas que encadenan busquedas, ejecucion de herramientas y sintesis final.
- Prototipado de aplicaciones con API compatible: los 291/291 de conformidad de API reportados por el autor sugieren que el motor Qwegn expone una interfaz compatible con clientes estandar, util para sustituir backends en desarrollo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse 100 % en local sobre Apple Silicon, sirve para procesar datos sensibles sin enviar prompts a servicios externos.
- Evaluacion de tecnicas de cuantizacion: el paquete es un caso de estudio de cuantizacion vectorial esferica mixta (SHVQ + HQ) sobre un MoE de 280B, util para investigadores que comparan esquemas de compresion.

## Benchmarks y rendimiento

Los datos proceden del autor y se midieron en un Apple M5 Max (128 GB de memoria unificada, GPU Apple10 NAX de 40 nucleos), con `--kv-mode q4 --temperature 0 --no-profile`.

| Metrica | Resultado |
|---|---|
| Prefill CLI GPU (4,4K / 17,2K) | 1.417,5 tok/s / 1.168,3 tok/s |
| Decodificacion serial CLI (mtp=0) | 47,43 tok/s |
| Decodificacion `DSpark d=7` (128 tok, JSON) | 95,23 tok/s (92,88 sin perdida) |
| Decodificacion `DSpark d=7` emparejada | 60,89 tok/s |
| Techo especulativo `DSpark` | 112,7-119,4 tok/s (7,38 tok/step) |
| Cache de prefijo caliente | 930,4x (7.443 -> 8 ms) |
| Conformidad de API | 291/291 (100 %) |
| Capacidad (`--reasoning low`) | 94,4 % (34/36, strong) |
| Fidelidad | 36/36 (100 %), top-1 0,9979 |
| Evaluacion agentica | 60/88 |
| Code-100 (`--reasoning low` / off) | 82/100 / 75/100 |
| Core-10 | 10/10 (100 %) |
| Needles largos (16K / 65K / 126K) | 3/3 en cada nivel |
| Admision a 1M | 78,29 GiB plan / 81,46 GiB RAM |
| Law 28 QA | 9/9 PASS |

No se han publicado resultados de benchmarks estandarizados independientes (MMLU, GSM8K, etc.) en la informacion disponible; las cifras anteriores son mediciones internas del autor sobre el motor Qwegn.

## Requisitos de hardware

- VRAM/memoria unificada: 77,91 GiB en disco, 76,37 GiB de arena GPU, 81,46-82,84 GiB de RAM en uso residente a 1M de contexto.
- GPU recomendadas: Apple Silicon con 128 GB de memoria unificada (el autor mide en Apple M5 Max, `Mac17,6`, macOS 26.2+). No hay soporte para GPU NVIDIA, AMD ni CPU x86 en la informacion disponible.
- Cabe en consumer GPU: no en el sentido habitual; requiere un Mac con 128 GB de memoria unificada. No cabe en tarjetas de 24-48 GB.
- Opciones de despliegue: exclusivamente el motor Qwegn (v0.52.0+ recomendado, v0.41.0+ minimo). No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput estimados: prefill de 1.417,5 tok/s a 4,4K y 1.104 tok/s a 65,6K; decodificacion de 47,43 tok/s serial y hasta 119,4 tok/s con `DSpark` en modo predecible; TTFT de 190 ms a 8,8K segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-QWP-Mixed-Fast (este) | 280B total / 14B activos | 1M | QWP1 / Qwegn (Apple Silicon) | Apache 2.0 | Hugging Face, 52 descargas |
| ERNIE-5.5-Flash-Preview-QWP-Mixed | 280B total / 14B activos | 1M | QWP1 / Qwegn (Apple Silicon) | Apache 2.0 | Hugging Face, variante de mayor precision (83/100 Code-100, 81,57 GiB) |
| baidu/ERNIE-5.5-Flash-Preview (base) | 280B total / 14B activos | 1M | Pesos del modelo base (formato no detallado) | Apache 2.0 | Hugging Face, modelo upstream |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- El paquete solo carga en el motor Qwegn; no es utilizable con safetensors, GGUF, MLX, vLLM, llama.cpp ni Ollama.
- Requiere hardware Apple Silicon con 128 GB de memoria unificada; no hay ruta de despliegue en GPU NVIDIA o AMD.
- Los benchmarks son mediciones del autor en un unico equipo (Apple M5 Max); no hay validacion independiente.
- Idiomas limitados a ingles y chino; no se reporta soporte para castellano ni otros idiomas.
- Riesgo de alucinacion no cuantificado: no se publican tasas de alucinacion ni evaluaciones de seguridad.
- La cuantizacion a 2,36 bits por parametro implica perdida de precision frente al modelo base; el autor reporta 82/100 en Code-100 frente a 83/100 en la variante HQ8, pero no hay evaluacion exhaustiva del impacto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el motor Qwegn tienen sus propios terminos que deben revisarse antes de produccion.
- El modelo se distribuye con 52 descargas y 1 like en el momento de la consulta; la madurez y el soporte de la comunidad son limitados.
- La model card menciona etiquetas think para el modo de razonamiento; el comportamiento exacto de esas etiquetas en produccion no esta documentado en la informacion disponible.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/qwegnai/ERNIE-5.5-Flash-Preview-QWP-Mixed-Fast
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Variante HQ8: https://huggingface.co/qwegnai/ERNIE-5.5-Flash-Preview-QWP-Mixed
- Motor Qwegn: https://github.com/qwegnai/qwegn
