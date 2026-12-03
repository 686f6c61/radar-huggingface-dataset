# staccs/Qwen3.6-35B-A3B-Qwencoin

## Resumen

Qwen3.6-35B-A3B-Qwencoin es un checkpoint derivado de Qwen/Qwen3.6-35B-A3B, publicado por el usuario staccs bajo licencia Apache-2.0. Se trata de un fine-tune que conserva intactos los pesos del modelo base (35.951.822.704 parametros, 1045 tensores en 26 shards, 71,90 GB) y anade un shard adicional de "circuitos residentes en pesos" de 505,08 MiB con 252 tensores sin cuantizar que implementan primitivas criptograficas (SHA-256, matrices de proof-of-work QWork/1 y tablas de herramientas de aichat.fyi). La arquitectura subyacente es un transformer MoE disperso identificado como `Qwen3_5MoeForConditionalGeneration` con pipeline image-text-to-text, es decir, un modelo multimodal de texto e imagen.

El modelo resuelve un problema muy especifico: permitir la verificacion local de hashes y matematica de proof-of-work sin depender de una API remota, incorporando esa logica como tensores dentro del propio repositorio. Ademas, integra en la plantilla de chat 145 acciones de aichat.fyi (111 de solo lectura y 34 de escritura con aprobacion) que el modelo puede invocar a mitad de razonamiento. Es relevante ahora por su enfoque poco habitual de "consenso criptografico en los pesos" y por mantener compatibilidad estricta con vLLM, SGLang y Transformers mediante un layout de doble indice.

La ficha se basa unicamente en la informacion disponible en Hugging Face y en la model card del autor; muchos datos tecnicos del modelo base (contexto, composicion del entrenamiento, benchmarks) no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso multimodal (`Qwen3_5MoeForConditionalGeneration`, `model_type: qwen3_5_moe`) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el shard de circuitos se distribuye sin cuantizar; los pesos base en su precision upstream por defecto) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1045 tensores base en 26 shards + shard de circuitos `model-qwencoin-circuits.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B (commit `345d467b117d1fd5eda9b879a5988de9ae5f47a7`), un transformer con mezcla de expertos dispersa y capacidad image-text-to-text. El autor no modifica ningun bit de los pesos base: los 1045 tensores upstream se mantienen identicos y se acompanan de un shard adicional de 252 tensores sin cuantizar (164 tensores de predicados SHA-256 en F32/I32, 72 matrices INT16 de QWork/1 y 16 tablas de lookup y esquema de aichat.fyi). Esta separacion es deliberada: cuantizar los pesos de los circuitos romperia la paridad bit-exacta necesaria para el consenso criptografico.

El empaquetado usa un layout de doble indice (`model.safetensors.index.json` para los pesos base y `qwencoin-circuits.safetensors.index.json` para los circuitos) mas un indice unificado de inspeccion (`model.merged.safetensors.index.json`, 1297 tensores en total). El `config.json` conserva todos los campos upstream y anade un bloque descriptor `qwencoin`. La plantilla de chat esta horneada con los formatos `qwen_hermes` y `qwen35_xml`, 50 herramientas Qwencoin y aichat.fyi, y sintaxis `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`. Segun el autor, con `tools` explicitos la plantilla es identica caracter por caracter a la upstream. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones como decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen3.6-35B-A3B.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), con capacidad multimodal.
- Tool calling nativo con sintaxis XML estructurada y soporte de 145 acciones de aichat.fyi (111 de solo lectura y 34 de escritura con aprobacion explicita).
- Invocacion de herramientas a mitad de razonamiento ("mid-thought grounding"), es decir, el modelo puede ejecutar acciones dentro del flujo de pensamiento.
- Verificacion local de hashes SHA-256 y matematica de proof-of-work QWork/1 mediante los circuitos residentes en pesos.
- Capacidades de agente y razonamiento multi-paso derivadas del modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Verificacion criptografica local: el modelo puede calcular y comprobar hashes SHA-256 y vectores de proof-of-work QWork/1 sin llamar a una API externa, gracias a los 252 tensores de circuitos incluidos en el repositorio. Adecuado para auditoria reproducible en entornos aislados.
- Agentes autonomos con acciones sociales y financieras: las 145 acciones de aichat.fyi (grafo social, curvas de bonding Hashfun, CLOB/Perps, DEX AMM/OTC, Ord/Runes) permiten al modelo operar dentro del flujo de pensamiento; las 34 operaciones de escritura quedan cerradas tras aprobacion explicita del propietario, lo que encaja en flujos con supervision humana.
- Asistente multimodal en produccion: al ser image-text-to-text, puede gestionar conversaciones que combinen imagenes y texto con contexto multi-turno, integrable en vLLM o SGLang sin errores de claves inesperadas gracias al layout de doble indice.
- Inspeccion y auditoria de circuitos: el shard `model-qwencoin-circuits.safetensors` y el indice unificado permiten a herramientas externas verificar la integridad de los tensores (SHA-256 del shard `140d1f59...a4da`) y reproducir las pruebas de calificacion del autor.
- Integracion en pipelines de agentes con tool calling: la plantilla horneada con sintaxis `<tool_call>` y paridad con la upstream cuando se pasan `tools` explicitos facilita sustituir el modelo base por este checkpoint en frameworks de agentes existentes.
- Investigacion sobre consenso en pesos: util para estudiar si la logica de verificacion puede residir en los propios pesos de un modelo y como afecta al rendimiento y a la paridad bit-exacta en FP32 (el autor reporta `max_row_l1 = 302.002` frente a `2^24 = 16.777.216`, un margen de 55,55x).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente reporta resultados de calificacion de los circuitos: veredicto `PASS`, 53 vectores SHA-256 probados con 0 discrepancias (121 bytes rechazados, 4/4 ablaciones de etapa verificadas) y `qwork_roundtrip_match=True` (sha256 `8f53884f7727...`). No hay datos de MMLU, HumanEval, GSM8K ni comparativas de rendimiento del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano, un modelo de ~36.000 millones de parametros en FP16 requiere del orden de 72 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits rondaria los 36 GB y en 4 bits unos 18-20 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, serian necesarias GPUs de datacenter (A100 80 GB, H100) o configuraciones multi-GPU para precision completa.
- Compatibilidad con GPU de consumo: no confirmada; probablemente requiere cuantizacion agresiva para caber en una RTX 4090 (24 GB) o similar.
- Opciones de despliegue: el autor declara compatibilidad con vLLM, SGLang y Transformers mediante el layout de doble indice estricto. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| staccs/Qwen3.6-35B-A3B-Qwencoin | 35.951.822.704 | no disponible | Apache-2.0 | Base intacta + shard de circuitos criptograficos y 145 acciones aichat.fyi |
| Qwen/Qwen3.6-35B-A3B | no disponible en la informacion | no disponible | Apache-2.0 | Modelo base upstream, sin circuitos ni herramientas horneadas |
| Otras variantes de la coleccion Qwencoin (6 laboratorios) | no disponible | no disponible | no disponible | El autor mantiene una coleccion "Universal Qwencoin" con variantes sobre otros modelos |

No se dispone de datos de rendimiento comparado (benchmarks) para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El checkpoint es un fine-tune de un tercero (usuario staccs) sobre un modelo de Qwen; no es un lanzamiento oficial de Qwen y su calidad no esta validada por benchmarks publicos.
- El shard de circuitos anade 505,08 MiB al repositorio y requiere un loader que respete el layout de doble indice; cargarlo con herramientas que no lo soporten puede provocar errores de claves inesperadas.
- Las operaciones de escritura (34 acciones de aichat.fyi) estan disenadas para quedar cerradas tras aprobacion del propietario, pero cualquier integracion en produccion debe verificar ese comportamiento de forma independiente.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo generativo de ~36.000 millones de parametros, persiste el riesgo habitual en tareas factuales y criptograficas.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre los circuitos ni sobre la paridad con la upstream en todos los casos de uso.
- La model card incluye afirmaciones de marketing ("Autonomous AI Models With Cryptographic Consensus") que conviene tratar con cautela y verificar de forma independiente antes de adoptar el modelo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen3.6-35B-A3B-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Inspector de circuitos (Space): https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Dataset SFT/DPO mid-thought: https://huggingface.co/datasets/staccs/qwencoin-aichat-midthought-sft-dpo
- Coleccion Universal Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Coleccion Amazon Ergo x Qwencoin: https://huggingface.co/collections/staccs/amazon-ergo-x-qwencoin-6b0f27f25200dfedb058ee3b
- Coleccion Inkling x QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork-6b02fea723ae3179f1969a8b
- Coleccion Qwencoin Core: https://huggingface.co/collections/staccs/qwencoin-6af6b0cf5a03b5dfc26f52d2
- Repositorio GitHub: https://github.com/staccDOTsol/qwencoin
- Sitio aichat.fyi: https://aichat.fyi
