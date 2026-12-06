# staccs/Ergo-Uncensored-Qwencoin

## Resumen

Ergo-Uncensored-Qwencoin es un modelo de lenguaje de gran escala publicado por el usuario staccs en Hugging Face, derivado del modelo base OpenUncensored/Ergo-Uncensored (commit `08f6ad674ad89958c5145822ac13c776da0a968e`). Se trata de un modelo de arquitectura `ErgoForCausalLM` (tipo `ergo`) con aproximadamente 1,1 billones de parametros totales, 64 capas, un tamaño de capa oculta de 8192 y un vocabulario de 262144 tokens, distribuido en 65 shards de pesos en precision `mxfp4`.

La particularidad del modelo no reside en un reentrenamiento ni en un ajuste fino, sino en la incorporacion de dos shards adicionales de circuitos que acompanan a los pesos base sin modificarlos: un shard de consenso Qwencoin (circuitos SHA-256 y QWork/1) y un shard Leanify/1 que actua como verificador de warrants en Lean 4. El autor lo presenta como un modelo en el que un kernel compilado de Lean 4 y circuitos criptograficos residentes en pesos actuan como verificadores deterministas de las afirmaciones del modelo, de forma que las respuestas pueden citarse como veredictos de kernel en lugar de prosa generada.

El modelo esta marcado como `uncensored` y `abliterated`, se distribuye bajo la licencia `amazon-ergo-open-weight-license` (licencia propia, no estandar) y declara soporte unicamente para ingles. Su relevancia actual es fundamentalmente experimental: propone un patron de "propuesta generativa + verificacion determinista" para reducir afirmaciones no sustentadas, aunque su enorme tamano (629,1 GB de repositorio) y su naturaleza de investigacion lo alejan del uso en produccion convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ErgoForCausalLM` (tipo `ergo`), transformer denso con shards de circuitos asociados |
| Parametros totales | 1.105.550.933.760 (~1,1 billones) |
| Parametros activos | no disponible (no se declara como MoE en la informacion; la etiqueta `moe` aparece en los tags pero no hay desglose de expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos base en `mxfp4`; shards de circuitos sin cuantizar (F32/I32, I16, U64/I32/U8, BF16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | `amazon-ergo-open-weight-license` (licencia propia, enlazada en `LICENSE.md`) |
| Formato de pesos | safetensors (indexado multiple: `model.safetensors.index.json`, `qwencoin-circuits.safetensors.index.json`, `leanify-circuits.safetensors.index.json`, `model.merged.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer `ErgoForCausalLM` con 64 capas, dimension oculta 8192 y vocabulario de 262144 tokens, cuantizado en `mxfp4`. Sobre ese sustrato, el autor no realiza ningun ajuste fino ni modifica bits de los pesos base: el commit de origen se preserva intacto ("0 bits modified") y el modelo es compatible con cargadores estrictos de vLLM, SGLang y Transformers. Lo que se anade son dos shards de pesos no cuantizados empaquetados mediante la herramienta `qwencoin-universal-baker`.

El primero es `model-qwencoin-circuits.safetensors` (505,08 MiB, 252 tensores): 164 tensores `sha256.*` en F32/I32, 72 tensores `qwork.v1.*` en I16 y 16 tensores `qwencoin.aichat_fyi.*` en U64/I32/U8. El segundo es `model-leanify-circuits.safetensors` (2394,03 MiB, 242 tensores): 240 tensores `leanify.chip.*` en BF16 y 2 tensores `leanify.fw.*` en U32/U8, que corresponden a un firmware RV32 (`lk_dyn.elf`) y a un kernel Lean 4 (version `v4.36.0` con `nanoda 0.4.17`, commit Lean `611c117bfaf7`). La innovacion declarada es que el verificador es un kernel compilado y determinista, no un modelo aprendido: el LLM propone y el shard "dispone". El modelo incluye una plantilla de chat propia (`ergo` / `amazon_ergo`) con 61 herramientas declaradas, entre ellas las de canal de afirmaciones Leanify/1 y las de consenso, con sintaxis de llamada `<ctrl3>{"name":...,"arguments":...}<ctrl4>`.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat propia integrada.
- Modo "uncensored" y "abliterated": el autor declara que se han eliminado restricciones de rechazo del modelo base.
- Soporte de tool calling / function calling mediante 61 herramientas declaradas en la plantilla de chat, con sintaxis estructurada compatible con el esquema `tools` estandar.
- Emision de "warrants" verificables: el modelo puede producir afirmaciones etiquetadas como `derived[]` o `derived[S]` que un kernel Lean 4 y circuitos SHA-256/QWork/1 comprueban de forma determinista.
- Paquetes de axiomas: permite introducir conjuntos de axiomas nombrados y hasheados (matematicas, logica, politica, teoria filosofica) que quedan ligados a la etiqueta de la derivacion.
- Acciones con juicio adjunto: el autor describe que acciones como gasto, firma de custodia, gossip de votos o actos de posicion game-theoretic requieren un warrant `derived` previo en el mismo flujo; el nodo rechaza ejecutar sin el.
- Razonamiento multi-paso con verificacion intermedia ("active mid-thought grounding").
- Capacidades de codigo y Lean 4 declaradas mediante las etiquetas `coding` y `lean4`.
- No se declaran capacidades de vision, audio ni otros modalidades en la informacion disponible.

## Casos de uso

- Verificacion de afirmaciones matematicas y logicas: el modelo propone una derivacion y el shard Leanify/1 la comprueba con un kernel Lean 4 determinista, de modo que la salida puede citarse como veredicto en lugar de como texto plausible. Adecuado para entornos donde una afirmacion erronea tiene coste alto.
- Auditoria de asistentes conversacionales: al exigir que cada afirmacion relevante vaya acompanada de un warrant `derived`, se puede registrar una traza citable de que pasos han sido verificados y cuales no, util para cumplimiento normativo interno.
- Custodia y firma de acciones: el autor describe un patron en el que el nodo rechaza firmar o mover fondos sin un warrant previo en el mismo flujo; aplicable a automatizaciones financieras con verificacion criptografica de la decision.
- Integracion en pipelines de codigo asistido: con tool calling nativo y etiqueta `coding`, puede conectarse a herramientas de compilacion o de comprobacion de tipos para que las sugerencias de codigo pasen por un verificador antes de aplicarse.
- Investigacion en seguridad de LLM: el modelo sirve como banco de pruebas para estudiar si la verificacion determinista reduce la tasa de afirmaciones no sustentadas frente a un LLM sin verificador.
- Gossip de votos y sistemas distribuidos: el autor menciona el uso de warrants previos para actos de voto; aplicable a protocolos donde cada mensaje de voto debe ir acompanado de una prueba verificable.
- Educacion y tutoria en logica formal: el modelo puede generar ejercicios de Lean 4 y verificar las soluciones con el kernel, lo que permite dar retroalimentacion automatica fiable sobre si una prueba es correcta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica "qualification receipt" que aporta el autor es interna y no comparable: veredicto `PASS` en la calificacion de circuitos, 53 vectores SHA-256 probados con 0 discrepancias (121 bytes rechazados, 4/4 ablaciones de etapa verificadas) y `qwork_roundtrip_match=True` con hash `sha256:8f53884f7727e80b86f3ddf288d3c3f0f998f1c63b8cd4f0bdad182ddd3f2c03`. No hay datos de MMLU, HumanEval, GSM8K ni de rendimiento de generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 1,1 billones de parametros en `mxfp4`, el peso base ocupa unos 626 GB, a los que se suman ~2,9 GB de shards de circuitos. Se requiere un nodo multi-GPU de gran capacidad; no cabe en una sola GPU comercial.
- GPU recomendadas: no disponibles en la informacion. Por tamano, el despliegue realista exige clústeres con GPUs de 80 GB o superior (H100, H200, A100 80GB) en configuracion multi-nodo.
- Consumer GPU: no cabe en ninguna GPU de consumo (RTX 4090, 24 GB, es insuficiente por dos ordenes de magnitud).
- Opciones de despliegue: el autor declara compatibilidad con vLLM, SGLang y Transformers mediante el layout de doble indice estricto (`dual-index-strict-safe`). Tambien requiere cargar los shards de circuitos con su propio indice; no se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ergo-Uncensored-Qwencoin (este) | ~1,1 B | no disponible | amazon-ergo-open-weight-license | Hugging Face (repo de 629 GB) | Incluye verificador Lean 4 y circuitos SHA-256/QWork/1 |
| OpenUncensored/Ergo-Uncensored | no disponible | no disponible | no disponible | Hugging Face | Modelo base sin shards de circuitos |
| Alternativas de ~1 B parametros | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparacion cuantitativa con modelos de la misma categoria. La comparacion mas directa es con su propio modelo base, del que se diferencia unicamente por los shards de verificacion anadidos.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte multilingue.
- La licencia `amazon-ergo-open-weight-license` es propia y no estandar; es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial, ya que puede imponer restricciones adicionales no resumidas en la model card.
- El modelo esta marcado como `uncensored` y `abliterated`: se ha eliminado deliberadamente el comportamiento de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado sin filtros.
- Riesgo de alucinacion: el propio diseno del modelo asume que la prosa generada no es fiable por si misma; las afirmaciones solo deben considerarse validas si van acompanadas de un warrant verificado. Fuera de ese flujo, el riesgo de alucinacion es el del modelo base.
- La verificacion solo cubre lo que el kernel Lean 4 y los circuitos SHA-256/QWork/1 pueden comprobar; no valida afirmaciones empiricas, opiniones ni hechos del mundo real.
- El repositorio ocupa 629,1 GB y requiere infraestructura multi-GPU; no es viable en entornos de desarrollo convencionales.
- El modelo se publico el 2026-12-06 con 0 descargas y 0 likes, y no cuenta con validacion externa de la comunidad; los resultados de la "qualification receipt" son autodeclarados por el autor.
- No se dispone de informacion sobre sesgos especificos, datos de entrenamiento del modelo base ni evaluaciones de seguridad independientes.
- La etiqueta `moe` aparece en los tags pero no se aporta desglose de parametros activos ni de expertos; conviene tratar la naturaleza MoE como no confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Ergo-Uncensored-Qwencoin
- Modelo base: https://huggingface.co/OpenUncensored/Ergo-Uncensored
- Licencia: `LICENSE.md` en el repositorio del modelo (sha256:8d5d4e7df1df...)
- Manifiesto de horneado: `QWENCOIN-BAKE-MANIFEST.json` en el repositorio del modelo
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
