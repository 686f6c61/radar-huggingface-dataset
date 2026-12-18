# PeterPetir/Qwen3.5-4B-DeepSeek-Distill-Uncensored-Q4KM-GGUF

## Resumen

Qwen3.5-4B-DeepSeek-Distill-Uncensored-Q4KM-GGUF es una cuantizacion GGUF en formato Q4_K_M (con matriz de importancia, imatrix) de un modelo Qwen3.5-4B de 4.326.350.848 parametros afinado mediante destilacion de conocimiento basada en respuestas (response-based knowledge distillation) a partir de DeepSeek v4.1 Flash como profesor. Lo publica el usuario PeterPetir y esta empaquetado especificamente para inferencia 100 % en CPU (0 GPU) en portatiles con 8 GB de RAM.

El problema que aborda es el de disponer de un modelo de 4B con capacidades reforzadas de codigo, matematicas, uso de herramientas (tool calling) y agente, ejecutable en hardware muy modesto. La destilacion se realizo con QLoRA sobre el modelo base Qwen/Qwen3.5-4B (no sobre una version abliterada), con un conjunto de datos curado de 2.185 registros de entrenamiento y 122 de validacion, repartidos en cuatro pilares: codigo (595), matematicas (516), agente (601) e indonesio (473).

Es relevante porque demuestra un pipeline completo y reproducible de destilacion respuesta-a-respuesta entre tokenizadores distintos, y porque el artefacto final (2,61 GiB) cabe en equipos sin GPU. Conviene senalar una discrepancia: el nombre del repositorio incluye "Uncensored", pero la propia model card aclara que el afinado se hizo sobre el base estandar y remite a otra publicacion para una version realmente sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.326.350.848 (aproximadamente 4,33 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens en la configuracion de referencia de llama-server; contexto nativo del base no disponible |
| Tipos de cuantizacion | Q4_K_M con imatrix (2,61 GiB); Q2 descartado explicitamente por el autor |
| Idiomas soportados | indonesio (id) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tambien distribuido con Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B como estudiante y aplica destilacion basada en respuestas, no en logits, porque profesor y estudiante emplean tokenizadores distintos. El profesor es deepseek-v4.1-flash, consultado mediante API compatible con OpenAI, de modo que la generacion de datos no requirio VRAM local. El ajuste del estudiante se hizo con QLoRA en una Google Colab T4 con rango 32, alpha 64, contexto de 2048, batch 1, acumulacion de gradiente 8, 2 epocas y precision fp16. Despues se fusiono el LoRA, se convirtio a F16, se calculo la imatrix y se cuantizo a Q4_K_M.

La curacion del dataset partio de 2.649 respuestas del profesor, de las que 2.537 pasaron verificacion en linea (ejecucion de Python, comprobacion de matematicas y validacion de llamadas a herramientas). Se eliminaron 252 filas contaminadas por fugas del arnes del endpoint, quedando 2.285 registros, divididos en 2.185 de entrenamiento y 122 de validacion. Los cuatro pilares estan equilibrados (595 de codigo, 516 de matematicas, 601 de agente, 473 de indonesio), con 643 registros que incluyen esquemas JSON completos de herramientas y sobremuestreo 5x de los datos dorados. La sanitizacion corrigio caracteres de anchura cero, ofuscacion fullwidth NFKC y etiquetas de tipo DSML, recuperando mas de 78 registros validos.

## Capacidades

- Generacion de texto conversacional en ingles e indonesio.
- Razonamiento matematico y de fisica elemental, con respuestas mas limpias que la version base en las pruebas del autor (sin LaTeX crudo).
- Generacion de codigo Python, con resultados mas concisos que la version base en la prueba ejecutada de 5 asserts.
- Tool calling / function calling nativo, con esquemas JSON y sin fugas de etiquetas DSML segun las pruebas publicadas.
- Uso de herramientas de sistema, como ejecucion de Python (`run_python`) y listado de directorios (`list_dir`).
- Capacidad de agente en varios pasos, reforzada por el pilar de agente del dataset (601 registros).
- Modo de razonamiento extendido (etiquetas think) activable, aunque el autor recomienda desactivarlo.
- Integracion con el CLI `rusdi` (Rust) que aporta guardas anti-bucle y soporte web.

## Casos de uso

- Asistencia en portatiles sin GPU: el modelo ocupa 2,61 GiB en disco y unos 4,45 GB de RAM pico con contexto de 8.192, por lo que funciona en equipos de 8 GB con llama.cpp y 4 hilos.
- Generacion de codigo Python en local: el autor valida que produce codigo idiomatico y conciso; encaja en editores o scripts de automatizacion sin depender de la nube.
- Agentes con llamadas a herramientas: los 643 registros con esquemas JSON completos y las pruebas de `run_python` y `list_dir` lo hacen apto para flujos de function calling en entornos controlados.
- Automatizacion de tareas de sistema mediante el CLI `rusdi`: permite lanzar el modelo con guardas anti-bucle, util para scripts de operacion en maquinas modestas.
- Procesamiento en indonesio: el pilar de 473 registros y la prueba de explicacion tecnica (cache KV) en indonesio lo hacen adecuado para asistencia tecnica en ese idioma.
- Resolucion de problemas de fisica y matematicas basicas: la prueba de cinematica pasa con resultados exactos y sin LaTeX crudo, util para tutoria automatizada.
- Experimentacion en destilacion: el pipeline, el notebook y el codigo estan publicados, por lo que sirve como referencia reproducible para destilar modelos entre tokenizadores distintos.
- Despliegue en servidor local con Ollama o llama-server: se distribuye con Modelfile y comandos de arranque listos para usar.

## Benchmarks y rendimiento

Resultados publicados por el autor en un Intel Core i5-1135G7 (4 nucleos fisicos, AVX-512), 7,6 GiB de RAM y 0 GPU, con llama-server a contexto 8.192, flash-attn activado, cache K/V en q8_0, 4 hilos y paralelismo 1.

| Metrica / prueba | Qwen3.5-4B previo (HauhauCS Q4_K_M) | Qwen3.5-4B-DeepSeek-Distill (Q4_K_M) |
|---|---|---|
| Tamano GGUF | 2,51 GiB | 2,61 GiB |
| RAM pico (VmRSS, ctx 8192) | ~3,70 GB | ~4,45 GB |
| Generacion media (tg) | 6,00 t/s | 5,82 t/s (7,49 t/s con carga ligera) |
| Evaluacion de prompt media (pp) | ~21,6 t/s | ~21,3 t/s |
| Puntuacion global (6 pruebas) | 5 / 6 PASS | 5 / 6 PASS |
| Fisica (cinematica) | PASS con LaTeX crudo | PASS limpio (34 m/s y 132 m exactos, 0 LaTeX) |
| Codigo Python (5 asserts ejecutados) | PASS (106 tokens) | PASS mas conciso (93 tokens) |
| Tool nativo `run_python` | PASS | PASS (JSON limpio, 0 fugas DSML) |
| Tool nativo `list_dir` | PASS | PASS |
| Explicacion en indonesio (KV cache) | PASS (126 tokens) | PASS mas estructurado (243 tokens) |
| Monedas inversas en 3 rondas (sin think) | FAIL (512 tokens) | FAIL (512 tokens) |
| Fugas de marcado o endpoint | 0 | 0 |

Resultados brutos de `llama-bench` (AVX-512 icelake, solo CPU):

| Hilos de CPU | Prompt eval (pp256) | Generacion (tg32) |
|---:|---:|---:|
| 4 (4 nucleos fisicos) | 45,94 ± 0,98 t/s | 10,19 ± 0,34 t/s |
| 6 | 26,04 ± 1,65 t/s | 6,73 ± 0,28 t/s |
| 8 | 25,13 ± 1,90 t/s | 4,83 ± 0,02 t/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son pruebas propias del autor en hardware concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (el autor lo disena para ejecucion 100 % en CPU).
- RAM necesaria: aproximadamente 4,45 GB pico con contexto de 8.192 y cache K/V en q8_0; el autor lo declara seguro en equipos de 8 GB.
- GPU recomendadas: no aplica para el caso de uso previsto; no se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, por tamano (2,61 GiB en Q4_K_M), aunque no hay datos de rendimiento publicados en ese escenario.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`, `--flash-attn on`, cache K/V q8_0), Ollama mediante Modelfile incluido, y el CLI `rusdi` (binario Linux x86_64 o compilado desde fuente).
- Latencia y throughput: en el i5-1135G7 con 4 hilos, 45,94 t/s de prompt eval y 10,19 t/s de generacion en llama-bench; en uso conversacional, 5,82 t/s de generacion media. Usar mas de 4 hilos en ese equipo degrada el rendimiento por contencion de AVX-512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-DeepSeek-Distill (Q4_K_M) | 4,33 B | 8.192 en configuracion de referencia | 5/6 PASS; mejor formato y concision que el base en las pruebas del autor | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-4B-Local-Q4KM-GGUF (HauhauCS) | 4,33 B | 8.192 en configuracion de referencia | 5/6 PASS; 6,00 t/s de generacion, 2,51 GiB | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-4B-Local-Q4KM-GGUF (HauhauCS-Aggressive) | 4,33 B | no disponible | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base original) | 4,33 B | no disponible | referencia de partida del afinado | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El nombre del repositorio indica "Uncensored", pero la model card aclara que el ajuste se hizo sobre el base estandar, no sobre una version abliterada; para una version sin censura el autor remite a otra publicacion.
- El modo de razonamiento extendido (etiquetas think) puede consumir los 1.024 tokens de presupuesto sin emitir respuesta final en problemas de varios pasos; el autor recomienda desactivarlo y apoyarse en tool calling.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; se trata de un modelo de 4B cuantizado a 4 bits, con las limitaciones tipicas de ese tamano.
- Contexto limitado a 8.192 tokens en la configuracion probada, adecuado para tareas cortas pero insuficiente para documentos largos.
- Soporte multilingue restringido a indonesio e ingles; no hay datos para castellano.
- La cuantizacion Q2 se descarto por degradar gravemente el razonamiento en modelos de 4B; no se recomienda bajar de Q4_K_M.
- Los benchmarks son pruebas caseras del autor en un unico equipo, no evaluaciones estandarizadas; no hay MMLU, HumanEval ni GSM8K.
- El binario `rusdi` distribuido es Linux x86_64; en otras plataformas hay que compilarlo desde fuente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B y del profesor DeepSeek v4.1 Flash, cuyos terminos de uso no se detallan.
- El modelo se publica como prueba de concepto (PoC) de destilacion, no como un lanzamiento con soporte de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PeterPetir/Qwen3.5-4B-DeepSeek-Distill-Uncensored-Q4KM-GGUF
- Pipeline de destilacion, notebook y CLI `rusdi`: https://github.com/peterpetir123/qwen3.5-4b-deepseek-distill-uncensored
- Publicacion previa de Qwen3.5-4B (baseline): https://huggingface.co/PeterPetir/Qwen3.5-4B-Local-Q4KM-GGUF
- Portafolio del autor: https://peterpetir123.github.io
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
