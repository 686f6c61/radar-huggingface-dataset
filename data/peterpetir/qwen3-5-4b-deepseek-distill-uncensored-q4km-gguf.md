# PeterPetir/Qwen3.5-4B-DeepSeek-Distill-Uncensored-Q4KM-GGUF

## Resumen

Qwen3.5-4B-DeepSeek-Distill-Uncensored-Q4KM-GGUF es una cuantizacion GGUF en formato Q4_K_M (2,61 GiB) de un modelo Qwen3.5-4B afinado mediante destilacion de conocimiento basada en respuestas (response-based knowledge distillation) desde un profesor DeepSeek v4.1 Flash. Lo publica el usuario PeterPetir como prueba de concepto (PoC) y esta disenado para inferencia 100 % en CPU sobre portatiles con 8 GB de RAM, sin GPU.

El modelo resultante tiene 4.326.350.848 parametros en pesos completos y se distribuye bajo licencia Apache 2.0. El autor declara soporte para tool calling nativo, generacion de codigo, matematicas y explicaciones en indonesio e ingles, e incluye una CLI en Rust llamada `rusdi` con protecciones anti-bucle. Es relevante ahora porque demuestra un flujo completo de destilacion (generacion de datos via API, QLoRA en Colab T4, merge a F16, imatrix y cuantizacion Q4_K_M) reproducible en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; no se detallan capas ni atencion) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuracion de referencia (`ctx-size=8192`); el entrenamiento uso `ctx=2048` |
| Tipos de cuantizacion | Q4_K_M con imatrix (2,61 GiB); el autor descarta Q2 por degradacion del razonamiento |
| Idiomas soportados | Indonesio (`id`), ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible Modelfile para Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B como estudiante y aplica destilacion basada en respuestas, no en logits, porque profesor y estudiante usan tokenizadores distintos. El profesor es `deepseek-v4.1-flash`, consultado via API compatible con OpenAI, de modo que la generacion de datos no consume VRAM local. El ajuste del estudiante se hizo con QLoRA sobre una Google Colab T4 con `r=32`, `alpha=64`, `ctx=2048`, `batch=1`, `grad_accum=8`, 2 epocas y `fp16`. Posteriormente se fusiono el LoRA, se paso a F16, se aplico imatrix y se cuantizo a Q4_K_M.

El dataset se construyo en cuatro pilares equilibrados: codigo (595), matematicas (516), agente (601) y bahasa/indonesio (473). De 2.649 respuestas crudas del profesor se validaron en linea 2.537 (ejecutando Python, comprobando matematicas y validando tool calls), se eliminaron 252 filas contaminadas por fugas del arnes del endpoint y quedaron 2.285 registros, divididos en 2.185 de entrenamiento y 122 de validacion. Se incluyeron 643 registros con esquemas JSON completos de herramientas y se sobremuestreo el dato dorado 5 veces. La sanitizacion corrigio caracteres de ancho cero, ofuscacion NFKC de ancho completo y etiquetas `|DSML|`, recuperando mas de 78 registros validos.

## Capacidades

- Generacion de texto conversacional y razonamiento de varios pasos (con modo think opcional, aunque el autor recomienda mantenerlo desactivado).
- Generacion de codigo, con especial enfasis en Python; el autor reporta resultados mas concisos y limpios que el modelo base.
- Matematicas basicas y fisica (cinematica verificada en las pruebas del autor).
- Tool calling / function calling nativo, con esquemas JSON; se probaron las herramientas `run_python` y `list_dir` con salida JSON limpia y cero fugas de etiquetas.
- Capacidades de agente: el autor incluye la CLI `rusdi` con guardas anti-bucle y soporte de web.
- Multilingue limitado: indonesio e ingles.
- Perfil "uncensored": el autor indica que se elimino parte del comportamiento de rechazo del modelo base (sin detalle tecnico de como).

## Casos de uso

- Atencion al cliente en indonesio e ingles: el modelo mantiene conversaciones multi-turno con hasta 8192 tokens de contexto, suficiente para historiales largos de incidencias, y su cuantizacion Q4_K_M permite desplegarlo en portatiles sin GPU.
- Asistente de programacion local en Python: genera y revisa codigo idiomatico; combinado con la herramienta `run_python` puede ejecutar y verificar fragmentos dentro del bucle de agente.
- Automatizacion de agentes con tool calling: los 643 registros con esquemas JSON y las pruebas de `run_python` y `list_dir` lo hacen adecuado para flujos de agente simples sobre archivos y ejecucion de codigo.
- Tutoria de fisica y matematicas basicas en entornos sin GPU: el autor verifica respuestas exactas de cinematica sin fugas de LaTeX.
- Despliegue en entornos air-gapped o de bajo presupuesto: al caber en 8 GB de RAM y 4 GB de disco, sirve para demos, prototipos y formacion en aulas con hardware modesto.
- Experimentacion academica con destilacion: el pipeline completo (dataset, notebook y CLI) esta publicado en GitHub, por lo que sirve como referencia reproducible para estudiar destilacion basada en respuestas con modelos de 4B.

## Benchmarks y rendimiento

El autor publica una comparativa local frente a su release anterior `Qwen3.5-4B-Local-Q4KM-GGUF` (cuantizacion HauhauCS Q4_K_M), medida en un Intel Core i5-1135G7 (4 nucleos fisicos, AVX-512), 7,6 GiB de RAM, sin GPU, con `ctx-size=8192`, `flash-attn=on`, cache KV `q8_0`, 4 hilos y `parallel=1`.

| Metrica / prueba | Qwen3.5-4B anterior | DeepSeek-Distill Uncensored Q4_K_M |
|---|---|---|
| Tamano GGUF | 2,51 GiB | 2,61 GiB |
| RAM pico (`VmRSS`, ctx 8192) | ~3,70 GB | ~4,45 GB |
| Generacion media (`tg`) | 6,00 t/s | 5,82 t/s (7,49 t/s en carga ligera) |
| Evaluacion de prompt (`pp`) | ~21,6 t/s | ~21,3 t/s |
| Puntuacion global (6 pruebas) | 5/6 PASS | 5/6 PASS |
| Fisica (cinematica) | PASS con fuga de LaTeX | PASS limpio (34 m/s, 132 m; 0 LaTeX) |
| Codigo Python (5 asserts) | PASS, 106 tokens | PASS mas conciso, 93 tokens |
| Tool nativa `run_python` | PASS | PASS, JSON limpio |
| Tool nativa `list_dir` | PASS | PASS |
| Explicacion en indonesio (KV cache) | PASS, 126 tokens | PASS mas estructurado, 243 tokens |
| Puzzle de monedas a 3 rondas (sin think) | FAIL, 512 tokens | FAIL, 512 tokens |
| Fugas de marcado o endpoint | 0 | 0 |

Resultados de `llama-bench` (AVX-512 `icelake`, solo CPU):

| Hilos | Prompt eval (`pp256`) | Generacion (`tg32`) | Notas |
|---:|---:|---:|---|
| 4 (nucleos fisicos) | 45,94 ± 0,98 t/s | 10,19 ± 0,34 t/s | Optimo |
| 6 | 26,04 ± 1,65 t/s | 6,73 ± 0,28 t/s | Contencion por Hyper-Threading |
| 8 | 25,13 ± 1,90 t/s | 4,83 ± 0,02 t/s | Contencion severa AVX-512 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB en configuracion CPU-only; el autor no documenta requisitos en GPU.
- RAM: minimo 8 GB; pico medido de ~4,45 GB con contexto de 8192 y cache KV `q8_0`.
- Disco: ~2,61 GiB para el GGUF (4 GB libres recomendados).
- CPU: 4 nucleos fisicos con AVX2/AVX-512 o ARM64; 4 hilos es la configuracion optima, 6 u 8 hilos degradan el rendimiento por contencion.
- Cabe en GPU de consumo, pero no hay datos de rendimiento en GPU publicados por el autor.
- Despliegue: `llama.cpp` (`llama-server` con `--jinja`, `--flash-attn on`, cache `q8_0`) u Ollama con el `Modelfile` incluido; la CLI `rusdi` (binario Linux x86_64 o compilada desde fuente) aporta tool calling, web y guardas anti-bucle.
- Throughput: ~5,8-7,5 t/s de generacion y ~21 t/s de evaluacion de prompt en el i5-1135G7; en `llama-bench` a 4 hilos, 10,19 t/s y 45,94 t/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-DeepSeek-Distill-Uncensored Q4_K_M | 4,33 B | 8192 (config. probada) | 5/6 PASS en suite del autor; ~5,8 t/s CPU | Apache 2.0 | GGUF en HF |
| Qwen3.5-4B-Local-Q4KM-GGUF (release previo del autor, base HauhauCS) | ~4,33 B | 8192 | 5/6 PASS; ~6,0 t/s CPU | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B (base sin destilar) | ~4,33 B | No disponible en la info | No disponible | Apache 2.0 | Pesos originales en HF |

## Limitaciones y advertencias

- El modo think puede agotar los 1024 tokens de razonamiento sin emitir respuesta final en puzzles multi-paso; el autor recomienda `enable_thinking: false` y usar tool calling.
- El puzzle de monedas a 3 rondas falla en ambos modelos (el destilado y el anterior), senal de debilidad en razonamiento encadenado largo.
- Dataset pequeno (2.185 registros de entrenamiento) y generado por un unico profesor; riesgo de sobreajuste al estilo y sesgos de DeepSeek v4.1 Flash.
- Idiomas limitados a indonesio e ingles; no se documenta rendimiento en castellano.
- La etiqueta "uncensored" implica que el modelo puede producir contenido que el modelo base rechazaria; el autor no detalla el procedimiento ni las salvaguardas.
- Riesgo de alucinacion propio de un modelo de 4B cuantizado a 4 bits, agravado por la falta de benchmarks estandar publicados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos destilados del profesor pueden imponer condiciones adicionales no verificadas en la informacion disponible.
- El binario `rusdi` se distribuye solo para Linux x86_64; en otras plataformas hay que compilarlo desde fuente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/PeterPetir/Qwen3.5-4B-DeepSeek-Distill-Uncensored-Q4KM-GGUF
- Release anterior (baseline): https://huggingface.co/PeterPetir/Qwen3.5-4B-Local-Q4KM-GGUF
- Pipeline, notebook y CLI `rusdi` en GitHub: https://github.com/peterpetir123/qwen3.5-4b-deepseek-distill-uncensored
- Portfolio del autor: https://peterpetir123.github.io
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
