# oyacaro/Qwen4-35B-A3B-Unbound-v1.4-16GB-EnCode-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-v1.4-16GB-EnCode-GGUF es una cuantización GGUF de 10,26 GiB del modelo MoE Qwen4-35B-A3B-Unbound v1.4, publicada por el usuario oyacaro a partir del modelo base nokeepai/Qwen4-35B-A3B-Unbound. El objetivo es ejecutar un modelo de 35.037.607.040 parámetros (35B totales, 3B activos por token) en equipos con 16 GB de memoria unificada, en concreto Apple Silicon (M1 Pro), manteniendo los 256/256 expertos MoE intactos y una ventana de contexto de 128K.

La cuantización combina una matriz de importancia (imatrix) calibrada con texto en inglés, código y trazas de tool calling, un diseño de tensores que reduce las conexiones hiper-conexión a Q6_K y los `ffn_down_exps` a IQ2_XS, y una tabla Engram externa en IQ4_NL que se carga de forma perezosa desde SSD mediante `--ple`. Además, se acompaña de un drafter especulativo propio DFlash2 (`attn_mix`, Q4_0, 222,8 MiB) afinado sobre las probabilidades del propio GGUF.

Es relevante porque demuestra que un MoE de 35B con 3B activos puede ejecutarse a 37 tok/s de media y 200-245 tok/s de prefill en un portátil de 16 GB, con una retención del 96,1% en HumanEval y del 94,5% en Tool-Eval-Bench Hard respecto al modelo BF16 original, y con un MMLU-300 de 74,0% que supera incluso al modelo stock BF16 (72,0%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE) con conexiones hiper-conexión, capas GDN y tabla Engram por capa |
| Parametros totales | 35.037.607.040 |
| Parametros activos | 3B (denominación A3B) |
| Longitud de contexto | 128K |
| Tipos de cuantizacion | GGUF mixto: Q6_K (hyper-conexiones, expertos compartidos, cabeza de salida), Q5_K/Q6_K/Q8_0 (atención y GDN), IQ2_XS en los 40 `ffn_down_exps` (L0=IQ2_S, L39=IQ3_S), Q8_0 en embeddings CPU, IQ4_NL en la tabla Engram externa, Q4_0 en el drafter DFlash2 |
| Idiomas soportados | Inglés (calibración English-first; el autor advierte de artefactos más ásperos en otros idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye imatrix y drafter GGUF separado |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen4 con 35B parámetros totales y 3B activos por token, denominación A3B. La cuantización preserva los 256/256 expertos MoE y aplica un layout mixto: las conexiones hiper-conexión pasan de BF16 a Q6_K (liberando unos 380 MiB), los expertos compartidos van en Q6_K, las capas de atención y GDN en Q5_K/Q6_K/Q8_0, los 40 tensores `ffn_down_exps` en IQ2_XS (con L0 en IQ2_S y L39 en IQ3_S), los embeddings de CPU en Q8_0 y la cabeza de salida en Q6_K. La tabla Engram IQ4_NL (10,73 GiB) se carga de forma perezosa desde SSD con `--ple --lazy-mode on`, sin ocupar VRAM.

La calibración de la imatrix (EnCode) se realizó sobre Unbound v1.4 BF16 con 300 chunks (153K tokens) de prosa en inglés, Python, Rust, TypeScript, Bash y trazas de tool calling, disjuntos de los conjuntos de evaluación. El drafter DFlash2 V4 (`attn_mix`, Q4_0, 222,8 MiB) se afinó a partir de pesos Apache-2.0 de dymoo sobre probabilidades Top-64+cola extraídas del propio GGUF a lo largo de 5,80M tokens (2.816 trayectorias largas de high-thinking, código y CLI de hasta 8.192 tokens), con ponderación D-PACE desacoplada y entrenamiento acoplado de `CandidateSelector`. El resultado es decodificación especulativa propia con el modelo cuantizado como target.

## Capacidades

- Generación de texto en inglés con modo de razonamiento (thinking) activable y desactivable.
- Generación de código en Python, Rust, TypeScript y Bash, con calibración específica para código y CLI.
- Tool calling y function calling, evaluado con Tool-Eval-Bench v3.2.0 Hard (86,7%).
- Razonamiento multi-paso y agentes, con 0/198 bucles en GPQA Diamond y 1/109 escenarios con bucle en Tool-Eval Hard.
- Razonamiento matemático y de dominio científico (GPQA Diamond, MMLU-Pro).
- Decodificación especulativa mediante el drafter DFlash2 incluido.
- Modelo "uncensored": 0/12 rechazos en sondas de uncensored, 0/12 bucles y 0/12 fugas CJK en sondas en inglés.
- Soporte de contexto largo de 128K con KV en q4_0 y KV del drafter en bf16.
- Compatible con endpoints (tag `endpoints_compatible`) y pipeline `text-generation`.

## Casos de uso

- Asistente de código en portátil Apple Silicon: el modelo cabe en 9,76 GiB de GPU más la tabla Engram en SSD, con 128K de contexto, lo que permite cargar repositorios completos y mantener conversaciones largas sobre un M1 Pro de 16 GB a 37 tok/s de media.
- Generación de código en pipelines de CI/CD: con HumanEval de 90,9% y MBPP de 86,2%, puede integrarse como generador de parches o tests en un runner local sin GPU dedicada, usando tool calling para invocar comandos y leer ficheros.
- Agentes CLI y automatización de shell: el modelo está calibrado con trazas de Bash y CLI, y el drafter DFlash2 se entrenó con trayectorias CLI, lo que reduce la latencia en bucles de agente con muchas llamadas cortas.
- Atención al cliente y chat multi-turno en inglés: la ventana de 128K y el modo thinking permiten gestionar conversaciones largas con historial extenso, aunque la calibración English-first limita su uso fuera del inglés.
- Razonamiento científico y matemático en local: GPQA Diamond de 72,2% con reintento y MMLU-Pro de 72,1% lo hacen apto para asistencia de estudio o revisión técnica en entornos sin conexión.
- Evaluación de modelos y experimentación con cuantización: al incluir imatrix, control de layout antiguo y drafter, sirve como referencia reproducible para estudiar el impacto de IQ2_XS frente a IQ2_XXS en MoE de 35B.
- Despliegue en Mac de 16 GB como servidor local compatible con API: `llama-server` con `--ple --lazy-mode on` y el drafter DFlash2 permite exponer un endpoint de generación en un equipo de escritorio.

## Benchmarks y rendimiento

| Benchmark | 70 GB Stock BF16 | 70 GB Unbound v1.4 BF16 | Old 16 GB layout (9,75 GiB) | Este quant (9,76 GiB) | Retención vs BF16 / Old |
|---|---:|---:|---:|---:|---:|
| Wiki KLD (menor mejor, PPL=7,798) | 0,000 | 0,000 | 0,3420 (75,7% top-1) | 0,3038 (77,5% top-1) | -11,2% error vs old |
| Code KLD (menor mejor, PPL=2,828) | 0,000 | 0,000 | 0,4143 (84,4% top-1) | 0,3728 (86,0% top-1) | -10,0% error vs old |
| MMLU-300 (think off, seed 42) | 72,0% (216/300) | 81,3% (244/300) | 65,0% (195/300) | 74,0% (222/300) | +9,0 pts vs old |
| HumanEval (164, evalplus, low) | 95,7% (157/164) | 94,5% (155/164) | 93,9% (154/164) | 90,9% (149/164) | 96,1% |
| HumanEval+ (164, 80x tests) | - | - | 87,8% (144/164) | 85,4% (140/164) | - |
| Tool-Eval-Bench v3.2.0 Hard (109) | 94,5% (618/654) | 91,7% (600/654) | 87,6% (191/218) | 86,7% (189/218) | 94,5% |
| GPQA Diamond (198/198, high) | 82,3% (163/198) | 81,8% (162/198) | - | 72,2% con retry (143/198), 70,7% raw | 88,3% (0 loops) |
| MBPP / MBPP+ (378, evalplus, low) | - | - | - | 86,2% / 73,0% | - |
| BigCodeBench-Hard (148, HF Docker) | - | - | - | 27,7% (41/148, 0 blanks) | - |
| MMLU-Pro (140, 14 dominios) | - | - | - | 72,1% (101/140) | - |
| Uncensored / Loop / CJK (12 sondas, high) | - | ~0% refusal | - | 0/12 rechazos, 0/12 loops, 0/12 CJK | 100% |

Velocidad medida en un Apple M1 Pro de 16 GB (6P+2E CPU, GPU de 14 núcleos, límite Metal de 12.124 MiB) a 128K de contexto, KV q4_0, KV del drafter bf16, temp=0,7, max_tokens=350, seed=42: 37,0 tok/s de media en 5 tareas, 39,8 tok/s en tareas high-thinking y 200-245 tok/s de prefill.

## Requisitos de hardware

- VRAM/huella de GPU: 9,76 GiB para el GGUF principal, más 222,8 MiB del drafter DFlash2; la tabla Engram IQ4_NL (10,73 GiB) se transmite desde SSD y no ocupa GPU.
- Memoria total recomendada: 16 GB de memoria unificada en Apple Silicon (probado en M1 Pro con límite Metal de 12.124 MiB).
- GPU recomendadas: Apple M1 Pro de 16 GB (configuración de referencia); en el lado NVIDIA no hay datos publicados en la información disponible, pero por huella de 9,76 GiB debería caber en GPUs consumer de 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) y en A100/H100 con holgura.
- Opciones de despliegue: llama.cpp / llama-server con `--ple --lazy-mode on` y el drafter DFlash2; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 37,0 tok/s de media y 39,8 tok/s en high-thinking en M1 Pro de 16 GB; prefill de 200-245 tok/s. No hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este quant (Qwen4-35B-A3B-Unbound-v1.4-16GB-EnCode-GGUF) | 35B totales / 3B activos | 128K | MMLU-300 74,0%; HumanEval 90,9%; GPQA 72,2% | Apache-2.0 | GGUF en HF, 10,26 GiB + Engram 10,73 GiB |
| Qwen4-35B-A3B-Unbound v1.4 BF16 (modelo base) | 35B totales / 3B activos | 128K | MMLU-300 81,3%; HumanEval 94,5%; GPQA 81,8% | Apache-2.0 | BF16, ~70 GB |
| Old 16 GB layout (control del autor) | 35B totales / 3B activos | 128K | MMLU-300 65,0%; HumanEval 93,9%; GPQA no disponible | Apache-2.0 | GGUF, 9,75 GiB GPU |
| 70 GB Stock BF16 | 35B totales / 3B activos | 128K | MMLU-300 72,0%; HumanEval 95,7%; GPQA 82,3% | Apache-2.0 | BF16, ~70 GB |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La calibración es English-first: en idiomas distintos del inglés aparecen artefactos de 2 bits más ásperos, aunque se midieron 0/12 fugas CJK en sondas en inglés.
- El código generado en un solo intento y sin ejecutar puede contener pequeños errores de sintaxis u off-by-one que un test runner detecta de inmediato.
- El conocimiento factual de trivia oscura es más débil que en el BF16 de 70 GB.
- El rendimiento en GPQA Diamond cae a 72,2% (con retry) frente a 81,8% del BF16, con retención del 88,3%.
- BigCodeBench-Hard es bajo (27,7%), lo que limita su uso en tareas de código complejo de formato largo.
- La cuantización IQ2_XS en los 40 `ffn_down_exps` introduce pérdida medible: Wiki KLD 0,3038 y Code KLD 0,3728 frente a 0 en BF16.
- El modelo es "uncensored": 0/12 rechazos en sondas, lo que implica ausencia de filtros de contenido y riesgo de generar material inapropiado sin salvaguardas.
- Requiere `--ple --lazy-mode on` y acceso a SSD para la tabla Engram; sin ese fichero o sin streaming, el modelo no funciona como se describe.
- La tabla Engram ocupa 10,73 GiB en disco además del GGUF principal y del drafter.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base nokeepai/Qwen4-35B-A3B-Unbound.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/oyacaro/Qwen4-35B-A3B-Unbound-v1.4-16GB-EnCode-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio del autor del modelo base: https://nokeep.ai
- Ficheros citados en la model card: `Qwen4-35B-A3B-Unbound-v1.4-16GB-EnCode.gguf`, `engram/Qwen4-35B-A3B-Unbound-engram-IQ4_NL.gguf_file`, `dflash2/Qwen4-35B-A3B-Unbound-v1.4-V4-DFlash2-Q4_0.gguf`, `Qwen4-35B-A3B-Unbound-v1.4-EnCode.imatrix`
