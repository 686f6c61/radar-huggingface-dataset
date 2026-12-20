# OSMIA/OSM-IA-Ling-3.0-tiny-Uncensored-MLX-4bit

## Resumen

OSM-IA-Ling-3.0-tiny-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo Ling-3.0-tiny-Uncensored, un transformer hibrido tipo MoE (la etiqueta de arquitectura indica `bailing_hybrid`) derivado de `inclusionAI/Ling-3.0-tiny` y sometido a un proceso de abliteracion para eliminar los mecanismos de rechazo. El repositorio lo publica el usuario OSMIA como re-subida del trabajo original de `hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit`, orientado a ejecucion en Apple Silicon mediante `mlx-lm`.

La relevancia practica de esta ficha es acotada: se trata de una variante cuantizada de un modelo pequeno, con pesos en formato MLX safetensors (4,93 GB) y una licencia MIT permisiva. La model card reporta datos de fidelidad de la cuantizacion frente al checkpoint BF16 abliterado (divergencia KL y acuerdo top-1) y una comparativa de capacidades entre el modelo base y la version uncensored, pero no publica la ficha tecnica completa del modelo original (parametros totales, activos, contexto o idiomas).

Para desarrolladores, el interes esta en disponer de un modelo conversacional sin filtros de rechazo, ejecutable en local en hardware Apple, con una degradacion de calidad medible y conocida respecto al BF16. No hay informacion sobre el numero de parametros ni sobre la longitud de contexto en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (`bailing_hybrid`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX affine (group_size=64); expertos enrutados en 4-bit g64, expertos compartidos, capa 0, embeddings y `lm_head` en 8-bit g64 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido con mezcla de expertos (MoE), segun las etiquetas `bailing_hybrid` y `moe` de la model card. El modelo base es `inclusionAI/Ling-3.0-tiny`, sobre el que se aplico un proceso de abliteracion para producir `hletrd/Ling-3.0-tiny-Uncensored`; posteriormente se cuantizo a 4 bits para MLX. La cuantizacion emplea `group_size=64` en formato affine: los expertos enrutados, la atencion, los expertos compartidos, la capa 0, los embeddings y la `lm_head` se distribuyen entre 4 y 8 bits segun la model card.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF o DPO. La model card tampoco detalla innovaciones tecnicas del modelo original (mecanismos de atencion, decodificacion especulativa, etc.). El proceso de abliteracion elimina los comportamientos de rechazo: la model card reporta una tasa de rechazo de 0/200 en HarmBench-200 y 0/200 en Alpaca-200 con el build nativo de 4 bits.

## Capacidades

- Generacion de texto conversacional y de proposito general (`pipeline_tag: text-generation`, `conversational`).
- Razonamiento y matematicas: el modelo base obtiene 66,34% en GSM8K (5-shot, strict) y 81,65% (flex).
- Conocimiento general: 67,70% en MMLU (5-shot) en el modelo base.
- Seguimiento de instrucciones: 75,05% prompt strict y 82,73% instruction strict en IFEval (0-shot).
- Razonamiento de sentido comun: 60,92% en ARC-Challenge (25-shot) y 67,51% en HellaSwag (10-shot).
- Modo de pensamiento: la evaluacion del modelo base se realizo con "thinking off", lo que indica que el modelo soporta un modo de razonamiento activable mediante etiquetas think.
- Comportamiento sin rechazo (abliterated/uncensored): no activa mecanismos de negativa ante peticiones.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo esta cuantizado para `mlx-lm` y ocupa 4,93 GB, por lo que se puede ejecutar en un Mac con memoria unificada moderada sin depender de la nube.
- Generacion de codigo y textos tecnicos en entornos con restricciones de memoria: el build de 4 bits mantiene un acuerdo top-1 del 88,75% en WikiText-2 y del 92,34% en Chat respecto al BF16, suficiente para tareas de generacion asistida.
- Investigacion sobre seguridad y alineacion: al ser un modelo abliterado con tasa de rechazo 0/200 en HarmBench-200 y Alpaca-200, sirve como referencia para estudiar el efecto de la eliminacion de mecanismos de rechazo en modelos MoE.
- Evaluacion de tecnicas de cuantizacion: la model card publica metricas de divergencia KL y acuerdo top-1 entre builds de 3, 4, 6 y 8 bits, lo que permite usar este repositorio como caso de estudio de degradacion por cuantizacion.
- Prototipado de pipelines de generacion de texto en local: la integracion con `mlx-lm` permite lanzar inferencia con un solo comando (`mlx_lm.generate`) para pruebas rapidas de prompts y temperaturas.
- Educacion y demos de modelos MoE hibridos: el modelo permite ilustrar el funcionamiento de expertos enrutados y compartidos en un entorno de escritorio, sin necesidad de GPU dedicada.
- Aplicaciones de generacion creativa sin filtros editoriales: el comportamiento uncensored es adecuado para casos donde el filtrado del modelo base resulta excesivamente restrictivo, siempre que se asuma la responsabilidad legal y etica del contenido generado.

## Benchmarks y rendimiento

La model card publica dos conjuntos de resultados. El primero mide la fidelidad de la cuantizacion frente al checkpoint BF16 abliterado en `mlx-lm 0.32.2`:

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,40 GB | 0,011413 (95,60%) | 0,005645 (96,87%) | 0,008291 (95,41%) | 0,008450 | 6/7 |
| MLX 6-bit | 6,67 GB | 0,016500 (94,57%) | 0,008454 (96,27%) | 0,011021 (94,92%) | 0,011992 | 6/7 |
| MLX 4-bit | 4,93 GB | 0,072991 (88,75%) | 0,032449 (92,34%) | 0,047182 (89,97%) | 0,050874 | 6/7 |
| MLX 3-bit | 4,06 GB | 0,199801 (81,86%) | 0,097943 (87,61%) | 0,137134 (83,28%) | 0,144959 | 6/7 |

El segundo compara el modelo base (`inclusionAI/Ling-3.0-tiny`) con la version uncensored (`hletrd/Ling-3.0-tiny-Uncensored`) en BF16, evaluados con `lm-evaluation-harness` (vLLM, greedy, thinking off, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 67,70% | 67,58% | -0,12 pp |
| GSM8K (5-shot) | Strict / Flex | 66,34% / 81,65% | 61,56% / 80,06% | -4,78 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 60,92% | 61,86% | +0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 67,51% | 67,28% | -0,23 pp |
| IFEval (0-shot) | Prompt / Inst strict | 75,05% / 82,73% | 76,16% / 83,09% | +1,11 / +0,36 pp |

## Requisitos de hardware

- Tamano del repositorio: 4,9 GB; el build MLX 4-bit ocupa 4,93 GB en disco.
- Inferencia en Apple Silicon (unico backend soportado por `mlx-lm`); no hay builds GGUF ni compatibilidad con CUDA en esta ficha.
- VRAM/memoria unificada estimada: no disponible de forma explicita; el checkpoint de 4,93 GB cabe en equipos Mac con 16 GB de memoria unificada o superiores, aunque no se publica una cifra oficial.
- GPU recomendadas: no disponible; el modelo esta orientado a chips Apple (M1, M2, M3, M4 o superiores).
- Cabe en GPU de consumo: no aplica a GPU NVIDIA/AMD; en Apple Silicon, si, en configuraciones con memoria unificada suficiente.
- Opciones de despliegue: `mlx-lm` (unico backend documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSM-IA-Ling-3.0-tiny-Uncensored-MLX-4bit | no disponible | no disponible | MMLU 67,58% / GSM8K 61,56% (BF16 uncensored) | MIT | MLX safetensors |
| hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit | no disponible | no disponible | Mean KL 0,008450 (8,40 GB) | MIT | MLX safetensors |
| hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit | no disponible | no disponible | Mean KL 0,011992 (6,67 GB) | MIT | MLX safetensors |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | MMLU 67,70% / GSM8K 66,34% | no disponible | no disponible |

No se dispone de datos de parametros totales, activos ni contexto para ninguna de las variantes, por lo que la comparativa se limita a las metricas publicadas en la model card.

## Limitaciones y advertencias

- Modelo abliterado: la eliminacion de mecanismos de rechazo implica que puede generar contenido inapropiado, peligroso o ilegal sin negativa previa; la responsabilidad de uso recae en el operador.
- Degradacion por cuantizacion: el build de 4 bits pierde 4,78 pp en GSM8K strict y presenta una divergencia KL media de 0,050874 frente al BF16, con acuerdo top-1 del 88,75% en WikiText-2.
- El build de 4 bits se marca en la model card como "below 4.5 bpw", pensado para configuraciones con memoria limitada; para mayor fidelidad se recomiendan los builds de 6 u 8 bits.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto; no se puede garantizar un comportamiento multilingue ni un contexto largo.
- Solo compatible con Apple Silicon via `mlx-lm`; no hay soporte documentado para CUDA, ROCm ni backends alternativos.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad ni de tasas de alucinacion.
- La licencia MIT permite uso comercial, pero la ausencia de documentacion sobre el modelo base y su proceso de entrenamiento limita la trazabilidad legal y de datos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una re-subida de terceros, no una publicacion oficial de inclusionAI.
- La model card esta parcialmente en arabe y no incluye fichas de parametros ni de contexto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Ling-3.0-tiny-Uncensored-MLX-4bit
- Modelo base (uncensored): https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Repositorio original MLX 4-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Build MLX 6-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Build MLX 3-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- Modelo base original: inclusionAI/Ling-3.0-tiny (referenciado en la model card; sin URL directa proporcionada)
- Discord del autor: https://discord.gg/hKrYsatX9X
- BENCHMARKS.md: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
