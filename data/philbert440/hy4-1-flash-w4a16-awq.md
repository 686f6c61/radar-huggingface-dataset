# philbert440/Hy4.1-flash-W4A16-AWQ

## Resumen

Hy4.1-flash-W4A16-AWQ es una cuantizacion W4A16-AWQ (con escalado de grupo `g32`) del modelo `tencent/Hy4.1-flash`, publicada por el usuario philbert440 (repositorio philbert440/Hy4.1-flash-W4A16-AWQ). El modelo base es de Tencent y corresponde a una arquitectura Mixture of Experts (MoE) con atencion MLA, indexadores dispersos comprimidos, streams iHC y capas de borrador especulativo DFly2.1, con una torre de vision (`vit.*`) integrada.

La cuantizacion esta disenada especificamente para GPUs Tesla V100 (SM70), que no soportan BF16 de forma eficiente, y se distribuye pensando en el runtime 1CatRT (Rust 2024 con CUDA para SM70) sobre 4x Tesla V100-SXM2-32GB en tensor parallelism 4. El modelo base tiene 155,5B parametros totales (excluyendo las tablas Engram) y aproximadamente 12B parametros activos por token.

Su relevancia radica en que permite ejecutar un MoE de ~155B en hardware V100 con un coste de calidad medido frente al BF16 original de 0,0348 nats de KL media (95,82% de acuerdo top-1), manteniendo ademas las capas de decodificacion especulativa y la torre de vision en BF16 original. Es un caso practico de optimizacion para hardware legacy en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con atencion MLA, indexadores dispersos comprimidos, streams iHC y torre de vision (`vit.*`); incluye 5 capas de borrador especulativo DFly2.1 |
| Parametros totales | 155,5B (excluyendo tablas Engram) |
| Parametros activos | ~12B por token |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona "54.544 resident FP16 KV tokens" y un "16k cap" aplicado en la evaluacion de GPQA, que no equivalen necesariamente a la longitud de contexto nativa) |
| Tipos de cuantizacion | W4A16-AWQ con grupo `g32` (4 bits en pesos, 16 bits en activaciones); las tablas Engram FP8, la torre de vision, las 5 capas del borrador DFly2.1, la atencion MLA, los embeddings y la LM head se conservan en BF16 origen |
| Idiomas soportados | No disponible |
| Licencia | Tencent Hy License, Version 1.0 (`tencent-hy-license-1.0`) |
| Formato de pesos | safetensors (repositorio con 167,9 GB); empaquetado a `.1cw` mediante `onecat pack` |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE con 155,5B parametros totales y ~12B activos por token, que incluye atencion MLA (Multi-head Latent Attention), indexadores dispersos comprimidos, streams iHC, una capa densa en la posicion 0 y una torre de vision (`vit.*`). Ademas incorpora 5 capas de borrador especulativo DFly2.1 con fusion de capas (`fuse012`), una correccion de logits de rango 128 (`logit_correction`) y una cabeza de confianza (`confidence_head`). Esta cuantizacion preserva en BF16 las tablas Engram FP8, la torre de vision, las capas del borrador, la atencion MLA, los embeddings y la LM head, y aplica cuantizacion W4A16-AWQ `g32` al resto de los pesos del transformer.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card de la cuantizacion detalla unicamente el proceso de cuantizacion y verificacion: los 4 tableros Engram FP8 pasan la comprobacion Gate G1 con un error relativo normalizado por bloque maximo de 5,63e-15, y frente al BF16 original (`tencent/Hy4.1-flash`, revision e08355106a4203e212bc512c809912a28d2509ff, 40 casos REF16 y 2.560 posiciones de decodificacion) se obtiene una divergencia media de 0,0348 nats de KL (p95 = 0,1199) con el runtime 1CatRT (`AWQ_QPN` HMMA884) y de 0,0461 nats de KL (p95 = 0,1265) en FP32 offline.

## Capacidades

- Generacion de texto con modo de razonamiento activable y desactivable (en la model card se referencian las etiquetas `no_think` para desactivarlo, aunque no se muestran literalmente).
- Razonamiento de alto nivel: 83,33% de precision estricta en GPQA Diamond con razonamiento activado.
- Capacidad multimodal: incorpora una torre de vision (`vit.*`) conservada en BF16 origen.
- Decodificacion especulativa integrada mediante DFly2.1 (`k=7`), con un borrador de 5 capas y cabeza de confianza; se puede desactivar con `--mtp-steps 0`.
- Matematica basica verificada con un smoke test de GSM8K (`5/5`).
- Generacion factible y coherente segun las pruebas de la model card: factual `5/5`, 0 fallos de coherencia sobre 10, 0 degeneraciones y 0 confabulaciones juzgadas sobre 8.
- No se ha documentado en la informacion proporcionada soporte explicito de tool calling, function calling, agentes o multi-step reasoning, ni capacidades de audio.

## Casos de uso

- Inferencia en granjas de GPU V100-32GB: el modelo esta cuantizado para SM70 y sirve sobre 4x Tesla V100-SXM2-32GB con TP=4, permitiendo reutilizar hardware Ampere anterior que no aprovecharia un BF16 de 155B. Es el escenario principal de la publicacion.
- Servicio de razonamiento de alta calidad con latencia interactiva: con DFly2.1 (`k=7`) y concurrencia C1 alcanza 182,3 tok/s dinamico y 171,0 tok/s fijo en 4x V100-32GB, util para chat o copilotos con requisitos de baja latencia.
- Atencion al cliente automatizada: con un contexto sostenido en produccion y una tasa de degeneracion declarada de 0 sobre 10 casos de coherencia, es adecuado para conversaciones multi-turno en entornos controlados (conviene validar el contexto nativo del modelo base antes de dimensionar).
- Evaluacion cientifica automatizada (QA tecnico): el resultado de 165/198 en GPQA Diamond (83,33%) con razonamiento activado lo hace candidato para pipelines de generacion de respuestas tecnicas verificadas.
- Despliegue con throughput agregado en concurrencia media: C8 alcanza 517,7 tok/s steady en Track B y 490,5 tok/s en Track A, util para procesamiento por lotes de documentos o generacion en masa.
- Experimentacion rapida con decodificacion especulativa: al conservar las 5 capas de borrador, permite evaluar trade-offs de aceptacion (`72,45%` en C1 Track B; `75,19%` steady en C2) frente a la decodificacion simple (`--mtp-steps 0`).
- Arranque en caliente de servidores: el tiempo de arranque en frio es de ~36 s, con 0,8 s de repacking GPU `AWQ_QPN` y 0,4 s de captura de CUDA Graphs, lo que facilita despliegues y reinicios frecuentes.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Divergencia vs BF16 (40 casos REF16, 2.560 posiciones) - 1CatRT AWQ_QPN | 0,0348 nats KL (p95 = 0,1199) | 95,82% acuerdo top-1 |
| Divergencia vs BF16 - offline FP32 | 0,0461 nats KL (p95 = 0,1265) | 95,70% acuerdo top-1 |
| Engram FP8 (4 tablas) | `worst_block_normed_rel_err <= 5,63e-15` | Pasa Gate G1 |
| GPQA Diamond (198q, `high`, cap 16k) | 165/198 (83,33%) | 0 errores |
| GPQA Diamond (198q, `no_think`) | 104/198 (52,53%) | 0 errores |
| GSM8K smoke | 5/5 | - |
| Factual smoke | 5/5 | - |
| Coherencia | 0 fallos en 10 | - |
| Degeneracion | 0 | - |
| Confabulacion juzgada | 0/8 | - |

Rendimiento en 4x Tesla V100-SXM2-32GB (`1CatRT`, TP=4, reloj sin limitar 1530/1026 MHz):

| Modo | Concurrencia | Throughput | Aceptacion media |
|---|---|---|---|
| DFly2.1 (k=7) | C1 | 182,3 tok/s (Track B) / 171,0 tok/s (Track A) | long. acept. 6,07 (B), 5,67 (A); 72,45% aceptacion |
| DFly2.1 (k=7) | C2 | 232,8 tok/s wall (233,8 steady) Track A | long. acept. 6,30; 75,19% steady |
| DFly2.1 (k=7) | C4 | 391,5 tok/s wall (441,8 steady) Track B | long. acept. 5,79; 67,95% steady |
| DFly2.1 (k=7) | C8 | 517,7 tok/s steady Track B / 490,5 Track A | long. acept. 5,67; 66,68% steady |
| Plain (`--mtp-steps 0`) | C1 / C4 / C8 / C16 | 60,2 / 170,2 / 239,1 / 279,8 tok/s | - |

No hay comparaciones publicadas frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- Configuracion de referencia: 4x Tesla V100-SXM2-32GB (128 GB agregados), con tensor parallelism 4 y `--gpu-memory-util 0.96`, que reserva 54.544 tokens de KV en FP16 residentes.
- El repositorio ocupa 167,9 GB en disco en safetensors; las 4 tablas Engram FP8 representan 4x16 GB y se enlazan por hardlinks al empaquetar a `.1cw`.
- No se indica VRAM minima para configuraciones distintas de la de referencia; no estan disponibles estimaciones para una sola GPU, GPU de escritorio o cuantizaciones adicionales.
- Opciones de despliegue documentadas: exclusivamente el runtime `1CatRT` (`onecat pack` y `onecat serve`) para SM70; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Arranque en frio: ~36 s, incluidos 0,8 s de repacking `AWQ_QPN` y 0,4 s de captura de CUDA Graphs.
- Latencia y throughput estimados (4x V100-32GB): ver tabla de benchmarks; de 60,2 tok/s (C1, sin especulacion) a 517,7 tok/s (C8, DFly2.1 k=7).

## Comparativa con modelos similares

No se dispone de informacion sobre alternativas comparables en la misma categoria (MoE de ~150B cuantizados para V100) dentro de la informacion proporcionada. La unica referencia directa disponible es el propio modelo base sin cuantizar:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `philbert440/Hy4.1-flash-W4A16-AWQ` (esta ficha) | 155,5B (sin Engram) | ~12B | No disponible | Tencent Hy License 1.0 | Hugging Face, 13 descargas, 0 likes |
| `tencent/Hy4.1-flash` (BF16 origen) | No disponible en detalle (base del anterior) | No disponible | No disponible | Tencent Hy License 1.0 | Hugging Face |

No hay datos comparativos de MMLU, HumanEval, GSM8K u otros benchmarks frente a modelos de terceros.

## Limitaciones y advertencias

- Licencia Tencent Hy License, Version 1.0: es una licencia "other" que puede imponer restricciones adicionales al uso comercial; es obligatorio revisar `LICENSE` y `NOTICE` antes de desplegar en produccion.
- La cuantizacion introduce una divergencia medible frente al BF16: 0,0348 nats de KL media y p95 de 0,1199 en el runtime optimizado, y 0,0461 nats en FP32 offline, con aproximadamente 4% de desacuerdo top-1. En tareas sensibles a la precision exacta hay que validar.
- La model card no documenta idiomas soportados, longitud de contexto nativa ni sesgos conocidos; no se pueden dar garantias sobre estos aspectos.
- El soporte de despliegue parece vinculado a `1CatRT` (SM70); no se documentan backend alternativos, lo que limita la portabilidad a otras GPUs (A100, H100, RTX 4090) sin trabajo adicional.
- La configuracion de referencia es de 4 GPUs V100-32GB; no se detallan requisitos para configuraciones menores ni para consumo en una unica GPU.
- Las evaluaciones reportadas son de tipo smoke o de conjuntos pequenos (5 preguntas de GSM8K, 10 de coherencia, 8 de confabulacion); no sustituyen a una evaluacion de produccion propia.
- El repositorio tiene 13 descargas y 0 likes: no hay evidencia comunitaria amplia de estabilidad ni soporte; conviene considerarla una publicacion reciente (creada y actualizada el 26 de diciembre de 2026).
- No se han documentado explícitamente capacidades de tool calling, agentes o multi-step reasoning; no asumirlas sin validacion.
- Riesgo de alucinacion: la model card reporta 0/8 confabulaciones juzgadas en su prueba, pero esto no implica ausencia de alucinacion en general.
- Alcance de los parametros sin verificar: los 155,5B proceden de la model card y no se han comprobado contra los pesos.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/philbert440/Hy4.1-flash-W4A16-AWQ
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Runtime 1CatRT: repositorio `1CatAI/1CatRT` (referenciado en la model card como `docs/HY4.1-V100.md`); no se proporciona URL directa en la informacion disponible.
- Licencia y aviso legal: archivos `LICENSE` y `NOTICE` en el repositorio de Hugging Face.
- No se encontraron papers, blogs ni demos adicionales en la informacion proporcionada.
