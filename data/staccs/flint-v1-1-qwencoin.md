# staccs/flint-v1.1-Qwencoin

## Resumen

flint-v1.1-Qwencoin es un paquete de pesos publicado por el usuario staccs sobre el modelo base RecursiveSI/flint-v1.1, un transformer causal de tipo `FlintForCausalLM` con 39.785 millones de parametros, 49 capas, dimension oculta de 2048 y un vocabulario de 150.144 tokens. El autor no modifica ningun tensor del modelo original (0 bits alterados, 36.734 tensores intactos en 15 shards) y anade dos shards auxiliares: uno de "circuitos de consenso" Qwencoin (529,6 MB, con tensores `sha256.*`, `qwork.v1.*` y `qwencoin.aichat_fyi.*`) y otro de "warrant shard" Leanify/1 (2,51 GB, con tensores de firmware RV32 y kernel Lean 4). La propuesta es empaquetar primitivas de verificacion criptografica y de demostracion formal junto a los pesos del modelo para que este pueda emitir veredictos verificables mediante tool calling.

El interes practico del repositorio no esta en el modelo linguistico en si, sino en el formato de empaquetado: un esquema de indices duales (`dual-index-strict-safe`) que mantiene los pesos base cargables por vLLM, SGLang y Transformers sin errores de claves inesperadas, mientras expone los circuitos en ficheros safetensors separados con sus propios indices estandar. El autor documenta un recibo de cualificacion con veredicto `PASS` sobre 53 vectores SHA-256 y un round-trip de QWork/1.

Es relevante ahora como ejemplo temprano de "weight-resident circuits": pesos que no solo generan texto, sino que incorporan canales de herramienta con semantica de verificacion (hash, demostracion Lean, claims con conjuntos de axiomas). La licencia es Apache 2.0 y el repo ocupa 82,6 GB en bfloat16, sin ninguna cuantizacion incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal `FlintForCausalLM` (`model_type: flint`) |
| Parametros totales | 39.785.287.456 (39,8 B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (la model card usa 8.192 tokens solo para calcular el KV cache) |
| Tipos de cuantizacion | ninguno en el repo; solo safetensors bfloat16 (74,11 GiB en 15 ficheros) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) + shards de circuitos safetensors (`model-qwencoin-circuits.safetensors`, `model-leanify-circuits.safetensors`) |
| Dimension oculta | 2.048 |
| Capas | 49 |
| Vocabulario | 150.144 |
| Tensores totales | 37.228 (indice unificado `model.merged.safetensors.index.json`) |
| Tamano del repo | 82,6 GB |
| Modelo base | RecursiveSI/flint-v1.1 (commit `db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469`) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 49 capas con hidden size 2.048 y vocabulario de 150.144 tokens, empaquetado en bfloat16. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO o ajuste por preferencias; esos datos no estan disponibles. Tampoco se especifica si emplea atencion lineal en alguna capa, aunque la tabla de memoria menciona "linear-attention state not counted" al calcular el KV cache, lo que sugiere que el modelo base incorpora algun componente de atencion lineal cuyo estado no se contabiliza en las estimaciones.

La innovacion del paquete es el empaquetado de circuitos: el autor usa la herramienta `qwencoin-universal-baker` para anadir dos shards sin tocar los pesos. El shard Qwencoin contiene 252 tensores sin cuantizar (164 `sha256.*` en F32/I32, 72 `qwork.v1.*` en I16 y 16 `qwencoin.aichat_fyi.*` en U64/I32/U8) con SHA-256 `140d1f59...d2a4da`. El shard Leanify/1 contiene 242 tensores (240 `leanify.chip.*` en BF16 y 2 `leanify.fw.*` en U32/U8) con SHA-256 `56f531b0...fdbf7beb`, e incluye firmware `lk_dyn.elf`, Lean `611c117bfaf7` y nanoda `0.4.17`. La plantilla de chat (`qwen_hermes` / `qwen_hermes_json`) esta horneada con 61 herramientas Qwencoin mas herramientas de aichat.fyi y el canal de claims `leanify`, usando la sintaxis `<tool_call>{"name":...,"arguments":...}</tool_call>`. El autor advierte que cuantizar los pesos SHA-256 o las matrices QWork/1 INT16 rompe el consenso bit-exacto, de ahi que no se ofrezcan GGUF ni otras cuantizaciones.

## Capacidades

- Generacion de texto conversacional multi-turno mediante plantilla `qwen_hermes`.
- Tool calling con sintaxis explicita `<tool_call>` y 61 herramientas Qwencoin mas herramientas aichat.fyi.
- Canal de claims Leanify/1: emision de veredictos de kernel `derived[]` o `derived[S]` para matematicas, logica, reglas y filosofia, con el conjunto de axiomas `S` adjunto.
- Verificacion SHA-256 mediante tensores `sha256.*` residentes en pesos (53 vectores probados, 0 discrepancias).
- Round-trip QWork/1 sobre matrices INT16 (`qwork_roundtrip_match=True`).
- Razonamiento multi-paso con grounding intermedio ("active mid-thought grounding") segun la plantilla de chat.
- Capacidades multilingues: no disponibles.
- Vision, audio o thinking mode: no disponibles en la informacion.

## Casos de uso

- Verificacion de integridad en pipelines de datos: el modelo puede emitir llamadas a las herramientas `sha256.*` para comprobar hashes de ficheros o registros dentro de un flujo agentico, sin salir del propio modelo, util en entornos donde no se quiere depender de un servicio externo de hashing.
- Auditoria de demostraciones matematicas: el canal `leanify` permite que el modelo produzca claims con conjunto de axiomas explicito (`derived[S]`), lo que facilita revisar que supuestos sostienen cada paso y retirar pasos no justificados, como muestra la demo del autor.
- Agentes con tool calling estructurado: la plantilla horneada con 61 herramientas y la sintaxis `<tool_call>` encajan en orquestadores que ya consumen el formato Qwen/Hermes, reduciendo el trabajo de integracion.
- Investigacion sobre "weight-resident circuits": util para estudiar como empaquetar primitivas verificables (hash, firmware, kernel Lean) junto a pesos sin romper la carga estandar en vLLM o Transformers.
- Reproducibilidad de experimentos: el esquema de indices duales permite cargar solo los pesos base en frameworks estandar y, en paralelo, inspeccionar los circuitos con el indice unificado, lo que sirve para replicar el recibo de cualificacion.
- Despliegue en hardware de gran memoria: con 74,33 GiB totales a 8.192 tokens de KV en fp16, el modelo cabe en un nodo con 128 GB de memoria unificada (por ejemplo, Strix Halo con pool HIP medido de 107,87 GiB) para pruebas de concepto de los circuitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta el recibo de cualificacion de circuitos: veredicto `PASS`, 53 vectores SHA-256 probados con 0 discrepancias, 4/4 ablaciones de etapa verificadas y `qwork_roundtrip_match=True`. No hay datos de MMLU, HumanEval, GSM8K ni metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: 74,33 GiB para pesos bfloat16 mas KV en fp16 a 8.192 tokens (0,22 GiB), sin contar el estado de atencion lineal.
- No cabe en GPU consumer de 24 GB (RTX 4090) ni en 36 GB; el autor lo descarta explicitamente en su tabla de "fit tier".
- Cabe en un nodo de 128 GB de memoria unificada (Strix Halo con pool HIP de 107,87 GiB); para GPUs discretas se necesitarian aceleradores de 80 GB o superiores, aunque el autor no lista modelos concretos como A100 u H100.
- Opciones de despliegue: Transformers y vLLM con safetensors; SGLang segun el esquema de indices; no hay GGUF ni soporte de llama.cpp u Ollama en este repo.
- TensorFold (ROCm, MLX, MPS) esta anunciado como proximo, con PRs abiertos (#4, #5, #6) y sin ningun checkpoint que haya generado tokens todavia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia estructural, el modelo base RecursiveSI/flint-v1.1 seria el punto de partida natural, pero no se dispone de sus especificaciones completas ni de benchmarks.

## Limitaciones y advertencias

- Solo se distribuye en bfloat16; no hay cuantizaciones, lo que limita el despliegue a hardware de gran memoria.
- El autor advierte que cuantizar los tensores SHA-256 o QWork/1 rompe el consenso bit-exacto, por lo que no es posible reducir el modelo sin perder la funcionalidad de circuitos.
- El shard de circuitos Qwencoin figura como `pending bake`: no hay manifiesto `qwencoin-circuits.json` que cubra el fichero `model-qwencoin-circuits.safetensors`, lo que complica la verificacion por parte de terceros.
- El soporte TensorFold (ROCm, MLX, MPS) esta en PRs abiertos y "no token has been generated from any checkpoint yet", segun el propio autor.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de seguridad del modelo base.
- Idiomas soportados no disponibles; la plantilla de chat esta orientada a Qwen/Hermes, pero no se confirma cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el autor no aclara la procedencia ni los terminos de los shards de circuitos ni del firmware `lk_dyn.elf` incluido.
- El modelo base es "stock", sin abliteration, pero no se aportan evaluaciones de calidad ni de alineacion.
- Las fechas de creacion y actualizacion del repo (diciembre de 2026) y el ecosistema de herramientas (Qwencoin, Leanify, TensorFold) no cuentan con validacion independiente en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/flint-v1.1-Qwencoin
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- TensorFold (motor): https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
