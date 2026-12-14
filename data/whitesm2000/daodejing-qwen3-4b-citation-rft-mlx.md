# whitesm2000/daodejing-qwen3-4b-citation-rft-mlx

## Resumen

`daodejing-qwen3-4b-citation-rft-mlx` es un adaptador QLoRA de 14 MB (3,67 millones de parametros entrenables, el 0,091 % del modelo base) publicado por el usuario whitesm2000 sobre `mlx-community/Qwen3-4B-4bit`. Su proposito es muy concreto: convertir un modelo generalista de 4.000 millones de parametros en un sintetizador de evidencia con disciplina de citacion para el *Daodejing*, el texto clasico chino atribuido a Laozi. El modelo no pretende "saber" el texto de memoria, sino citar correctamente pasajes recuperados de un corpus estructurado en SQLite (`daodejing.sqlite`) respetando la grafia exacta de cada tradicion textual (Wang Bi, Mawangdui A/B, Guodian, Xiang'er).

La relevancia tecnica esta en el metodo de post-entrenamiento, no en el tamano. Se aplica primero un SFT con QLoRA (250 iteraciones, rango 8, 8 capas LoRA) y despues un *Rejection Sampling Fine-Tuning* (RFT) guiado por un verificador determinista que actua como oraculo de recompensa verificable. Ese verificador comprueba coincidencia exacta de grafemas chinos contra la base de datos, penaliza citas de capitulos inexistentes en una tradicion dada y exige abstenerse ante premisas falsas. Es un caso de manual de *RLVR* (reinforcement learning con recompensas verificables) aplicado a humanidades digitales y a un dominio linguistico minoritario (chino clasico, `lzh`).

El resultado medido sobre un conjunto de evaluacion de 100 preguntas es notable para un adaptador de 14 MB: la coincidencia exacta de citas sube de 0,7451 (base zero-shot) a 0,9252, las respuestas plenamente verificadas pasan de 0,51 a 0,81 y la abstencion ante trampas de premisa falsa llega al 100 % (20/20). Es un modelo de nicho, pensado para pipelines de retrieval aumentado en Apple Silicon, no un asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con adaptador QLoRA de bajo rango |
| Parametros totales | 4.000 millones (modelo base); 3,67 millones entrenables en el adaptador (0,091 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del Qwen3-4B base) |
| Tipos de cuantizacion | Base en 4 bits (formato MLX); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Chino clasico (`lzh`), chino moderno (`zh`), ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapters.safetensors` (~14 MB), libreria MLX |
| Modelo base | `mlx-community/Qwen3-4B-4bit` |
| Tamano del repositorio | ~0,0 GB (adaptador de 14 MB) |
| Metodo de entrenamiento | SFT QLoRA + Verifiable-Reward Rejection Sampling (RFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros cuantizado a 4 bits para MLX. El entrenamiento se hizo con `mlx_lm lora` en un Apple M4 Max, con 8 capas LoRA, rango 8, `batch_size=2`, `lr=1e-4`, 250 iteraciones, enmascarado del prompt (`--mask-prompt`) y checkpointing de gradiente. El conjunto SFT consta de 394 ejemplos de entrenamiento y 71 de validacion, con aproximadamente un 25 % de trampas de premisa falsa y verificacion del 100 % de las muestras; la perdida de validacion bajo de 2,530 a 0,005.

La segunda etapa es el RFT con recompensa verificable. El oraculo `verifiable_rft.score_citation_rollout` otorga +1,0 si la respuesta pasa `verify_answer(strict=True)`: cada cita con formato `[W:<witness>:ch<N> "..."]` o `[C:<tradition>:ch<N> "..."]` debe coincidir con los grafos exactos de `daodejing.sqlite`, no puede haber citas en chino clasico sin referencia de 4 o mas caracteres y deben citarse al menos dos pasajes verificados. Se aplican penalizaciones severas (-1,0) por discrepancias de grafema tabu (por ejemplo, citar `常` del Mawangdui A cap. 1 en lugar de `恆`) o por citar capitulos inexistentes. En prompts de premisa falsa, la recompensa exige declarar explicitamente el caracter no existente del objetivo. Se muestrearon K=2 rollouts con temperatura 0,7 sobre 120 prompts, se puntuaron 240 rollouts y se aceptaron 233 (97,08 %) con recompensa 1,0; despues se reanudo el entrenamiento QLoRA 120 iteraciones con `lr=5e-5`.

## Capacidades

- Generacion de respuestas academicas sobre el *Daodejing* fundamentadas exclusivamente en pasajes recuperados, con citas estructuradas y verificables.
- Citacion con grafia exacta por tradicion textual (Wang Bi, Mawangdui A/B, Guodian, Xiang'er), incluyendo sensibilidad a variantes ortograficas como `恆` frente a `常`.
- Abstimacion ante premisas falsas: detecta y declara como no existentes capitulos o comentarios que no estan presentes en una tradicion concreta.
- Razonamiento multi-paso sobre evidencia: sintetiza respuestas a partir de varios pasajes citados (minimo dos por respuesta).
- Multilingue en la triada chino clasico / chino moderno / ingles, con salida en el idioma de la consulta.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- **Edicion critica asistida de textos clasicos**: dado un pasaje recuperado, el modelo genera comentario filologico con citas exactas por testigo, reduciendo el trabajo de verificacion manual en proyectos de humanidades digitales.
- **Corpus academicos con control de citas**: integrado en un pipeline RAG sobre `daodejing.sqlite`, sirve como capa de redaccion que solo afirma lo que puede citar, con un verificador estricto como puerta de salida en produccion.
- **Sistemas de preguntas y respuestas sobre filosofia china**: responde consultas de estudiantes o investigadores citando capitulo y tradicion, y rechaza preguntas basadas en premisas inexistentes (por ejemplo, un capitulo 31 del comentario de Wang Bi).
- **Auditoria de traducciones y variantes textuales**: al ser sensible a grafemas por tradicion, ayuda a detectar discrepancias entre ediciones (Mawangdui frente a Wang Bi) en flujos de revision.
- **Generacion de material didactico verificable**: produce fichas y resumenes con referencias comprobables para cursos de pensamiento chino, con trazabilidad completa de cada cita.
- **Investigacion en RLVR y humanidades digitales**: sirve como referencia reproducible de post-entrenamiento con recompensas verificables sobre un dominio linguistico minoritario, util para experimentar con oraculos deterministas.
- **Prototipado local en Apple Silicon**: al ocupar 14 MB sobre un base de 4 bits, permite desplegar el pipeline completo en un portatil con chip M-series sin GPU dedicada.

## Benchmarks y rendimiento

Evaluacion codiciosa sobre `daodejing_eval_v1.jsonl` (100 preguntas: 80 consultas academicas positivas y 20 trampas de premisa falsa), con contexto recuperado lexicamente e identico para todos los modelos.

| Etapa del modelo | Coincidencia exacta de citas | Respuestas verificadas (`strict=True`) | Desajustes grafo/tabu | Citas CJK sin referencia | Abstimacion ante premisa falsa (20) | Recompensa media verificable |
|---|---:|---:|---:|---:|---:|---:|
| Base Qwen3-4B-4bit (zero-shot) | 0,7451 | 0,5100 | 2 | 124 | 0,6500 (13/20) | -0,490 |
| + SFT QLoRA (250 iter.) | 0,8816 | 0,7300 | 0 | 2 | 1,0000 (20/20) | +0,490 |
| + RFT con recompensa verificable (este adaptador) | **0,9252** | **0,8100** | **0** | 5 | **1,0000 (20/20)** | **+0,595** |
| Stack completo (BM25 + reranker LoRA + este adaptador) | 0,8966 | 0,7800 | 0 | 30 | 1,0000 (20/20) | +0,550 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/unificada estimada: el base Qwen3-4B en 4 bits ocupa del orden de 2,5-3 GB; el adaptador anade 14 MB. Cabe holgadamente en memoria unificada de 8 GB.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4, probado en M4 Max); el formato MLX no es directamente compatible con CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada; en el ecosistema NVIDIA requeriria conversion del adaptador a otro runtime (no documentada).
- Opciones de despliegue: `mlx_lm` y la CLI propia `python -m ddj_workbench.training.verifiable_rft eval-mlx`; vLLM, llama.cpp, Ollama y TGI no estan soportados de forma nativa para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3-4B-4bit) | 4.000 M (3,67 M entrenables) | No disponible | Citacion verificable del *Daodejing* via RFT | Apache 2.0 | Hugging Face, formato MLX |
| Qwen3-4B base | 4.000 M | No disponible | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Qwen3-4B-4bit (MLX) | 4.000 M | No disponible | Base cuantizada para Apple Silicon | Apache 2.0 | Hugging Face |
| Adaptadores LoRA genericos sobre Qwen3-4B | Variable | No disponible | Ajuste de dominio sin verificacion | Segun autor | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros adaptadores especializados en humanidades digitales en la informacion proporcionada.

## Limitaciones y advertencias

- **Dependencia del retriever**: es un sintetizador de evidencia sobre pasajes recuperados, no una fuente autonoma de conocimiento historico. Sin retrieval fiable, sus respuestas carecen de garantia.
- **Desplazamiento de distribucion entre entrenamiento e inferencia**: al combinarlo con el reranker LoRA de la etapa 2 (que devuelve pasajes de comentario mas densos que el retriever lexico usado en el entrenamiento), las citas CJK sin referencia subieron de 5 a 30 y las respuestas verificadas bajaron de 0,81 a 0,78. Se recomienda muestrear los rollouts RFT con el retriever real de produccion y mantener `verify_answer(strict=True)` como puerta en tiempo de ejecucion.
- **Riesgo de alucinacion de citas**: aunque el entrenamiento penaliza citas inexistentes, el modelo puede generar referencias plausibles pero falsas si se usa sin verificador activo; el propio autor lo condiciona a la verificacion estricta.
- **Ambito linguistico estrecho**: optimizado para chino clasico, chino moderno e ingles; el rendimiento fuera de ese dominio no esta caracterizado.
- **Formato propietario de runtime**: el adaptador es exclusivo de MLX; no hay conversion documentada a GGUF, safetensors de transformers ni otros formatos.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B tiene sus propios terminos que deben respetarse.
- **Madurez**: repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whitesm2000/daodejing-qwen3-4b-citation-rft-mlx
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-4bit
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
