# Theunixroot/Qwen2.5-0.5B-FrankenEvo-CoderInstruct-Hybrid-30L

## Resumen

Qwen2.5-0.5B-FrankenEvo-CoderInstruct-Hybrid-30L es un modelo de lenguaje de 583,5 millones de parametros derivado de los modelos base Qwen/Qwen2.5-0.5B-Instruct y Qwen/Qwen2.5-Coder-0.5B-Instruct, publicado por el usuario Theunixroot en Hugging Face. No ha sido entrenado con gradientes: es el resultado de un proceso de fusion evolutiva (frankenmerge) que combina capas de ambos modelos base para construir una arquitectura hibrida de 30 capas, frente a las 24 capas de los originales.

El problema principal que aborda es la incompatibilidad entre las capacidades de los dos modelos base: Qwen2.5-0.5B-Instruct genera JSON estricto con alta fiabilidad (9/12 en el conjunto de evaluacion ciego) pero obtiene resultados muy bajos en autocompletado FIM (2/18), mientras que Qwen2.5-Coder-0.5B-Instruct domina FIM (8/18) y codigo formal (8/14) pero envuelve la salida JSON en bloques de codigo Markdown (0/12). El modelo hibrido busca cubrir ambos frentes sin reentrenamiento.

Es relevante porque demuestra que es posible mejorar el rendimiento de modelos de 0,5B mediante busqueda evolutiva de arquitectura sin paso de gradiente alguno, sobre hardware muy modesto (una GTX 1050 de 2 GB), y con el repositorio incluyendo formato BF16 para transformers y GGUF en Q8_0 y Q4_K_M para llama.cpp, LM Studio, Ollama y Continue.dev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 hibrido (30 capas, frankenmerge evolutivo de Qwen2.5-0.5B-Instruct y Qwen2.5-Coder-0.5B-Instruct) |
| Parametros totales | 583.507.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de servidor utiliza `-c 4096`) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (BF16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de dos bases de 24 capas y las recombina en una arquitectura de 30 pasos tras un proceso de busqueda evolutiva sin gradientes (zero-gradient), con un genoma reproducible (`genome_id: 10f9e1eb174d3038`) que se guarda en el propio repositorio como `genome.json`. La columna vertebral es Coder (`embed_src=Coder`) y la capa `Coder:L18` se elimina por completo (`step[24]=Coder:L17 → step[25]=Coder:L19`). La anatomia resultante incluye 27 capas puras de Coder, 0 capas puras de Instruct, 3 fusiones lineales `LINEAR(Instruct, Coder)` en el microcircuito recurrente `L4-L5` y 7 pasos en bucle (`loop_1`, `loop_2`, `loop_4`, `loop_6`).

El microcircuito recurrente `L4-L5` mezcla aproximadamente un 66-70% de Instruct y un 30-34% de Coder, y es el elemento que permite recuperar la puntuacion completa de JSON estricto de Instruct (9/12 = 75,0%) preservando a la vez la capacidad nativa de FIM (7/18 = 38,9%). Se utilizan bloques de bucle inicializados a cero y escalas residuales plegadas en `alpha` (`o_proj` y `down_proj`), con paridad FP32 verificada (`max_abs_diff = 0.0`) frente al modelo virtual de referencia. Las capas protegidas durante la evolucion fueron `[0, 1, 23]` y hay subcapas podadas plegadas a ceros exactos (`step[7].alpha_mlp=0.0` sobre `down_proj` y `step[8].alpha_attn=0.0` sobre `o_proj`). No se aplico RLHF, DPO ni ajuste fino adicional en esta fusion; el proceso completo consumio 0 EUR, 0 tokens de API y 0 gradientes sobre una unica GTX 1050 de 2 GB (`sm_61`).

## Capacidades

- Generacion de texto y respuestas conversacionales, heredadas de Qwen2.5-0.5B-Instruct.
- Generacion de codigo en el estilo de Qwen2.5-Coder-0.5B-Instruct, con corpus de evaluacion de codigo formal (14 casos en el conjunto ciego).
- Autocompletado nativo con formato FIM (fill-in-the-middle) mediante los tokens `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`.
- Generacion de JSON estricto: en el conjunto ciego obtiene 9/12 (75,0%), igual que Qwen2.5-0.5B-Instruct, y a diferencia de Coder no envuelve el JSON en bloques Markdown (0/12 en el modelo Coder base).
- Compatibilidad con plantilla de chat de Qwen (aplicable con `apply_chat_template`).
- Soporte como servidor compatible con API OpenAI via `llama-server`, lo que permite integrarlo en herramientas como Continue.dev.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada; la model card no lo menciona.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Autocompletado de codigo en editores integrados: el modelo mantiene formato FIM nativo (7/18 en el conjunto ciego), lo que permite su uso en plugins de autocompletado que envian prefijo y sufijo. La cuantizacion Q4_K_M ocupa 437 MiB y se carga en GPUs de 2 GB.
- Generacion de respuestas JSON para pipelines de API: con 9/12 en JSON estricto (75,0%) y sin bloques Markdown forzados, puede actuar como generador de pares clave-valor en flujos automatizados donde se necesita salida parseable sin postprocesado agresivo.
- Asistente local en portatiles con GTX 1050 o similar (2 GB de VRAM): el repositorio documenta benchmarks reales en esa GPU con llama.cpp, alcanzando 71,48 ± 0,33 tok/s (generacion) con Q8_0 y 90,34 ± 0,24 tok/s con Q4_K_M.
- Servidor local compatible con OpenAI API: con `llama-server` en el puerto 8081 puede integrarse en Continue.dev u otras herramientas que consuman la API chat completions, con una ventana de contexto configurable (el ejemplo usa 4096).
- Experimentacion en fusion de modelos: el genoma reproducible `10f9e1eb174d3038` y el codigo en `TheUnixRoot/franken-evo` permiten reproducir la busqueda evolutiva y adaptar la receta a otros pares de modelos Instruct+Coder.
- Generacion de fragmentos de codigo formal en entornos sin GPU dedicada: el modelo puede correr por CPU via llama.cpp (los GGUF Q8_0 y Q4_K_M estan pensados para ese caso), aunque los benchmarks publicados se ejecutaron en CUDA.
- Prototipado de motores de razonamiento basados en bucles recurrentes: la arquitectura incluye un microcircuito recurrente documentado y paridad verificado en FP32, lo que la convierte en una referencia para estudiar el efecto de bucles sobre tareas estructuradas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre dos suites: Evo (N=84, usada durante la evolucion) y G3 Blind Holdout (N=44, no vista durante la evolucion), con decodificacion greedy determinista (`temp=0`) y evaluacion por AST. En el conjunto ciego de 44 casos, cada acierto supone 2,27 puntos.

| Modelo | Capas | Evo (84) | Evo FIM (36) | Evo JSON (26) | Evo Formal (22) | G3 Blind (44) | G3 FIM (18) | G3 JSON (12) | G3 Formal (14) | Gap Evo→G3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct | 24 | 30/84 (35,7%) | 0/36 (0,0%) | 19/26 (73,1%) | 11/22 (50,0%) | 17/44 (38,6%) | 2/18 (11,1%) | 9/12 (75,0%) | 6/14 (42,9%) | +2,9 pts |
| Qwen2.5-Coder-0.5B-Instruct | 24 | 33/84 (39,3%) | 23/36 (63,9%) | 0/26 (0,0%) | 10/22 (45,5%) | 16/44 (36,4%) | 8/18 (44,4%) | 0/12 (0,0%) | 8/14 (57,1%) | -2,9 pts |
| Este modelo (10f9e1eb174d3038) | 30 | 42/84 (50,0%) | 18/36 (50,0%) | 18/26 (69,2%) | 6/22 (27,3%) | 21/44 (47,7%) | 7/18 (38,9%) | 9/12 (75,0%) | 5/14 (35,7%) | -2,3 pts |

Rendimiento en hardware (llama.cpp b13723, CUDA 12.4, `-ngl 99`, GTX 1050 sm_61):

| Formato | Tamano (MiB) | pp512 (tok/s) | tg128 (tok/s) | Smoke FIM (`fibonacci`) | Smoke JSON estricto |
|---|---:|---:|---:|---|---|
| safetensors BF16 | 1112,99 | — | — | finite=true, top1_match=true frente a FP32 | — |
| GGUF BF16 | 1118,80 | no ejecutado en Pascal sm_61 | no ejecutado en Pascal sm_61 | no ejecutado | no ejecutado |
| GGUF Q8_0 | 597,19 | 2395,72 ± 2,32 | 71,48 ± 0,33 | FAIL (AssertionError, `range(2, n)`) | PASS |
| GGUF Q4_K_M | 437,22 | 2170,45 ± 13,61 | 90,34 ± 0,24 | FAIL (AssertionError, `range(2, n)`) | PASS |

No se han publicado datos de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB para BF16 (tamano del safetensors: 1112,99 MiB), unos 600 MB para GGUF Q8_0 (597,19 MiB) y unos 440 MB para GGUF Q4_K_M (437,22 MiB), sin contar overhead de contexto y buffers de llama.cpp.
- GPU recomendadas: la model card indica que BF16 esta pensado para GPUs Ampere o superiores, mientras que Q8_0 y Q4_K_M se recomiendan para GPUs Pascal de 2 GB como la GTX 1050 (sm_61). No se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si; en GTX 1050 (2 GB, `sm_61`) con Q8_0 o Q4_K_M y `-ngl 99`, con los rendimientos adjuntos (pp512 ~2170-2395 tok/s y tg128 ~71-90 tok/s).
- Opciones de despliegue: `llama.cpp` (`llama-server` con descarga via `-hf Theunixroot/Qwen2.5-0.5B-FrankenEvo-CoderInstruct-Hybrid-30L:Q4_K_M`), LM Studio, Ollama y Continue.dev. Tambien es compatible con `transformers` (BF16, `trust_remote_code=False`, `device_map="auto"`), con tag `text-generation-inference` y con endpoints compatibles.
- Latencia y throughput: los publicados para GTX 1050 son pp512 2395,72 ± 2,32 tok/s (Q8_0) y 2170,45 ± 13,61 tok/s (Q4_K_M), y tg128 71,48 ± 0,33 tok/s (Q8_0) y 90,34 ± 0,24 tok/s (Q4_K_M). No se publican cifras de throughput para BF16 ni para otras GPUs.

## Comparativa con modelos similares

| Modelo | Capas | Parametros | G3 Blind (44) | G3 JSON (12) | G3 FIM (18) | Licencia | Repositorio |
|---|---:|---:|---:|---:|---:|---|---|
| Qwen2.5-0.5B-Instruct | 24 | ~0,5B (no disponible el dato exacto en la informacion) | 17/44 (38,6%) | 9/12 (75,0%) | 2/18 (11,1%) | Apache 2.0 (base) | Hugging Face Qwen/Qwen2.5-0.5B-Instruct |
| Qwen2.5-Coder-0.5B-Instruct | 24 | ~0,5B (no disponible el dato exacto en la informacion) | 16/44 (36,4%) | 0/12 (0,0%) | 8/18 (44,4%) | Apache 2.0 (base) | Hugging Face Qwen/Qwen2.5-Coder-0.5B-Instruct |
| Qwen2.5-0.5B-FrankenEvo-FastFIM-25L | 25 | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face Theunixroot/Qwen2.5-0.5B-FrankenEvo-FastFIM-25L |
| Este modelo (CoderInstruct Hybrid 30L) | 30 | 583.507.072 | 21/44 (47,7%) | 9/12 (75,0%) | 7/18 (38,9%) | Apache 2.0 | Hugging Face Theunixroot/Qwen2.5-0.5B-FrankenEvo-CoderInstruct-Hybrid-30L |

En el conjunto ciego G3 el modelo supera en 9,1 puntos a Qwen2.5-0.5B-Instruct y en 11,3 puntos a Qwen2.5-Coder-0.5B-Instruct, segun la propia model card. La comparativa de parametros de los modelos base se limita a su designacion nominal (0,5B); no se proporciona el conteo exacto de parametros de esos modelos.

## Limitaciones y advertencias

- En la tarea de codigo formal el modelo rinde peor que ambos bases: 5/14 (35,7%) frente a 6/14 de Instruct y 8/14 de Coder, y en Evo Formal cae a 6/22 (27,3%) frente a 45-50% de los originales.
- Los smoke tests FIM sobre los GGUF Q8_0 y Q4_K_M fallan con `AssertionError`, `range(2, n)`, mientras que los smoke JSON pasan. El autor no documenta la causa ni si afecta a usos reales de FIM.
- El GGUF BF16 no se probo en Pascal `sm_61`; en hardware antiguo es necesario usar Q8_0 o Q4_K_M.
- El modelo tiene muy pocas descargas y likes en el momento de la consulta (0 y 0); no hay validacion independiente de terceros de los resultados publicados.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; por su tamano (0,5B) es esperable en modelos de esta clase, pero no hay medicion en el material disponible.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Restricciones de uso comercial: la licencia es Apache 2.0, sin restricciones adicionales indicadas en el material, aunque el autor no aporta terminos especificos propios.
- La model card solo publica evaluaciones de las tareas FIM, JSON y codigo formal sobre conjuntos de 84 y 44 casos; no hay cobertura de razonamiento general, matematicas, QA ni conocimiento.
- Al ser una fusion evolutiva sin pasos de gradiente, el linaje de pesos esta documentado por genoma pero no existe un informe de estabilidad numerica mas alla de la paridad FP32 (`max_abs_diff = 0.0`) frente al modelo virtual.

## Enlaces

- Hugging Face: https://huggingface.co/Theunixroot/Qwen2.5-0.5B-FrankenEvo-CoderInstruct-Hybrid-30L
- Repositorio de codigo y genoma: https://github.com/TheUnixRoot/franken-evo
- Modelo complementario FastFIM: https://huggingface.co/Theunixroot/Qwen2.5-0.5B-FrankenEvo-FastFIM-25L
- Modelo base Instruct: Qwen/Qwen2.5-0.5B-Instruct (referenciado en metadatos; sin URL en la informacion proporcionada)
- Modelo base Coder: Qwen/Qwen2.5-Coder-0.5B-Instruct (referenciado en metadatos; sin URL en la informacion proporcionada)
