# vwdubb/Qwen3.8-27B-antislop-FP8

## Resumen

Qwen3.8-27B-antislop es un ajuste fino (post-entrenamiento) del modelo Qwen3.8-27B de Alibaba, desarrollado por AlexWortega y redistribuido en formato FP8 por el usuario vwdubb. El objetivo del modelo es corregir el llamado "AI slop": la tendencia de los LLM a producir prosa fluida pero genérica, con cierres motivacionales vacíos y abstracts que acumulan cifras sin criterio. Para ello se aplica una variante del método unslop / RL-XAR de Meta FAIR, basada en recompensas calibradas con rúbricas de experto y optimización GRPO.

El modelo parte de una arquitectura Qwen3.5 (tag `qwen3_5`), con 27.781.427.952 parámetros totales según los pesos en safetensors, y se distribuye con pipeline `image-text-to-text`, lo que indica capacidades multimodales de entrada imagen-texto. Esta versión concreta emplea cuantización FP8 mediante `compressed-tensors`, lo que reduce el peso del repositorio a 66,8 GB y facilita el despliegue en infraestructura con GPUs de memoria alta.

Su relevancia actual radica en que demuestra que el ajuste fino con recompensas basadas en rúbricas calibradas puede mejorar de forma medible la calidad de la prosa creativa: según la model card, alcanza el puesto 4 de 29 en EQ-Bench 4 con un Elo de 1320,1, por encima de GPT-5.5 y de Claude Opus 4.7/4.8 en esa evaluación concreta. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5 (tag `qwen3_5`), multimodal image-text-to-text |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de despliegue de la model card usa `--max-model-len 32768` |
| Tipos de cuantizacion | FP8 (compressed-tensors); la model card enlaza una version GGUF del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion FP8 con compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.5, con 27.781 millones de parametros y pipeline multimodal de entrada imagen-texto. Sobre esa base, el autor aplica un post-entrenamiento de tipo RLHF mediante GRPO, siguiendo la estela del trabajo unslop / RL-XAR de Meta FAIR. El proceso se ejecuta sobre una porcion de texto puro (prosa), con prompts y rúbricas derivadas de tres dominios: tuits del Broad Twitter Corpus, abstracts científicos de arXiv y ensayos de blog de PG, Sivers y sama.

La innovacion principal es el diseño de la recompensa. Para cada excerpt de experto se genera una rubrica congelada que permanece fija durante todo el entrenamiento, evitando la deriva de rubrica. Un juez calibrado (Claude Opus) puntua la respuesta de 0 a 10 con un prompt de sistema que ignora la longitud, y la recompensa final combina un factor de longitud respecto al objetivo del item con una normalizacion por dominio: `reward = L(words, target) · σ(a_d · (q − μ_d))`, donde `(μ_d, a_d)` se ajustan sobre la distribucion de referencia de Qwen3.8-27B. El entrenamiento usa GRPO sobre `Qwen/Qwen3.8-27B` con verl, batch de 128 (16 prompts × 8 muestras), 100 pasos, learning rate 2e-5, `kl_loss_coef` 0.002 y thinking desactivado; la generacion se sirve con vLLM colocado junto a FSDP. A lo largo de los 100 pasos la recompensa media sube de ~0,35 a ~0,55 y la entropia baja de 1,5 a ~0,43.

## Capacidades

- Generacion de texto y prosa creativa con voz mas concreta y menos formulaica que el modelo base.
- Escritura de tuits, ensayos de blog y abstracts cientificos con estilo alineado con expertos humanos.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), heredada de la base Qwen3.5.
- Conversacion multi-turno (tag `conversational`).
- Razonamiento con modo thinking disponible en la plantilla de chat de Qwen, aunque el autor recomienda desactivarlo para evaluacion y uso creativo.
- Capacidades generales de la base Qwen3.8-27B (codigo, matematicas, tool calling): no documentadas de forma especifica en la informacion proporcionada para este ajuste.
- Soporte multilingue: no disponible.

## Casos de uso

- Generacion de contenido editorial y blogs: el modelo produce prosa concreta y en voz propia, adecuada para articulos de opinion y ensayos donde el estilo generico de LLM es un problema.
- Redaccion de copy para redes sociales: entrenado especificamente con tuits del Broad Twitter Corpus, mantiene un tono natural y evita el registro de cuenta de marca.
- Redaccion de abstracts cientificos: el ajuste sobre arXiv reduce la tendencia a acumular cifras y sobrecubrir el contenido, util para preprints y resumenes tecnicos.
- Asistencia a escritores y guionistas: sirve como generador de borradores y continuaciones con menos cliches, gracias a la mejora medida en EQ-Bench 4 (Elo 1320,1).
- Evaluacion y benchmarking de calidad de prosa: util como referencia de modelo abierto con buen rendimiento en EQ-Bench 4 para comparar pipelines de generacion creativa.
- Despliegue en produccion con vLLM: la version FP8 reduce el peso a 66,8 GB y permite servir el modelo con el parser de razonamiento de Qwen3 y thinking desactivado, segun el ejemplo de la model card.
- Sistemas multimodales de descripcion y narracion: al heredar el pipeline image-text-to-text, puede emplearse en tareas que combinen imagen y texto con estilo cuidado.

## Benchmarks y rendimiento

Resultados publicados en la model card (juez Opus calibrado, rubricas congeladas, prosa held-out):

| Modelo | q media (0-10) | Tuits | Articulos | Blogs |
|---|---|---|---|---|
| Qwen3.8-27B base | 6,31 | 7,18 | 5,75 | 5,53 |
| **Qwen3.8-27B-antislop** | **8,28** | **8,76** | 6,94 | **8,03** |
| Hemmingway-1 | 7,10 | 7,66 | 7,06 | 6,56 |

Win-rate por item: antislop vs base 50-0 (2 empates); antislop vs Hemmingway-1 43-6 (3 empates), 82,7%.

EQ-Bench 4 (configuracion oficial del leaderboard):

| Puesto | Modelo | Elo (IC 95%) |
|---|---|---|
| 1 | claude-opus-5 | 1382,9 (1366-1401) |
| 2 | moonshotai/kimi-k3 | 1334,6 (1321-1349) |
| 3 | claude-fable-5 | 1330,9 (1320-1342) |
| **4** | **Qwen3.8-27B-antislop** | **1320,1 (1309-1332)** |
| 5 | openai/gpt-5.5 | 1314,4 (1304-1323) |
| 6 | claude-opus-4-7 | 1307,9 (1298-1318) |
| 7 | claude-opus-4-8 | 1277,8 (1265-1289) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de conocimiento o codigo para este ajuste.

## Requisitos de hardware

- VRAM estimada: con pesos FP8 de ~27,8 mil millones de parametros, el modelo ocupa aproximadamente 27,8 GB solo en pesos; el repositorio completo pesa 66,8 GB, por lo que se necesita margen adicional para cache KV y activaciones.
- GPU recomendadas: H100 80 GB, A100 80 GB o multiples GPUs de 40-48 GB en tensor parallel; una sola RTX 4090 de 24 GB no es suficiente para FP8 completo.
- Cabe en GPU de consumo: no en FP8 completo; seria necesario recurrir a una cuantizacion GGUF del modelo base, que la model card enlaza como recurso alternativo.
- Opciones de despliegue: vLLM (ejemplo oficial con `--reasoning-parser qwen3` y `--default-chat-template-kwargs '{"enable_thinking": false}'`), transformers con compressed-tensors; llama.cpp u Ollama solo mediante la version GGUF del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EQ-Bench 4 (Elo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-antislop (FP8) | 27,8 B | no disponible | 1320,1 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B base | 27,8 B (estimado) | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face |
| Altworld/Hemmingway-1 | no disponible | no disponible | no disponible (q media 7,10 en rubricas del autor) | no disponible | Hugging Face |
| GPT-5.5 (referencia cerrada) | no disponible | no disponible | 1314,4 | propietaria | API |

La comparativa se limita a los datos publicados por el autor; no hay cifras independientes de MMLU, HumanEval ni GSM8K para estos modelos en la informacion disponible.

## Limitaciones y advertencias

- El ajuste esta orientado a prosa creativa; no hay evidencia publicada de mejoras en codigo, matematicas o razonamiento general, y podria haber regresion en esas areas respecto a la base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el entrenamiento con recompensas de estilo no corrige la veracidad factual.
- La evaluacion la realiza el propio autor con un juez Claude Opus y rubricas propias; los resultados de EQ-Bench 4 son favorables pero deben interpretarse con cautela por el posible sesgo de juez y de configuracion.
- La plantilla de chat de Qwen abre la etiqueta think dentro del prompt; si no se sirve con thinking desactivado y un parser de razonamiento, el contenido puede filtrar razonamiento en la respuesta y contaminar evaluaciones.
- Idiomas soportados no documentados; el entrenamiento se basa en corpus en ingles (Broad Twitter Corpus, arXiv, blogs en ingles), por lo que el rendimiento en castellano no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones de la base Qwen3.8-27B; conviene verificar la licencia original del modelo base.
- El modelo tiene 22 descargas y 0 likes en el momento de la ficha: es un artefacto reciente y poco validado por la comunidad.
- La version FP8 puede degradar ligeramente la calidad respecto a los pesos originales en BF16; no se han publicado comparativas FP8 vs BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vwdubb/Qwen3.8-27B-antislop-FP8
- Modelo base: https://huggingface.co/AlexWortega/Qwen3.8-27B-antislop
- Demo en Space: https://huggingface.co/spaces/AlexWortega/antislop-27b
- Version GGUF: https://huggingface.co/rawmodels/Qwen3.8-27B-antislop-GGUF
- rawmodels.ai: https://www.rawmodels.ai
- Paper unslop / RL-XAR (Meta FAIR): https://facebookresearch.github.io/RAM/blogs/unslop/
- Entorno RL: https://huggingface.co/datasets/rawmodels/unslop-harbor
- Repositorio EQ-Bench 4: https://github.com/EQ-bench/eqbench4
