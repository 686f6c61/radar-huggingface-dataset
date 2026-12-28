# shardiolabs/shardio-decide-1-flash

## Resumen

Shardio Decide 1 Flash es un modelo de decisión textual publicado por Shardiolabs bajo licencia Apache-2.0, afinado a partir del backbone `Qwen/Qwen3.5-9B`. No es un modelo generativo al uso: recibe un estado textual y un conjunto de preguntas tipadas (`noul`, `choice`, `score`) y devuelve respuestas estructuradas con probabilidades calibradas sin generar ningún token (`output_tokens: 0`). Implementa la API `POST /v1/systemone` (etiqueta `api: decisions` de Shardio Keystone) y está etiquetado en Hugging Face como `text-classification`.

Su relevancia radica en el enfoque: sustituye la generación autoregresiva por un mecanismo de puntuación de opciones sobre un sufijo bidireccional con marcadores aprendidos y cabezas Set-Transformer, lo que reduce la latencia a decenas de milisegundos y permite reutilizar la caché del prefijo del documento cuando se evalúan varias preguntas sobre el mismo texto. Se distribuye en dos variantes: BF16 (15,6 GiB de pesos del backbone) y FineGrainedFP8 (9,2 GiB, E4M3 de 128×128, un 41,2 % menos de memoria).

El modelo está orientado a decisiones con probabilidades calibradas, no a chat ni a generación libre, y su evaluación se ha realizado con una réplica propia del índice de Artificial Analysis v2.1 (`aa_v21_proxy`), no con un envío oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + GQA (backbone `Qwen/Qwen3.5-9B`) con cabezas `DecisionHeads` de 2 capas tipo Set-Transformer sobre 4 capas del backbone |
| Parametros totales | 9B en el backbone (no se detalla el recuento exacto de las cabezas de decisión) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens por defecto; hasta 65.536 con `--max-context 65536` |
| Tipos de cuantizacion | BF16 y FineGrainedFP8 (E4M3, bloques 128×128) |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 16,8 GB) |

## Arquitectura y entrenamiento

El backbone es la arquitectura híbrida Gated DeltaNet + GQA de `Qwen/Qwen3.5-9B`. El modelo lee el estado del documento de forma causal y, a continuación, codifica un sufijo bidireccional que contiene la pregunta y el catálogo de opciones, seguido de 16 tokens marcadores aprendidos fijos, un marcador de decisión y ranuras de voto por opción. La puntuación final la producen unas `DecisionHeads` de 2 capas tipo Set-Transformer que operan sobre 4 capas muestreadas del backbone. Las opciones de tipo `choice` se ordenan de forma canónica (0 cambios en 90 familias de simetría) y las probabilidades se calibran mediante una calibración consciente de la longitud con validación cruzada de 5 pliegues a nivel de pregunta, con un ECE de CV de 0,0161 en BF16 y 0,0122 en FP8.

Los manifiestos guardados de entrenamiento, contexto largo y pulido registran corpus públicos permisivos (Apache-2.0, MIT, CC-BY-4.0 y ODC-BY). La auditoría de datos filtró 19 coincidencias y dejó cero coincidencias sin resolver de hash o de 13-gramas frente a 6.349 filas de evaluación protegidas. El entrenamiento incluyó 4.230 peticiones en formato Paperclip procedentes de 2.115 documentos sintéticos, de las cuales 2.100 se reutilizaron en la fase final de pulido, sin coincidencias exactas de documento con los 60 documentos de evaluación. No se informa del número total de tokens de entrenamiento ni de si se empleó RLHF o DPO.

## Capacidades

- Clasificación y decisión textual con preguntas tipadas: `noul` (sí/no/desconocido), `choice` (selección entre opciones) y `score` (puntuación).
- Devolución de probabilidades calibradas por opción, no solo la etiqueta ganadora.
- Evaluación de múltiples preguntas sobre un mismo documento con caché del prefijo compartido (`passes > 1`).
- Decisión con cero tokens generados (`output_tokens: 0`), lo que elimina la variabilidad de la decodificación.
- Soporte multilingüe declarado, con evaluación específica en 6 idiomas en Global-MMLU-Lite.
- Capacidad de contexto largo: sonda needle a 34.380 tokens con `p_true` de 0,8936 en BF16 y 0,9014 en FP8.
- Uso como re-ranker: sonda BRIGHT con nDCG@10 de 0,9642 (BF16) y 0,9765 (FP8).
- No se documentan capacidades de generación de texto libre, código, visión, audio, tool calling ni razonamiento agéntico multi-paso; el modelo está diseñado exclusivamente para decisiones.

## Casos de uso

- Enrutado y triaje de peticiones en producción: dada una consulta de usuario y un catálogo de departamentos o intenciones, el modelo devuelve probabilidades calibradas por opción en decenas de milisegundos, lo que permite fijar umbrales de confianza y derivar casos ambiguos a revisión humana.
- Moderación y cumplimiento: clasificar textos frente a preguntas tipadas de política (por ejemplo, si un contenido infringe una norma concreta) con `noul` y probabilidades calibradas, usando el ECE bajo (0,0161 en BF16) para definir umbrales operativos.
- Evaluación de documentos largos con cuestionarios: sobre un mismo documento de hasta 32.768 tokens se pueden lanzar varias preguntas reaprovechando la caché del prefijo, algo adecuado para revisiones de contratos, informes o expedientes con checklist.
- Re-ranking en pipelines de búsqueda: la sonda BRIGHT (nDCG@10 de 0,9642) indica que el modelo puede puntuar pares consulta-documento como etapa de reordenación tras un recuperador léxico o vectorial.
- Sistemas de recomendación de opciones: con preguntas de tipo `choice` y `score` se puede puntuar catálogos de productos o respuestas candidatas y ordenar por probabilidad, con la ventaja de que el orden de las opciones no altera el resultado (0 cambios en 90 familias de simetría).
- Control de calidad de anotaciones: validar etiquetas humanas en conjuntos de datos comparando la etiqueta asignada con la distribución de probabilidad del modelo y marcando los casos de baja confianza.
- Enrutado de herramientas en agentes sin generación: sustituir una llamada generativa por una decisión de bajo coste cuando solo se necesita elegir entre un conjunto cerrado de acciones, reduciendo latencia y coste por petición.

## Benchmarks y rendimiento

Evaluación propia de seis suites con pesos del índice Decision Index v2.1 de Artificial Analysis (`aa_v21_proxy`, no es un envío oficial), sobre H200/H100, con intervalos de confianza bootstrap pareados de 5.000 extracciones (`seed=42`):

| Modelo | Paperclip (30%) | EvalSafe (15%) | Omniscience (15%) | HLE-MC (15%) | Symmetry (15%) | When2Call (10%) | Puntuación seis suites | IC 95% vs GLiDE-9B |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Shardio Decide 1 | 86,61 | 81,05 | 90,48 | 38,80 | 99,92 | 92,56 | 81,78 | +8,92 [+6,19, +11,42] |
| Shardio Decide 1 Flash | 74,14 | 75,63 | 86,45 | 39,35 | 99,84 | 91,15 | 76,55 | +3,69 [+1,07, +6,26] |
| Shardio Decide 1 Flash FP8 | 71,70 | 75,05 | 86,73 | 39,84 | 99,79 | 91,57 | 75,88 | +3,02 [+0,29, +5,68] |
| fastino/GLiDE-9B | 54,05 | 81,78 | 90,51 | 44,72 | 99,86 | 91,14 | 72,86 | referencia |
| Clef-Flash (v1) | 54,59 | 75,99 | 91,18 | 43,63 | 96,82 | 79,75 | 70,50 | — |
| Nemotron 3.5 Decision 8B | 46,14 | 81,25 | 90,45 | 44,80 | 99,95 | 91,05 | 70,41 | — |

Desglose en particiones internas y When2Call completo:

| Evaluación | Muestra / nota | Flash BF16 | Flash FP8 |
|---|---|---:|---:|
| When2Call Full | n=3.652, exactitud / ECE (FP8 en RTX PRO 6000) | 89,84 % / 0,0118 | 90,22 % / 0,0283 |
| When2Call (dev) | n=100, exactitud / ECE | 91,00 % / 0,0616 | 92,00 % / 0,0898 |
| Global-MMLU-Lite (dev) | n=90, 6 idiomas | 82,22 % / 0,0812 | 84,44 % / 0,1180 |
| MMLU-Pro (dev) | n=70, 10 opciones | 67,14 % / 0,1130 | 71,43 % / 0,1111 |
| Typed Decisions (dev) | n=120 casos | 63,83 % / 0,1025 | 64,17 % / 0,0797 |
| RewardBench-2 (dev) | n=120, 4 vías | 65,83 % / 0,0850 | 65,83 % / 0,0806 |
| LongBench-v2 (dev) | n=60, truncado cabeza+cola a 48k caracteres | 30,00 % / 0,2999 | 30,00 % / 0,3021 |
| Amazon ESCI (dev) | n=84 | 57,14 % / 0,1108 | 57,14 % / 0,0925 |
| BRIGHT (sonda de reranking) | n=14 negativos muestreados, nDCG@10 | 0,9642 | 0,9765 |
| Sonda needle 34.380 tokens | `--max-context 65536`, `trunc=False` | p_true=0,8936 | p_true=0,9014 |

Diferencias pareadas con 5.000 extracciones: frente a GLiDE-9B +3,69 [+1,07, +6,26]; frente a Clef-Flash +6,05 [+3,50, +8,56]; frente a Nemotron 8B +6,13 [+2,70, +9,56]. FP8 frente a BF16: -0,67 [-1,54, -0,02], con un 41,2 % menos de memoria de pesos. En Paperclip (60 documentos sintéticos de 562-782 caracteres y 15 preguntas cada uno), Flash respondió correctamente las 15 preguntas en 41/60 documentos (BF16) y 39/60 (FP8), frente a 12/60 de GLiDE-9B. Sin Paperclip en la ponderación, GLiDE-9B obtiene 80,92, Nemotron 8B 80,82 y Flash 77,58 (BF16) / 77,67 (FP8).

Latencia medida en 1× NVIDIA H100 SXM con `--cuda-graphs` (64-2.048 tokens, registros de servidor SM90):

| Prueba | p50 | p95 | Notas |
|---|---:|---:|---|
| Sonda HTTP en caliente, 30 repeticiones, BF16 | 21,5 ms | 22,9 ms | `max_drift: 0.0` |
| Sonda HTTP en caliente, 30 repeticiones, FP8 | 26,5 ms | 27,4 ms | `max_drift: 0.0`; FP8 más lento con el kernel Triton W8A8 actual |
| Panel HTTP When2Call de 100 filas, una pregunta, FP8 | 52,1 ms | 94,6 ms | — |

## Requisitos de hardware

- VRAM para inferencia: el backbone BF16 ocupa 15,6 GiB de pesos y la variante FineGrainedFP8 9,2 GiB; hay que sumar el estado de activaciones, la caché KV y memoria para el servidor (el tamaño del repositorio es de 16,8 GB).
- GPU recomendadas: el autor reporta mediciones en NVIDIA H100 SXM (SM90) y H200; el panel FP8 de When2Call se midió en RTX PRO 6000.
- GPU de consumo: el modelo no se anuncia para GPU de consumo; la variante FP8 de 9,2 GiB de pesos no deja margen claro para tarjetas de 12 GB y no hay datos publicados para RTX 4090 u otras consumer.
- Opciones de despliegue: se referencia el servidor de Shardio Keystone (`POST /v1/systemone`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo, y el formato de pesos es safetensors, no GGUF.
- Latencia: 21,5 ms p50 (BF16) y 26,5 ms p50 (FP8) en sonda HTTP en caliente sobre H100 SXM; 52,1 ms p50 y 94,6 ms p95 en el panel When2Call de 100 filas con FP8.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Seis suites (aa_v21_proxy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shardio Decide 1 Flash | 9B (backbone) | 32.768 por defecto, 65.536 opcional | 76,55 (BF16) / 75,88 (FP8) | Apache-2.0 | Pesos en Hugging Face, variantes BF16 y FP8 |
| Shardio Decide 1 | No disponible | No disponible | 81,78 | No disponible | Checkpoint abierto citado en la evaluación |
| fastino/GLiDE-9B | 9B | No disponible | 72,86 | No disponible | Checkpoint abierto de 9B (no es GLiDE v1.3 alojado) |
| Clef-Flash (v1) | 9B | No disponible | 70,50 | No disponible | Checkpoint abierto v1 (no Clef 2) |
| Nemotron 3.5 Decision 8B | 8B | No disponible | 70,41 | No disponible | No disponible |

La ventaja de Flash se concentra en Paperclip (74,14 frente a 54,05 de GLiDE-9B y 46,14 de Nemotron 8B); en el resto de suites, reweighted sin Paperclip, GLiDE-9B y Nemotron 8B superan a Flash (80,92 y 80,82 frente a 77,58). En HLE-MC y EvalSafe, Nemotron 8B y GLiDE-9B quedan por delante de Flash.

## Limitaciones y advertencias

- El modelo no genera texto: solo devuelve decisiones y probabilidades sobre preguntas tipadas. Cualquier uso generativo queda fuera de su diseño.
- Dependencia fuerte de Paperclip: la ventaja en la puntuación compuesta de seis suites proviene de esa prueba, y sin ella el modelo queda por detrás de GLiDE-9B y Nemotron 8B.
- Rendimiento débil en contexto largo y tareas complejas: LongBench-v2 (dev) se queda en 30,00 % con ECE de 0,2999, y Typed Decisions en 63,83 %.
- La evaluación es propia del autor, con pesos de Artificial Analysis v2.1 replicados (`aa_v21_proxy`) y no un envío oficial; además, el entrenamiento incluyó 2.115 documentos sintéticos en formato Paperclip, por lo que puede existir sesgo de dominio hacia ese tipo de tarea.
- FP8 reduce la precisión de forma medible: -0,67 puntos en la suite compuesta, y empeora la calibración en varias particiones (ECE de 0,0283 frente a 0,0118 en When2Call Full; 0,1180 frente a 0,0812 en Global-MMLU-Lite).
- En el kernel Triton W8A8 actual, FP8 es más lento que BF16 (26,5 ms frente a 21,5 ms p50), así que la cuantización solo compensa por memoria.
- Contexto por defecto de 32.768 tokens; la sonda de 34.380 tokens requiere `--max-context 65536` y `trunc=False`. En LongBench-v2 se aplicó truncado cabeza+cola a 48.000 caracteres.
- Idiomas: el tag declara multilingüe y la evaluación cubre 6 idiomas, pero la documentación y los conjuntos están orientados al inglés; no hay datos de rendimiento por idioma más allá de Global-MMLU-Lite.
- Licencia Apache-2.0 permite uso comercial, pero el backbone base (`Qwen/Qwen3.5-9B`) y los corpus de entrenamiento tienen sus propias condiciones que conviene verificar antes de desplegar.
- Riesgo de alucinación bajo en el sentido generativo (no hay generación), pero sí riesgo de sobreconfianza: las probabilidades deben validarse contra los ECE de la partición concreta, que varían entre 0,0118 y 0,3021.
- No se documentan sesgos específicos; el autor declara una auditoría de datos con cero coincidencias sin resolver frente a 6.349 filas de evaluación protegidas, pero no se publica el detalle de esa auditoría.

## Enlaces

- Hugging Face: https://huggingface.co/shardiolabs/shardio-decide-1-flash
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo comparable citado: `fastino/GLiDE-9B` (referenciado en la model card, sin enlace directo)
- Imágenes de la model card (rutas relativas al repositorio): `assets/shardio-decide-1-aa-proxy.png`, `assets/shardio-decide-1-efficiency-fp8.png`
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
