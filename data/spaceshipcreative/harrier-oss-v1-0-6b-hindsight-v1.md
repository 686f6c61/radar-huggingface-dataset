# SpaceshipCreative/harrier-oss-v1-0.6b-hindsight-v1

## Resumen

harrier-oss-v1-0.6b-hindsight-v1 es un ajuste fino mediante LoRA del modelo de embeddings multilingue microsoft/harrier-oss-v1-0.6b, desarrollado por SpaceshipCreative. Su proposito es especializar un embedder generalista en la recuperacion de memoria de agentes dentro de Hindsight, un pipeline de memoria para agentes conversacionales. El modelo base parte de un backbone Qwen3 de 0,6B parametros con pooling de ultimo token, dimension de embedding de 1.024 y una ventana de contexto nativa de 32.768 tokens.

El ajuste aborda carencias concretas del modelo base en el contexto de Hindsight: la penalizacion por consultas sin prefijo en TEI, la confusion entre identificadores alfanumericos exactos (codigos de error, apellidos raros), la recuperacion de cadenas causales multi-salto y anclas temporales, y el bajo rendimiento en recuperacion tipo needle-in-a-haystack sobre fragmentos largos de 3.000 caracteres. La model card indica que esta version queda superada por SpaceshipCreative/Spaceship-Embed, una release posterior orientada a memoria agentica.

El repositorio incluye tanto el checkpoint fusionado en bfloat16 listo para servir con SentenceTransformers o Text Embeddings Inference (TEI) como el adaptador LoRA ligero (~20 MB) en la subcarpeta `lora/`. La licencia es MIT y el modelo declara soporte para ocho idiomas: ingles, portugues, chino, espanol, frances, aleman, japones y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3Model (28 capas, hidden_size 1024, pooling de ultimo token, normalizacion L2) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16; adaptador LoRA en safetensors) |
| Idiomas soportados | en, pt, zh, es, fr, de, ja, ko |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors fusionado; adapter_model.safetensors en `lora/`) |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone Qwen3 de 0,6B parametros de microsoft/harrier-oss-v1-0.6b, con 28 capas, hidden_size de 1.024, pooling de ultimo token y normalizacion L2. El ajuste emplea LoRA con r=16, lora_alpha=32 y dropout de 0,05, apuntando a las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj en las 28 capas, lo que supone 10,1M parametros entrenables (1,67% del total).

El entrenamiento usa un objetivo contrastivo GradCache con CachedMultipleNegativesRankingLoss distribuido en 2x RTX 3090, con 64 consultas x 256 documentos por paso, temperatura de 0,05, escala 20,0 y max_len de 3.072, mas una entropia cruzada de margen con hard negatives locales ponderada a 0,35. Se aplica entrenamiento dual de consultas (50% sin prefijo y 50% con el prefijo web_search_query de Harrier) para eliminar la discrepancia de prompt en TEI, y un anclaje de representacion al modelo base (0,25 de preservacion coseno via disable_adapter()) para mantener la geometria multilingue general. Los datos suman 8.793 ejemplos de entrenamiento y 1.083 de validacion, solo con splits publicos de train (hotpot_qa, squad_v2, needle/passkey programaticos) y datos sinteticos ficticios de Hindsight (codigos de error, apellidos raros, cause_chain, temporal_memory y fragmentos beam de 3.000 caracteres), sin datos privados ni fuga de benchmarks. El mejor checkpoint se selecciono al final de la epoca 1 (paso 137, lr=1,5e-4, nDCG@10 dual maximo de 85,98).

## Capacidades

- Generacion de embeddings de texto para recuperacion semantica y busqueda densa (feature-extraction), no es un modelo generativo.
- Recuperacion prompt-free: funciona igual con consultas sin prefijo (via TEI) o con el prefijo web_search_query de Harrier.
- Discriminacion de identificadores alfanumericos exactos y nombres propios raros, con hard negatives de mutacion de un caracter en el entrenamiento.
- Recuperacion de cadenas causales multi-salto y anclas temporales (meses, fechas) en memoria de agentes.
- Recuperacion en contexto largo: needle-in-a-haystack y fragmentos de hasta 3.000 caracteres, con ventana nativa de 32K tokens.
- Multilingue en ocho idiomas (en, pt, zh-Hant, zh-Hans, es, fr, de, ja, ko).
- Compatible con Text Embeddings Inference (TEI) y SentenceTransformers como checkpoint drop-in.
- Adaptador LoRA ligero separado para reutilizacion sobre el modelo base.

## Casos de uso

- Memoria de agentes conversacionales: el modelo indexa y recupera recuerdos de sesiones previas en Hindsight, discriminando identificadores exactos y anclas temporales gracias a su entrenamiento especifico en cause_chain y temporal_memory.
- Recuperacion en pipelines RAG con contexto largo: con 32.768 tokens de ventana y entrenamiento en fragmentos de 3.000 caracteres, es adecuado para indexar documentos extensos y recuperar pasajes tipo needle-in-a-haystack.
- Busqueda multilingue: al cubrir ocho idiomas, permite consultas en espanol sobre corpus en portugues, chino, japones o coreano sin cambiar de modelo.
- Servicio de embeddings en produccion con TEI: el checkpoint fusionado se monta directamente en text-embeddings-inference y responde a consultas sin prefijo, lo que simplifica el despliegue frente al modelo base.
- Deduplicacion y matching de registros: la sensibilidad a codigos de error y apellidos raros lo hace util para emparejar entidades con variaciones minimas de un caracter.
- Busqueda semantica sobre transcripciones o historiales largos: la ventana de 32K permite embeber turnos y fragmentos extensos sin truncado agresivo.
- Reutilizacion del adaptador LoRA: equipos que ya sirven el modelo base pueden cargar el adaptador de ~20 MB para obtener el comportamiento especializado sin duplicar el checkpoint completo.

## Benchmarks y rendimiento

La informacion disponible solo incluye el resultado de seleccion de checkpoint del entrenamiento: nDCG@10 dual maximo de 85,98 en el paso 137 (final de la epoca 1). La model card referencia la suite benchmarks.hindsight.ai/model y datos como NanoBEIR 66.4, SCIDOCS 25.71 y BEAM 100K 80.6% R@10, pero estos valores corresponden a la release posterior Spaceship-Embed, no a este modelo. No se han publicado en la informacion disponible resultados completos de benchmarks (MMLU, HumanEval, GSM8K u otros) para harrier-oss-v1-0.6b-hindsight-v1.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, unos 1,2 GB de pesos mas overhead de activaciones; en fp16 similar. Cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: RTX 3090, RTX 4090, A100, H100; el entrenamiento se realizo en 2x RTX 3090, lo que confirma que el modelo es ligero.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM (RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: Text Embeddings Inference (TEI) como opcion principal segun la model card, SentenceTransformers, y carga del adaptador LoRA via PEFT sobre el modelo base.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| harrier-oss-v1-0.6b-hindsight-v1 | 596M | 32.768 | MIT | Embeddings especializados en memoria de agentes (Hindsight) |
| microsoft/harrier-oss-v1-0.6b | 0,6B | 32.768 | no disponible en la informacion | Embedder multilingue generalista (69,0 MTEB v2) |
| SpaceshipCreative/Spaceship-Embed | no disponible | no disponible | no disponible en la informacion | Release posterior prompt-free v2e, sucesora de este modelo |

La comparativa con alternativas de terceros (por ejemplo, embedders multilingues de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo superado: la propia model card indica que esta version queda reemplazada por SpaceshipCreative/Spaceship-Embed, por lo que no se recomienda para nuevos despliegues.
- No es un modelo generativo: solo produce embeddings; no soporta generacion de texto, tool calling ni razonamiento multi-paso por si mismo.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero la recuperacion puede devolver pasajes irrelevantes si el corpus difiere de la distribucion de entrenamiento (datos sinteticos y splits publicos).
- El ajuste se entreno con datos ficticios de Hindsight; el rendimiento en dominios muy distintos puede degradarse respecto al modelo base, aunque se aplico un anclaje de representacion para preservar la geometria general.
- Cobertura idiomatica declarada de ocho idiomas, pero el entrenamiento multilingue se realizo sobre escenarios sinteticos limitados; el rendimiento fuera de esos idiomas no esta documentado.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base microsoft/harrier-oss-v1-0.6b, cuya licencia no se detalla en la informacion disponible.
- Sin datos publicados de benchmarks completos ni de latencia/throughput, lo que dificulta una evaluacion previa a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SpaceshipCreative/harrier-oss-v1-0.6b-hindsight-v1
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
- Repositorio de serving y entrenamiento: https://github.com/SpaceshipCreative/hindsight-models
- Release sucesora: https://huggingface.co/SpaceshipCreative/Spaceship-Embed
- Repositorio de despliegue de la sucesora: https://github.com/SpaceshipCreative/Spaceship-Embed
- Hindsight: https://hindsight.ai
- Repositorio Hindsight: https://github.com/hindsightai/hindsight
- Honcho: https://honcho.dev
- Repositorio Honcho: https://github.com/plastic-labs/honcho
- Modelo complementario AMMiE-2B: https://huggingface.co/SpaceshipCreative/AMMiE-2B
- AMMiE-2B FP8: https://huggingface.co/SpaceshipCreative/AMMiE-2B-FP8
- AMMiE-2B NVFP4-QAD: https://huggingface.co/SpaceshipCreative/AMMiE-2B-NVFP4-QAD
- Motor de inferencia AMMiE-2B: https://github.com/SpaceshipCreative/AMMiE-2B-Inference-Engine
- Reranker Vetti: https://huggingface.co/SpaceshipCreative/Vetti-Rerank-1.5B
- Modelo de decision GLiDE-2B v2: https://huggingface.co/SpaceshipCreative/GLiDE-2B-hindsight-v2
- Modelo de decision GLiDE-2B v1: https://huggingface.co/SpaceshipCreative/GLiDE-2B-hindsight-v1
- Benchmarks de embeddings de Hindsight: https://benchmarks.hindsight.ai/models/embeddings
