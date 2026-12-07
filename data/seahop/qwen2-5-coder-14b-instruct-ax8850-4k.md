# Seahop/Qwen2.5-Coder-14B-Instruct-AX8850-4K

## Resumen

Qwen2.5-Coder-14B-Instruct-AX8850-4K es un paquete de despliegue híbrido NPU+CPU publicado por el usuario Seahop que permite ejecutar el modelo completo Qwen2.5-Coder-14B-Instruct (48 capas, licencia Apache-2.0) sobre hardware de muy bajo consumo: una Raspberry Pi 5 de 8 GB con un acelerador M.2 Axera AX8850 (AX650N). No se trata de un modelo nuevo entrenado desde cero, sino de una recompilación y cuantización del modelo original de Alibaba Qwen para que quepa en los 7.040 MiB de memoria CMM del acelerador junto con la CPU ARM del SBC.

La pieza técnica central es la división del transformer: 38 capas se compilan como `.axmodel` para la NPU con pesos S4 y estados ocultos en bf16, mientras que las 10 capas restantes y la cabeza LM se ejecutan en la CPU de la Pi 5 en INT4 con kernels NEON/OpenMP. El sistema incorpora decodificación especulativa con un draft de Qwen2.5-Coder-0.5B-Instruct (también INT4, en CPU) y verificación de 6 candidatos (`m6`, `k=5`), además de KV prefix-aliasing para compartir buffers entre buckets de verificación.

Es relevante porque demuestra que un modelo de código de 14B parámetros puede servir peticiones con tool calling compatible con OpenAI en un dispositivo de ~15 W de consumo, con una ventana de contexto de 4.095 tokens. El coste es una velocidad de decodificación de ~5,6 tok/s y una tasa de aceptación especulativa del 87%, suficiente para usos interactivos ligeros pero no para producción de alto throughput.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5-Coder), dividido en 38 capas NPU + 10 capas CPU |
| Parámetros totales | 14B (modelo base Qwen2.5-Coder-14B-Instruct) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.095 tokens (4K) |
| Tipos de cuantización | S4 en capas NPU; INT4 block-32 asimétrico con signo en capas CPU, cabeza LM y draft; embeddings en bf16 |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.axmodel` (NPU) + binarios INT4/bf16 mmap para CPU; no es safetensors ni GGUF |
| Modelo base | Qwen/Qwen2.5-Coder-14B-Instruct y Qwen/Qwen2.5-Coder-0.5B-Instruct |
| Tamaño del repositorio | 10,7 GB |
| Hardware objetivo | Raspberry Pi 5 8 GB (ARM64 con asimddp/NEON) + Axera AX8850/AX650N M.2 |
| Runtime | littlebit.axcl (AXCL 3.6.4+) |
| Ventana de prefill | 6 tokens por ciclo, shape groups [512, 2048, 3968] |

## Arquitectura y entrenamiento

El paquete no entrena pesos nuevos: reutiliza los pesos de Qwen2.5-Coder-14B-Instruct (Apache-2.0) y los redistribuye en un formato ejecutable sobre el acelerador Axera. La compilación la realiza Axera Pulsar2, que genera 38 `.axmodel` con pesos S4, estados ocultos bf16, `kv_cache_len=4095` y `prefill_len=6`. El KV prefix-aliasing nativo en C++ comparte los buffers `K_cache`/`V_cache` entre los buckets de verificación (202 → 176,5 MiB por capa), lo que permite encajar las 38 capas en 6.718 MiB de los 7.040 MiB de CMM disponibles, con 18 MiB de limpieza en reposo.

Las 10 capas restantes (38 a 47) y la cabeza LM se ejecutan en la CPU de la Pi 5 con cuantización INT4 block-32 asimétrica con signo, atención GQA paralelizada con NEON y 4 hilos para la verificación de lote 6. La cabeza LM densa (5120 → 152.064) se divide en etapas `b4+b2` que omiten filas candidatas cuando el draft falla pronto (5,623 filas de media en la suite de 5 prompts). El draft es un Qwen2.5-Coder-0.5B-Instruct completo de 24 capas en INT4 que corre íntegramente en CPU (35,154 tok/s, 352 MiB de RAM, 0 MiB de CMM). La decodificación especulativa usa `m6` (`k=5`): el draft propone 6 tokens y la NPU verifica el lote.

No se documentan en la información disponible los detalles del entrenamiento original de Qwen2.5-Coder (número de tokens, composición del dataset, RLHF/DPO); esos datos corresponden a la technical report de Qwen y no se reproducen aquí.

## Capacidades

- Generación de texto y código en inglés, con calidad derivada del modelo base Qwen2.5-Coder-14B-Instruct.
- Razonamiento de código: la suite HumanEval-50 medida alcanza 40/50 `pass@1` (80,0%) con `max_tokens=384`.
- Tool calling / function calling compatible con la API de OpenAI (formato `tool_calls`, rol `tool` en la respuesta).
- Streaming de respuestas vía servidor HTTP compatible con OpenAI en el puerto 8080.
- Conversaciones multi-turno dentro de la ventana de 4.095 tokens (probado con un flujo de 2 turnos con `get_weather("Paris")`).
- Decodificación especulativa con draft de 0.5B y verificación de 6 candidatos (`m6`, `k=5`).
- KV prefix-aliasing para reutilizar buffers entre buckets de verificación.
- No se documentan capacidades de visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistente de código en el borde: desplegar el servidor OpenAI-compatible en una Pi 5 con AX8850 para autocompletado y generación de funciones en un entorno sin conectividad, con 4K de contexto suficiente para archivos individuales y prompts de sistema.
- Automatización de tareas de CI ligera: usar el endpoint HTTP para generar parches o tests en un runner ARM de bajo consumo, aprovechando el tool calling para invocar scripts de build y validación.
- Prototipado de agentes con tool calling: el soporte de `finish_reason: "tool_calls"` y del rol `tool` permite construir bucles de agente multi-paso en hardware embebido, útil para demos y validación de flujos antes de migrar a GPUs.
- Educación y laboratorios: ejecutar un modelo de 14B real en un SBC de ~15 W permite enseñar cuantización, decodificación especulativa y particionado NPU/CPU con hardware asequible.
- Asistencia en dispositivos de campo: escenarios de mantenimiento o inspección donde se necesita generación de código o scripts in situ sin depender de la nube, con latencia de ~5,6 tok/s aceptable para respuestas cortas.
- Evaluación de runtimes NPU: servir como banco de pruebas para medir aceptación especulativa, throughput de prefill y decodificación en AX8850 antes de portar otros modelos al mismo stack.
- Chat técnico de alcance limitado: con 4K de contexto y velocidades de 4,3–7,7 tok/s, encaja en asistentes de documentación o consultas puntuales donde la latencia no es crítica.

## Benchmarks y rendimiento

Resultados medidos por el autor en Raspberry Pi 5 8 GB + AX8850, salvo donde se indique referencia externa.

| Benchmark | Resultado | Notas |
|---|---:|---|
| HumanEval-50 `pass@1` (`seed=2029`, `max_tokens=384`) | 40/50 (80,0%) | 8 fallos por assert, 1 runtime, 1 sintaxis; 41/50 sin truncar |
| HumanEval referencia BF16 oficial (164 tareas) | 89,6% | Technical report de Qwen, conjunto completo |
| Prefill agregado (HumanEval-50) | 7,651 tok/s | 9.501 tokens de prompt, 1.241,8 s |
| Decode agregado (HumanEval-50) | 5,619 tok/s | 8.173 tokens generados, 1.454,6 s; mediana 5,689, pico 6,424 |
| Aceptación del draft especulativo | 87,132% | 6.683/7.670 tokens, 5,328 tokens/ciclo |
| Suite de código de 5 prompts | 5,388 tok/s decode | 2,77× frente a baseline secuencial 1K (1,946 tok/s) |
| Suite de código de 5 prompts, prefill | 5,642 tok/s | 362/363 tokens coincidentes con referencia |
| Probe 4K, prompt 512 tokens | 7,413 tok/s prefill / 4,739 tok/s decode | 96 tokens generados, 100% aceptación |
| Probe 4K, prompt 1.500 tokens | 5,938 tok/s prefill / 4,350 tok/s decode | 96 tokens generados, 100% aceptación |
| Tool call 2 turnos, turno 1 | 6,343 tok/s decode / 5,388 tok/s prefill | 119 → 24 tokens, `finish_reason: "tool_calls"` |
| Tool call 2 turnos, turno 2 | 4,505 tok/s decode / 7,661 tok/s prefill | 183 → 16 tokens, respuesta fundamentada |
| Térmica | 44 °C NPU / 52,1 °C CPU | `throttled=0x0` |

## Requisitos de hardware

- Raspberry Pi 5 de 8 GB obligatoria (ARM64 con `asimddp`/NEON); no funciona en Pi sin el acelerador.
- Acelerador Axera AX8850 / AX650N en formato M.2 con 7.040 MiB de CMM y AXCL 3.6.4 o superior.
- Espacio en disco: ~10 GiB para los directorios del modelo y ~12 GiB libres recomendados en `~/dev/littlebit.axcl`.
- RAM de host: 352 MiB para el draft 0.5B INT4, más el resto del runtime y las capas CPU.
- No cabe en GPU de consumo ni en CPU sola: las capas `.axmodel` no se ejecutan sin la NPU; para CPU pura el autor remite a GGUF con llama.cpp u Ollama.
- Despliegue mediante el runtime littlebit.axcl y el script `benchmarks/m62/serve_14b_m6_4k.sh`, que expone un servidor HTTP compatible con OpenAI en `:8080`.
- Carga inicial de ~60–90 segundos; apagado limpio vía `POST /shutdown` que devuelve la CMM a 18 MiB en reposo.
- Throughput medido: ~5,6 tok/s de decodificación y ~7,7 tok/s de prefill en HumanEval-50; hasta 4,7 tok/s de decode con prompts de 512 tokens en contexto 4K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-14B-Instruct (original) | 14B | 32.768 tokens (modelo base) | safetensors, GPU/CPU | Apache-2.0 | Hugging Face |
| Este paquete (AX8850-4K) | 14B | 4.095 tokens | `.axmodel` + INT4, Pi 5 + AX8850 | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 tokens | safetensors/GGUF, GPU/CPU | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct (draft) | 0,5B | 32.768 tokens | safetensors/GGUF, CPU | Apache-2.0 | Hugging Face |

La comparación relevante es frente al modelo original: este paquete sacrifica contexto (4K frente a 32K) y velocidad para poder ejecutarse en hardware embebido con NPU. Frente a alternativas GGUF de 7B en CPU pura, ofrece más parámetros efectivos pero depende de hardware Axera específico.

## Limitaciones y advertencias

- Contexto limitado a 4.095 tokens; prompts o conversaciones más largas requieren truncado o resumen previo.
- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está validado.
- Rendimiento degradado frente al BF16 original: 80,0% en HumanEval-50 frente al 89,6% de referencia del conjunto completo, con un fallo por truncamiento a 384 tokens.
- Dependencia de hardware muy específica: sin AX8850/AX650N y AXCL 3.6.4+ el paquete no es ejecutable; no hay ruta CPU-only.
- Riesgo de alucinación inherente al modelo base, agravado por la cuantización S4/INT4 y la ventana corta.
- La cuantización INT4 block-32 y la división NPU/CPU pueden introducir diferencias numéricas frente al modelo original; el autor reporta 362/363 tokens coincidentes en una suite corta, no una equivalencia general.
- Licencia Apache-2.0 en pesos y código, pero el SDK, drivers y firmware de AXCL/AXEngine no se incluyen y deben instalarse por separado bajo sus propios términos.
- No se han publicado evaluaciones independientes; todos los benchmarks proceden del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación de la comunidad.
- La fecha de creación indicada (2026-12-06) es posterior a la del conocimiento habitual del modelo base; conviene verificar la integridad con `SHA256SUMS.txt`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Seahop/Qwen2.5-Coder-14B-Instruct-AX8850-4K
- Runtime littlebit.axcl: https://github.com/stevef1uk/littlebit.axcl
- Guía de inicio del runtime: https://github.com/stevef1uk/littlebit.axcl/blob/main/GETTING_STARTED.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Modelo draft: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
