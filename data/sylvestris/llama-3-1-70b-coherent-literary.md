# sylvestris/Llama-3.1-70B-Coherent-Literary

## Resumen

`Llama-3.1-70B-Coherent-Literary` es un ajuste fino de pesos completos en `bfloat16` sobre `meta-llama/Llama-3.1-70B`, desarrollado por el usuario `sylvestris`. Se presenta como un modelo base (no instruct) orientado a ficcion literaria, ambientacion historica y prosa narrativa atmosferica, derivado de su predecesor `Llama-3.1-70B-Coherent` (denominado "Arm A" en su documentacion).

El modelo anade una etapa de "taste" literario anclada por KL en el tercio superior de capas (`L56..L79`), entrenada sobre 248 ventanas literarias anteriores a 1931 curadas y decontaminadas de nombres propios, seguida de una pasada de Unlikelihood en las mismas capas para "sellar" los limites de escena y evitar fugas de texto web (HTML, EOF de paginas de CommonCrawl). Conserva 72.000 millones de parametros en arquitectura transformer densa (Llama 3.1) y no modifica la ventana de contexto original de la familia, aunque el autor recomienda un `max-model-len` de 8192 en su ejemplo de despliegue.

Su relevancia reside en el enfoque: en lugar de un post-entrenamiento generico, aplica edicion quirurgica de capas tardias con metricas de "drift" controlado (0,0 en las capas `L0..L55` y en los `taste_mlp` de `L56..L79`) y un token latente de ritmo narrativo, `<|beat|>` (id 128217), que planifica transiciones de escena. Es un caso de estudio de control fino sobre modelos base grandes para nichos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.1) |
| Parametros totales | 70.000 millones (derivado de Llama-3.1-70B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el ejemplo oficial usa `max-model-len 8192`. El modelo base Llama 3.1 soporta 128K |
| Tipos de cuantizacion | No disponible en la model card; pesos publicados en `bfloat16`. Al ser compatible con transformers/vLLM, admite cuantizacion estandar del ecosistema (no verificada por el autor) |
| Idiomas soportados | No disponibles (la model card no los declara) |
| Licencia | Llama 3.1 Community License (`Built with Llama`) |
| Formato de pesos | Safetensors (`bfloat16`), repo de 47,8 GB |

## Arquitectura y entrenamiento

Es un transformer decoder-only denso de 70B, identico en topologia a `Meta-Llama-3.1-70B`. El ajuste se construye por etapas sobre `Llama-3.1-70B-Coherent`: primero se fusiona `Llama70B_v75_ul_taste_late_seal` (Arm D) y se entrena una etapa de "taste" literario anclada por KL en las capas `L56..L79` con 248 ventanas de prosa literaria pre-1931 (autores como Sylvia Townsend Warner, J. Meade Falkner, Rose Macaulay, Henry Handel Richardson, Anne Parrish, Hugh Walpole, Harold Frederic, Hjalmar Soderberg y J. P. Jacobsen), filtradas por calidad (>= 8/10, curacion con "Opus 5.5") y decontaminadas de nombres propios.

Despues se aplica una pasada de Unlikelihood training sobre `QKVO` y el token `<|beat|>` en `L56..L79` como "sello de frontera", manteniendo las capas `L0..L55` y los pesos `taste_mlp` de `L56..L79` con 0,0 de drift. La innovacion destacable es ese token latente de planificacion de escena (`<|beat|>`, id 128217, registrado como especial en `tokenizer.json` sin alterar `vocab_size = 128.256`) y el esquema de edicion de capas tardias con anclaje KL y control de deriva. No se documentan datos de RLHF ni DPO; el modelo es un base model de continuacion, no un asistente.

## Capacidades

- Generacion de texto en modo continuacion pura (base model): no usa `chat_template` ni formato de asistente.
- Prosa literaria y narrativa: cadencia, subtexto en estilo "close-third" y voz de personaje.
- Ficcion historica y ambientacion de epoca (material de entrenamiento pre-1931).
- Planificacion de ritmo narrativo mediante el token latente `<|beat|>` (id 128217); puede invocarse explicitamente para forzar una transicion de escena.
- Estabilidad en rollouts largos: segun el autor, 0/24 en dominio y 0/20 fuera de dominio de bucles degenerados ("Loop14") en continuaciones de 1.000 tokens.
- Ausencia de fugas de artefactos web: 0/44 de EOF de pagina, HTML o copyright en continuaciones de 1.000 tokens.
- Coherencia de voz entre hablantes (metrica "VoiceSwap" del autor) y seguimiento de personajes en escenas multi-entidad.
- No se declaran capacidades de vision, audio, tool calling, agentes ni modo de razonamiento ("thinking"); al ser un base model, la funcionalidad de chat o instrucciones no esta entrenada.

## Casos de uso

- Generacion de ficcion literaria de estilo clasico: continuar una apertura de prosa o una escena dialogada con un prompt en texto plano; el modelo esta entrenado especificamente en cadencia novelistica pre-1931 y evita el fraseo generico de instruct models.
- Narrativa historica ambientada en el siglo XIX o principios del XX: el dataset de ajuste se compone de autores de ese periodo, por lo que las convenciones de prosa, registro y descripcion de epoca quedan alineadas.
- Escritura asistida de novela con control de ritmo: usar `<|beat|>` (id 128217) como marcador planificado de transicion de escena para segmentar borradores largos o revisar donde el modelo introduce cortes narrativos.
- Generacion de continuaciones largas sin artefactos de web scrape: su sello de frontera esta disenado para evitar `<div>`, `<br>` y cortes de pagina de CommonCrawl en rollouts de 1.000 tokens, util en pipelines editoriales automaticos.
- Investigacion sobre edicion de capas y Unlikelihood como control de "estilo": el autor publica logs y cuatro brazos (Arm A/B/C/D), lo que sirve de referencia reproducible para estudiar como afectar solo `L56..L79`.
- Generacion de dialogos y voces de personaje coherentes: la metrica "VoiceSwap" del autor (78,2%) apunta a que el modelo mantiene la voz de cada hablante en cambios de interlocutor, util para guiones o novelas corales.
- Lineas base para evaluacion de "perplejidad literaria": el modelo reporta NLL 2,3493 en `lit_eval_pre2020` frente a 2,4053 de Llama-3.1-70B, sirviendo como referencia para tareas de lenguaje de dominio.
- Prototipado de transformacion o reescritura de estilo mediante prompts de continuacion (sin instrucciones, porque no es instruct): encadenar prefijos con marcas de narrador.

## Benchmarks y rendimiento

Metricas publicadas por el autor en la model card (sin tabla comparativa oficial de benchmarks estandar como MMLU o HumanEval):

| Metrica | Resultado | Contexto |
|---|---|---|
| Tasa de bucles `Loop14` (1.000 tokens, in-domain) | 0,0% (0/24) | Continuaciones de 1.000 tokens |
| Tasa de bucles `Loop14` (OOD) | 0,0% (0/20) | Fuera de dominio |
| Fugas EOF web / HTML / copyright | 0/44 (0,0%) | Continuaciones de 1.000 tokens |
| NLL `lit_eval_pre2020` | 2,3493 | Vs. 2,3557 de `70B-Coherent` y 2,4053 de `Llama-3.1-70B` |
| Retencion de ganancia de perplejidad pre-2020 | 59,3% | Sobre `70B-Coherent` |
| Precisión de "foil" en rollout largo `900t` (Eval 2f-Long) | 81,8% | Metrica propia del autor |
| `VoiceSwap` self-PMI cross-speaker (Eval 2v) | 78,2% | Coherencia de voz |
| Barrido frente a baselines `Llama-3.1-8B` coherent | 46-2 = 95,8% | p = 2,02e-11; 22-0 en escenas |
| Comparacion general/modern-tech OOD frente a `70B-Coherent` | 15-5 a favor de `70B-Coherent` | El autor recomienda este modelo solo para ficcion/periodo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en `bfloat16`: el repo pesa 47,8 GB; se necesita al menos ~140-160 GB de VRAM para pesos en precision completa. El propio autor propone `--tensor-parallel-size 2`, lo que implica dos aceleradores de 80 GB (A100 80GB, H100 80GB, o equivalentes).
- Cabe en GPU consumer: **no** en una sola consumer GPU (ni RTX 4090 de 24 GB ni A6000 de 48 GB) con pesos en `bfloat16`. Con cuantizacion agresiva podria encajar en varias GPUs consumer, sin datos oficiales del autor.
- Alternativa para uso local en una sola GPU (16-24 GB): el autor recomienda `sylvestris/Llama-3.1-8B-Coherent`.
- Opciones de despliegue documentadas: `vllm serve ... --dtype bfloat16 --tensor-parallel-size 2 --max-model-len 8192` y carga con `transformers` (`AutoModelForCausalLM`, `torch_dtype=bfloat16`, `device_map="auto"`). La etiqueta `text-generation-inference` y `endpoints_compatible` estan presentes, pero sin receta TGI en la card.
- Latencia y throughput estimados: no disponibles. No se aportan cifras.
- Parametros de muestreo sugeridos por el autor: `temperature=0.75`, `min_p=0.06`, `max_new_tokens=600` en el ejemplo, y `do_sample=True`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| `Llama-3.1-70B-Coherent-Literary` (este) | 70B densos | 128K en base; ejemplo con 8192 | Ajuste literario en `L56..L79`, `<|beat|>` de ritmo | Llama 3.1 | 0% bucles, 0 fugas HTML, 59,3% de ganancia de perplejidad |
| `Llama-3.1-70B-Coherent` (Arm A) | 70B densos | 128K | MLPs 100% congelados, orientado a tech/hard-SF | Llama 3.1 | Gana 15-5 al Literary en general/modern-tech; mejor base general |
| `Llama-3.1-8B-Coherent` | 8B densos | 128K | Variante coherente reducida | Llama 3.1 | Pensada para una GPU de 16-24 GB |
| `Meta-Llama-3.1-70B` | 70B densos | 128K | Base original | Llama 3.1 | NLL `lit_eval_pre2020` 2,4053; sin control de bucles |

No se comparan con otros modelos literarios de terceros porque no hay datos en la informacion disponible.

## Limitaciones y advertencias

- Es un **modelo base de continuacion**, no un asistente: no soporta `chat_template`, instrucciones ni respuestas delimitadas; usarlo como chat produce resultados pobres.
- Entrenado sobre literatura anterior a 1931: puede reproducir sesgos y marcos culturales de esa epoca (genero, raza, clase) en la prosa generada.
- El autor declara "zero verbatim memorization" a traves de la decontaminacion de nombres propios, pero no hay verificacion externa independiente.
- Las metricas de "Loop14", "VoiceSwap", "foil accuracy" y `lit_eval_pre2020` son definidas por el autor; no son benchmarks estandar, lo que limita la comparacion con terceros.
- La ventana de contexto jerarquica es de 128K en el base, pero el autor solo proporciona recetas con `max-model-len 8192`; el rendimiento mas alla de 8192 no esta documentado.
- Idiomas no declarados: no hay evidencia publicada de rendimiento multilingue; la literatura de entrenamiento es mayoritariamente en ingles.
- El token `<|beat|>` es un token especial no estandar (id 128217); consumidores que no carguen `tokenizer.json` del repo pueden fallar o interpretarlo mal.
- Licencia Llama 3.1 Community: uso comercial permitido pero sujeto a la politica de uso aceptable y a la clausula "Built with Llama" y derechos de denominacion; no es una licencia permisiva sin condiciones (no es Apache/MIT).
- no hay informacion sobre descargas ni adopcion externa (0 descargas en el momento de la ficha): riesgo de soporte limitado y ausencia de soporte comunitario.
- Para entornos tecnicos, hard-SF o de mecanismos fisicos multi-entidad, el autor mismo recomienda el modelo hermano `Llama-3.1-70B-Coherent`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sylvestris/Llama-3.1-70B-Coherent-Literary
- Repositorio de experimentos y adaptadores PEFT: https://huggingface.co/sylvestris/coherent-base-models
- Checkpoint fuente de la etapa literaria (Arm D): https://huggingface.co/sylvestris/coherent-base-models/tree/main/models/llama31-70b-v75/Llama70B_v75_ul_taste_late_seal
- Modelo hermano coherente 70B: https://huggingface.co/sylvestris/Llama-3.1-70B-Coherent
- Modelo hermano coherente 8B: https://huggingface.co/sylvestris/Llama-3.1-8B-Coherent
- Modelo base original: https://huggingface.co/meta-llama/Llama-3.1-70B
- Licencia Llama 3.1 Community: incluida en el repositorio como `LICENSE` (ver pagina del modelo)
