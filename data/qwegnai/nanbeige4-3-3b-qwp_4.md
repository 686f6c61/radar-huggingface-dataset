# qwegnai/Nanbeige4.3-3B-QWP_4

## Resumen

Nanbeige4.3-3B-QWP_4 es un pack de cuantizacion nativa del modelo Nanbeige4.3-3B, publicado por el usuario qwegnai en Hugging Face. No es un modelo nuevo, sino una conversion del checkpoint original a un contenedor propietario QWP1 (archivo `model.qwp` mas `manifest.json`) disenado para Qwegn, un motor de inferencia en Swift y Metal 4 para Apple Silicon sin dependencias de Python ni C en tiempo de ejecucion.

El modelo base, Nanbeige4.3-3B, es un transformer denso con arquitectura "looped": 22 capas fisicas ejecutadas en dos pasadas recurrentes, lo que da 44 capas virtuales efectivas, con 3072 dimensiones ocultas, 10752 de intermedio (SwiGLU), atencion GQA de 48 cabezas Q y 8 KV (head_dim 128) y un vocabulario de 166.144 tokens. Su contexto nativo es de 524.288 tokens.

La relevancia de este pack es practica: ofrece una cuantizacion W4A8 con granularidad de grupo 64 y tiles de 16, mas un `lm_head` en W8A8, con un tamano de 3,11 GiB y un pico de memoria de 3,47 GiB, lo que permite ejecutar un modelo de 3B con contexto muy largo en Macs con Apple Silicon desde 8 GB de memoria unificada. Es, ademas, un ejemplo de cuantizacion optimizada para un backend concreto (Metal 4) en lugar de formatos universales como GGUF o safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas recurrentes ("looped"), 22 capas fisicas x 2 loops (44 virtuales), hidden 3072, intermediate 10752 SwiGLU, GQA 48 Q / 8 KV, head_dim 128 |
| Parametros totales | No disponible de forma explicita; el modelo base es de 3B (nombre Nanbeige4.3-3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens (`max_position_embeddings = 524288`) |
| Tipos de cuantizacion | `Tile16_W4A8_G64` RTN (INT4 afin, grupo 64, sin busqueda de clips) en 154 proyecciones densas; `Tile16_W8A8_G64` en `lm_head`; BF16 en embeddings y normas (46 tensores) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario QWP1 (`model.qwp` + `manifest.json`); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer denso con una innovacion estructural: el apilamiento en bucle. En lugar de tener 44 capas distintas, el modelo tiene 22 capas fisicas que se ejecutan dos veces en secuencia (`num_loops = 2`, `skip_loop_final_norm = false`), lo que da 44 capas virtuales con la mitad de parametros. Esa reutilizacion de pesos reduce el coste de memoria y, segun la model card, mantiene la profundidad efectiva. El resto de componentes son convencionales: SwiGLU en las capas feed-forward, atencion con GQA (8 cabezas KV para 48 cabezas Q) y un vocabulario muy grande de 166.144 tokens, lo que sugiere un tokenizer orientado a chino e ingles.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa en el modelo base. La model card del pack si documenta detalles del proceso de cuantizacion: se eligio RTN puro (`clip_search = false`) porque obtuvo 62/100 en un test de codigo (HumanEval 50 + MBPP 50) frente a 56/100 con busqueda de clips y 61/100 del pack anterior SHVQ4_G64, eliminando ademas la sobrecarga de la transformada de Hadamard en prefill y decode. El `lm_head` se mantiene en 8 bits simetricos para evitar recortes de logits en fronteras de token ajustadas.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y codigo: la model card reporta 39/50 en HumanEval y 23/50 en MBPP (62/100 combinado) con razonamiento desactivado y temperatura 0.
- Modo de razonamiento ("thinking") conmutable: la CLI de Qwegn incluye la bandera `--no-thinking`; la model card menciona escenarios con thinking activado, aunque no detalla el formato interno.
- Contexto largo: verificacion de 3/3 en prueba de passkey de 16K tokens con 3 agujas, y contexto nativo de 524.288 tokens.
- Coherencia multi-turno: la model card reporta 4/5 escenarios superados en una comprobacion de coherencia multi-turno y multi-knob, con 0 contaminacion entre escenarios.
- Servidor HTTP local compatible con APIs de OpenAI, Anthropic y Ollama mediante `qwg serve`.
- Determinismo: la model card indica `det=True` y `allocs=0` en las mediciones, es decir, inferencia determinista y sin asignaciones dinamicas en el bucle caliente.
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes multi-paso.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede generar funciones y tests (la model card incluye un ejemplo de busqueda binaria en Python) ejecutandose integramente en Apple Silicon sin conexion a la nube, gracias a su tamano de 3,11 GiB y su soporte de Metal 4.
- Procesamiento de documentos largos: con 524.288 tokens de contexto nativo, es adecuado para resumir o consultar contratos, libros tecnicos o bases de codigo completas en una sola pasada, sin troceado agresivo.
- Servidor local compatible con OpenAI: mediante `qwg serve` se puede exponer como endpoint HTTP y conectar herramientas existentes (clientes de chat, IDEs, scripts) sin reescribir integraciones, gracias a la compatibilidad declarada con las APIs de OpenAI, Anthropic y Ollama.
- Atencion al cliente bilingue en ingles y chino: el vocabulario de 166.144 tokens y el soporte de ambos idiomas lo hacen util para conversaciones multi-turno en entornos con usuarios de habla china e inglesa.
- Evaluacion de cuantizacion en investigacion: el pack sirve como referencia reproducible para comparar W4A8 RTN frente a alternativas (SHVQ4, QAT) en un backend concreto, con metricas de calidad y rendimiento publicadas.
- Prototipado de agentes con contexto largo: la combinacion de contexto de 524K y modo thinking permite mantener estado de tareas largas en memoria, aunque no se documenta tool calling nativo.
- Despliegue en portatiles con 8 GB: al caber en 3,47 GiB de pico, permite ejecutar un modelo de 3B en Macs base (M1 con 8 GB) para tareas de generacion y resumen sin GPU dedicada.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, sobre un Apple M5 Max (18 nucleos CPU, GPU Apple10 de 40 nucleos, 128 GB de memoria unificada), contexto 2K, temperatura 0, tres rondas intercaladas A/B:

| Metrica | SHVQ4_G64 (pack anterior) | Tile16_W4A8_G64 RTN (este pack) | Ganancia |
|---|---|---|---|
| Tamano del pack (`model.qwp`) | 2,76 GiB | 3,11 GiB | +0,35 GiB (por `lm_head` W8A8) |
| Prefill (contexto 2K) | 3.054,0 tok/s | 3.628,6 tok/s | +18,8% |
| Decode (M=1, W4A16 4-SG K-split) | 78,86 tok/s | 92,40 tok/s | +17,2% |
| Code-100 (HumanEval 50 + MBPP 50) | 61/100 | 62/100 (39/50 HE, 23/50 MBPP) | +1 |
| Passkey 16K, 3 agujas | no disponible | 3/3 (35 tokens, 6,05 s) | 100% recall |
| Coherencia multi-turno (5 escenarios) | no disponible | 4/5 PASS | verificado |
| Determinismo y asignaciones | `allocs=0` | `det=True`, `allocs=0` | bit-exacto |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: 8 GB o mas de memoria unificada; el pack ocupa 3,11 GiB en disco y el pico de memoria es de 3,47 GiB (RSS de 2,83 GiB con contexto 2K y KV en q4).
- Plataforma: exclusivamente Apple Silicon (M1 a M6). En chips M5 o superiores (Apple10) se usan kernels Metal 4 INT8 NAX para prefill y W4A16 4-SG K-split para decode; en M1 a M4 se ejecutan kernels Metal 3.2.
- Sistema operativo: macOS 26.2 o superior recomendado.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas; el formato QWP1 y el motor Qwegn son especificos de Metal y Apple Silicon.
- Despliegue: motor Qwegn v0.56.0 o superior (rama master actual), con CLI `qwg run`, servidor `qwg serve` y descarga via `qwg pull` o `hf download`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Rendimiento: 3.628,6 tok/s de prefill y 92,40 tok/s de decode en M5 Max con contexto 2K (datos de la model card). No hay datos para otros chips.
- Latencia: en la prueba de passkey de 16K con 3 agujas, 6,05 s para 35 tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-QWP_4 (este) | 3B (22 capas x 2 loops) | 524.288 | QWP1 / Qwegn (Apple Silicon) | Apache 2.0 | W4A8 RTN, 3,11 GiB, 92,4 tok/s decode en M5 Max |
| Nanbeige/Nanbeige4.3-3B (base) | 3B | 524.288 | safetensors / transformers | Apache 2.0 | Sin cuantizar; requiere el stack de Python |
| qwegnai/Nanbeige4.3-3B-QAT-QWP_4 | 3B | 524.288 | QWP1 / Qwegn | Apache 2.0 | Variante QAT con SHVQ4_G64, orientada a instrucciones y JSON |
| Pack anterior SHVQ4_G64 | 3B | 524.288 | QWP1 / Qwegn | Apache 2.0 | 2,76 GiB, 78,86 tok/s decode, 61/100 en Code-100 |

No se dispone de comparativas con modelos de otros fabricantes (Llama, Qwen, Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- El formato QWP1 solo es utilizable con el motor Qwegn en Apple Silicon; no se puede cargar en vLLM, llama.cpp, Ollama, TGI, MLX ni en GPUs NVIDIA o AMD.
- Solo soporta ingles y chino; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion W4A8 introduce perdida de precision: el propio autor reporta 62/100 en Code-100, lejos de un modelo sin cuantizar, y el pack QAT existe precisamente porque la variante RTN no esta optimizada para seguir instrucciones estrictas ni para disciplina JSON.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de factualidad ni de MMLU en la informacion disponible.
- El escenario S1 de la comprobacion multi-turno fallo por alcanzar el limite de longitud con thinking activado, lo que sugiere que el modo de razonamiento puede consumir presupuesto de tokens de forma agresiva.
- La licencia Apache 2.0 del pack y del modelo base permite uso comercial, pero conviene verificar la licencia del modelo base Nanbeige4.3-3B en su propia model card antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia: no hay validacion independiente de la comunidad.
- No se documenta soporte de tool calling, function calling ni vision, lo que limita su uso en pipelines de agentes que dependan de esas capacidades.
- El rendimiento medido corresponde a un M5 Max de gama alta; en M1 o M2 el throughput sera sustancialmente menor y no hay cifras publicadas.

## Enlaces

- Hugging Face del pack: https://huggingface.co/qwegnai/Nanbeige4.3-3B-QWP_4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante QAT: https://huggingface.co/qwegnai/Nanbeige4.3-3B-QAT-QWP_4
- Repositorio del motor Qwegn: https://github.com/qwegnai/qwegn
