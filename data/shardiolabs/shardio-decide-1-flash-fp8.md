# shardiolabs/shardio-decide-1-flash-FP8

## Resumen

Shardio Decide 1 Flash FP8 es la variante cuantizada en FP8 de Shardio Decide 1 Flash, un modelo de decisión textual desarrollado por Shardio Labs sobre el backbone Qwen/Qwen3.5-9B. No es un modelo generativo al uso: implementa la API `POST /v1/systemone` de Shardio Keystone y, dado un `state` de texto y un conjunto de `questions` tipadas (`noul`, `choice`, `score`), devuelve respuestas estructuradas con probabilidades calibradas generando cero tokens de salida (`output_tokens: 0`). Está pensado para sustituir a la generación autoregresiva en tareas de clasificación y selección, reduciendo la latencia a decenas de milisegundos.

La arquitectura combina un backbone híbrido Gated DeltaNet + GQA que procesa el documento de forma causal y una cola bidireccional con la pregunta, el catálogo de opciones y 16 tokens marcadores aprendidos, puntuada por unos `DecisionHeads` de tipo Set-Transformer de 2 capas que leen 4 capas del backbone. La versión FP8 usa cuantización FineGrainedFP8 (`128×128` E4M3), reduciendo los pesos del backbone de 15,6 GiB (BF16) a 9,2 GiB (-41,2 %).

Su relevancia reciente radica en el enfoque "zero-output-tokens": en servidores con caché de prefijo compartido permite evaluar múltiples preguntas sobre un mismo documento (passes > 1) con latencias de 21,5 ms (BF16) y 26,5 ms (FP8) p50 en una H100 SXM, además de una calibración destacada (ECE de 0,0122 en FP8 sobre CV de 5 folds).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone híbrido Gated DeltaNet + GQA (Qwen3.5-9B) con cola bidireccional y DecisionHeads Set-Transformer de 2 capas sobre 4 capas del backbone |
| Parametros totales | No disponible (backbone derivado de Qwen/Qwen3.5-9B; pesos backbone 9,2 GiB en FP8, 15,6 GiB en BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por defecto; soporta `--max-context 65536` (probado con sonda needle a 34.380 tokens) |
| Tipos de cuantizacion | FineGrainedFP8 (128×128 E4M3) y BF16 |
| Idiomas soportados | Inglés y multilingüe (dev Global-MMLU-Lite en 6 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 9,9 GB) |

## Arquitectura y entrenamiento

El modelo parte del backbone híbrido Qwen/Qwen3.5-9B (Gated DeltaNet + GQA). El documento `state` se lee de forma causal; a continuación se codifica una cola bidireccional que contiene la pregunta y el catálogo de opciones, seguida de 16 tokens marcadores fijos aprendidos, un marcador de decisión y slots de papeleta para las opciones. Unas `DecisionHeads` de Set-Transformer de 2 capas, que explotan 4 capas intermedias del backbone, puntúan las opciones. Las opciones de elección se ordenan canónicamente (0 cambios en 90 familias de simetría) y las probabilidades se calibran mediante una calibración por longitud con CV de 5 folds a nivel de pregunta, alcanzando un ECE de 0,0161 en BF16 y 0,0122 en FP8.

Los manifiestos de entrenamiento, long-context y pulido registran corpus públicos permisivos (Apache-2.0, MIT, CC-BY-4.0, ODC-BY). La auditoría de datos filtró 19 coincidencias y no dejó coincidencias de hash ni de 13-gramas sin resolver frente a 6.349 filas de evaluación protegidas. El entrenamiento incluyó 4.230 peticiones en formato Paperclip procedentes de 2.115 documentos sintéticos, de las que 2.100 se reutilizaron en la fase final de pulido, sin coincidencias exactas con los 60 documentos de evaluación. No se especifica en la información disponible si hubo RLHF o DPO ni el número total de tokens de entrenamiento.

## Capacidades

- Clasificación y decisiones tipadas: preguntas `noul` (sí/no), `choice` (selección entre opciones) y `score` (puntuación), devolviendo respuestas estructuradas y probabilidades calibradas.
- Modo de cero tokens generados (`output_tokens: 0`): la inferencia no produce texto autoregresivo, solo puntuaciones y etiquetas.
- Evaluación multi-pregunta sobre un mismo documento: el servidor cachea el prefijo de entrada y evalúa cada pregunta contra él (`passes > 1`).
- Calibración de probabilidades a nivel de pregunta con ECE medido entre 0,0118 y 0,0283 en When2Call Full según precisión.
- Multilingüismo: evaluación en 6 idiomas en Global-MMLU-Lite.
- Capacidad de contexto largo: probado con una sonda needle a 34.380 tokens y `--max-context 65536`.
- Compatibilidad con el ecosistema Shardio Keystone mediante la API `POST /v1/systemone`.
- No se reportan capacidades de generación de texto libre, visión, audio, tool calling ni agentes; el modelo está orientado exclusivamente a decisión y clasificación.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: dado un mensaje entrante y un catálogo de categorías tipadas como `choice`, el modelo devuelve la categoría y su probabilidad en una sola pasada sin generar texto, lo que permite latencias de ~52 ms p50 en paneles HTTP de 100 filas.
- Filtrado de seguridad y moderación: preguntas `noul` sobre si un texto infringe una política concreta, con probabilidad calibrada (ECE ~0,02 en FP8) para fijar umbrales operativos ajustables.
- Evaluación de documentos con múltiples criterios: sobre un mismo informe, lanzar 15 preguntas `score` o `noul` aprovechando la caché de prefijo (`passes > 1`), reduciendo el coste de re-codificar el documento.
- Selección de candidatos en pipelines de contratación o revisión: preguntas `choice` entre opciones ordenadas canónicamente, con simetría verificada (0 flips en 90 familias) para evitar sesgos por el orden de las opciones.
- Clasificación de reseñas o feedback (por ejemplo, categorías de utilidad de producto al estilo Amazon ESCI) con probabilidades calibradas para alimentar sistemas de ranking.
- Reranking de resultados de búsqueda: el uso del modelo como puntuador en probe tipo BRIGHT (nDCG@10 de 0,9642 en BF16 y 0,9765 en FP8 sobre 14 negativos muestreados).
- Verificación de hechos o preguntas de comprensión en contextos muy largos (hasta 65.536 tokens con `--max-context`), como sondas needle o evaluación de documentos largos con truncado head+tail.
- Automatización de decisiones de inversión o scoring cuantitativo: preguntas `noul` de "¿debería ejecutarse?" con umbral de probabilidad calibrado, sin coste de generación de tokens.

## Benchmarks y rendimiento

Evaluación de seis suites con pesos del índice Artificial Analysis v2.1 (`aa_v21_proxy`, proxy auto-evaluado, no envío oficial), con CIs por bootstrap de 5.000 réplicas emparejadas:

| Modelo | Paperclip (30%) | EvalSafe (15%) | Omniscience (15%) | HLE-MC (15%) | Symmetry (15%) | When2Call (10%) | Seis suites | IC 95% vs GLiDE-9B |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Shardio Decide 1 | 86,61 | 81,05 | 90,48 | 38,80 | 99,92 | 92,56 | 81,78 | +8,92 [+6,19; +11,42] |
| Shardio Decide 1 Flash | 74,14 | 75,63 | 86,45 | 39,35 | 99,84 | 91,15 | 76,55 | +3,69 [+1,07; +6,26] |
| Shardio Decide 1 Flash FP8 | 71,70 | 75,05 | 86,73 | 39,84 | 99,79 | 91,57 | 75,88 | +3,02 [+0,29; +5,68] |
| fastino/GLiDE-9B | 54,05 | 81,78 | 90,51 | 44,72 | 99,86 | 91,14 | 72,86 | línea base |
| Clef-Flash (v1) | 54,59 | 75,99 | 91,18 | 43,63 | 96,82 | 79,75 | 70,50 | — |
| Nemotron 3.5 Decision 8B | 46,14 | 81,25 | 90,45 | 44,80 | 99,95 | 91,05 | 70,41 | — |

Sin Paperclip, el re-ponderado de las otras cinco suites da 77,58 (BF16) / 77,67 (FP8) para Shardio Decide 1 Flash frente a 80,92 de GLiDE-9B y 80,82 de Nemotron 8B. FP8 frente a BF16: -0,67 [-1,54; -0,02].

Evaluaciones adicionales (dev y completas):

| Evaluación | Muestra | Flash BF16 | Flash FP8 |
|---|---:|---:|---:|
| When2Call Full | n=3.652 (acc / ECE) | 89,84 % / 0,0118 | 90,22 % / 0,0283 |
| When2Call dev | n=100 | 91,00 % / 0,0616 | 92,00 % / 0,0898 |
| Global-MMLU-Lite dev | n=90 (6 idiomas) | 82,22 % / 0,0812 | 84,44 % / 0,1180 |
| MMLU-Pro dev | n=70 (10 opciones) | 67,14 % / 0,1130 | 71,43 % / 0,1111 |
| Typed Decisions dev | n=120 | 63,83 % / 0,1025 | 64,17 % / 0,0797 |
| RewardBench-2 dev | n=120 (4 vías) | 65,83 % / 0,0850 | 65,83 % / 0,0806 |
| LongBench-v2 dev | n=60 (truncado head+tail 48k char) | 30,00 % / 0,2999 | 30,00 % / 0,3021 |
| Amazon ESCI dev | n=84 | 57,14 % / 0,1108 | 57,14 % / 0,0925 |
| BRIGHT (rerank probe) | n=14 (nDCG@10) | 0,9642 | 0,9765 |
| Sonda needle 34.380 tok | sí/no, `--max-context 65536` | p_true=0,8936 | p_true=0,9014 |

Latencia medida en 1× NVIDIA H100 SXM con `--cuda-graphs` (64–2.048 tokens): 21,5 ms p50 (p95 22,9 ms) en BF16 y 26,5 ms p50 (p95 27,4 ms) en FP8 en sonda HTTP de 30 repeticiones, con `max_drift: 0.0`. Panel HTTP de 100 filas en When2Call (FP8): 52,1 ms p50 y 94,6 ms p95.

## Requisitos de hardware

- VRAM para pesos del backbone: 9,2 GiB en FP8 y 15,6 GiB en BF16 (sin contar el overhead de activaciones, DecisionHeads y la caché de prefijo, no cuantificada en la información disponible).
- GPU de referencia en las mediciones: NVIDIA H100 SXM (1 GPU) y H200; una evaluación FP8 (When2Call Full) se ejecutó en RTX PRO 6000.
- En consumer GPU: los 9,2 GiB de pesos FP8 caben en tarjetas con 12 GB o más en teoría, aunque no se aportan mediciones en GPUs consumer; el repo tiene 9,9 GB.
- Opciones de despliegue: el modelo se sirve mediante Shardio Keystone con la API `POST /v1/systemone`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: p50 de 21,5 ms (BF16) y 26,5 ms (FP8) en H100 SXM con CUDA graphs; p50 de 52,1 ms en panel HTTP de 100 filas (FP8). Curiosamente, FP8 rindió más lento que BF16 con el kernel Triton W8A8 actual, pese a ahorrar un 41,2 % de memoria del backbone.
- Contexto máximo configurable: 32.768 tokens por defecto y hasta 65.536 con `--max-context 65536` (mayor consumo de VRAM por caché de prefijo, no cuantificado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Seis suites (AA v2.1 proxy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shardio Decide 1 Flash FP8 | Backbone 9B (pesos FP8 9,2 GiB) | 32.768 por defecto; 65.536 opcional | 75,88 | Apache-2.0 | Hugging Face: shardiolabs/shardio-decide-1-flash-FP8 |
| Shardio Decide 1 Flash (BF16) | Backbone 9B (15,6 GiB BF16) | ídem | 76,55 | Apache-2.0 | Hugging Face: shardiolabs/shardio-decide-1-flash |
| fastino/GLiDE-9B | 9B | No disponible | 72,86 | No disponible | Open checkpoint 9B (no GLiDE v1.3 hosted) |
| Clef-Flash (v1) | 9B | No disponible | 70,50 | No disponible | Open v1 9B (no Clef 2) |
| Nemotron 3.5 Decision 8B | 8B | No disponible | 70,41 | No disponible | No disponible |

El modelo líder de la comparativa es Shardio Decide 1 (versión completa, 81,78), del mismo laboratorio y fuera del alcance de esta ficha; su ventaja principal es Paperclip (86,61 frente a 74,14/71,70 del Flash). En el resto de las suites, GLiDE-9B y Nemotron 8B superan a Flash cuando se excluye Paperclip, lo que debe considerarse al interpretar el compuesto.

## Limitaciones y advertencias

- El rendimiento en Paperclip domina el compuesto; sin Paperclip, Shardio Decide 1 Flash queda por detrás de GLiDE-9B y Nemotron 8B (77,58/77,67 frente a 80,92/80,82).
- Evaluación auto-realizada por el autor (`aa_v21_proxy`), no es un envío oficial a Artificial Analysis; las cifras deben tomarse con cautela.
- Los benchmarks de Many-shot y LongBench-v2 son bajos (LongBench-v2 30,00 % tanto en BF16 como en FP8), por lo que no se recomienda para razonamiento complejo ni tareas de comprensión de contexto largo que no sean de decisión directa.
- La cuantización FP8 degrada ligeramente la precisión: -0,67 puntos en el compuesto (IC [-1,54; -0,02]) y el ECE sube en varios conjuntos (por ejemplo, When2Call Full de 0,0118 a 0,0283).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un checkpoint recién publicado sin validación externa.
- El repo de 9,9 GB y la dependencia de Shardio Keystone (`POST /v1/systemone`) implican acoplamiento al ecosistema del autor; no hay integración documentada con servidores de inferencia habituales.
- El modelo no genera texto: no apto para tareas que requieran una respuesta en lenguaje natural.
- Licencia Apache-2.0 permisiva, pero los corpus públicos citados (Apache-2.0, MIT, CC-BY-4.0, ODC-BY) y la auditoría de datos son responsabilidad del autor.
- Riesgo de alucinación no evaluado de forma específica (al no haber generación libre); las probabilidades calibradas reducen el problema de decisiones no fiables, pero no lo eliminan.
- Comportamiento en castellano no evaluado: las pruebas multilingües cubren 6 idiomas en Global-MMLU-Lite, sin detalle de cuáles.

## Enlaces

- Hugging Face: https://huggingface.co/shardiolabs/shardio-decide-1-flash-FP8
- Modelo padre BF16 (referenciado): https://huggingface.co/shardiolabs/shardio-decide-1-flash
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorios, papers, blogs y demos: no disponible en la información proporcionada.
