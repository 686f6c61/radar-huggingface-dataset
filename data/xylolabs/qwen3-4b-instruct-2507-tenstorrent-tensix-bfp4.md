# Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4

## Resumen

`Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4` es una cuantizacion del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, adaptada especificamente para aceleradores Tenstorrent Tensix (arquitectura Blackhole). El trabajo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y convierte los tensores de atencion y MLP a formatos de bloque flotante nativos del hardware (`bfloat4_b` y `bfloat8_b`), almacenados como tiles Tensix.

El modelo base Qwen3-4B-Instruct-2507 es un transformer causal de 4.000 millones de parametros (3.600 millones sin embeddings), 36 capas, atencion GQA con 32 cabezas Q y 8 KV, y una ventana de contexto nativa de 262.144 tokens. Esta version cuantizada mantiene la licencia Apache 2.0 del original y se distribuye en dos carpetas empaquetadas: `bfp4-packed/` (3,612 GB) y `bfp8-packed/` (5,428 GB).

La relevancia de esta ficha radica en que ofrece una via de despliegue de un LLM de 4B en hardware no-GPU (Tenstorrent Blackhole) con metricas de rendimiento y consumo energetico publicadas, algo poco habitual en el ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), atencion GQA (32 Q / 8 KV), 36 capas |
| Parametros totales | 4.000 millones (3.600 millones sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point, tiles Tensix); tensores restantes en BF16 |
| Idiomas soportados | no disponibles (el modelo base declara soporte multilingue amplio; la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 36 capas con atencion de grupo por consultas (GQA) y 262.144 tokens de contexto nativo. Qwen3-4B-Instruct-2507 corresponde a la version de julio de 2025 en modo no-thinking: no genera bloques de razonamiento con etiquetas think y no requiere el parametro `enable_thinking=False`. El entrenamiento del base incluye fases de preentrenamiento y postentrenamiento (alineamiento con preferencias), aunque la model card no detalla el numero de tokens ni la composicion exacta del dataset.

La innovacion de esta publicacion es la cuantizacion a formatos de bloque flotante propios de Tenstorrent Tensix. Los tensores de atencion y MLP se convierten a `bfloat4_b` o `bfloat8_b` y se almacenan como tiles Tensix; el resto permanece en BF16. La fidelidad se mide con divergencia KL frente a BF16 sobre 16.272 posiciones en ingles y coreano: 0,04267 para `bfp4-packed/` y 0,00092 para `bfp8-packed/`. En Blackhole p300c, las capas 0, 18 y 35 alcanzan PCC >= 0,999973 y la decodificacion greedy coincide con Transformers (32/32 en 1 chip; 31+1/32 en 2 chips con TP2).

## Capacidades

- Generacion de texto en modo instructivo no-thinking (sin bloques de razonamiento).
- Razonamiento logico, comprension de texto, matematicas y ciencia mejorados respecto a Qwen3-4B original.
- Generacion de codigo y soporte multi-lenguaje de programacion.
- Tool calling / function calling y uso de herramientas.
- Comprension de contexto largo de hasta 256K tokens.
- Capacidades multilingues amplias (el base declara mejoras en cobertura de conocimiento long-tail en varios idiomas).
- Alineamiento mejorado en tareas subjetivas y abiertas.
- No soporta vision, audio ni modo thinking.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto nativo, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos de referencia sin truncar, siempre que se ejecute en hardware Tensix compatible.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines que requieran invocar funciones o APIs externas, con la ventaja de ejecutarse en Blackhole a bajo consumo energetico (73,5 W en 1 chip para bfp4).
- Asistentes de documentacion tecnica: su ventana de contexto larga permite ingerir manuales completos y responder preguntas sobre ellos sin tecnicas de recuperacion complejas.
- Razonamiento matematico y cientifico en entornos de borde: el modelo base obtiene 47,4 en AIME25 y 62,0 en GPQA, adecuado para tutoria o resolucion de problemas en despliegues locales.
- Analisis de codigo en repositorios: con MultiPL-E de 76,8 en el base, puede emplearse para revision, explicacion y generacion de parches en proyectos de software.
- Despliegue en infraestructura Tenstorrent: caso especifico de esta version, orientado a entornos con TT-QuietBox 2 o chips Blackhole p300c donde no se dispone de GPU NVIDIA.
- Prototipado de agentes multi-paso: combinando tool calling y contexto largo para tareas de planificacion y ejecucion secuencial.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Instruct-2507 publicados en la model card original:

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |

Rendimiento de la version cuantizada en Tenstorrent Blackhole p300c (180 W TDP, batch 1, decodificacion trazada, MTP off, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.109,28 | 102,76 | 81,80 | 113,96 | 73,5 | 0,645 |
| `bfp4-packed/` | 2 | 6.072,06 | 145,41 | 111,80 | 166,82 | 128,0 | 0,767 |
| `bfp4-packed/` | 4 | 4.371,92 | 127,84 | 112,09 | 159,79 | 204,3 | 1,279 |
| `bfp8-packed/` | 1 | 4.302,26 | 84,06 | 72,02 | 87,11 | 78,6 | 0,903 |

## Requisitos de hardware

- Hardware objetivo: chips Tenstorrent Blackhole p300c (TT-QuietBox 2); no esta pensado para GPU NVIDIA/AMD en su formato empaquetado.
- Tamano en disco: 3,612 GB para `bfp4-packed/`; 5,428 GB para `bfp8-packed/`.
- VRAM estimada en GPU: no disponible; para usar en GPU seria necesario desempaquetar a BF16 con `tensix_bfp.packed unpack`, lo que implicaria aproximadamente 8 GB en BF16 (no confirmado en la documentacion).
- Configuracion multi-chip: escalado probado con 1, 2 y 4 chips; el mejor throughput sostenido se obtiene con 2 chips en bfp4 (166,82 tok/s).
- Opciones de despliegue: `tensix-runner` (repositorio de Xylolabs) para carga directa; `tensix-bfp-gptq` para desempaquetar tiles a BF16.
- Eficiencia energetica: 0,645 J/tok en 1 chip bfp4, el valor mas bajo de la tabla.
- Latencia y throughput: ver tabla de benchmarks; la prefill (pp512) alcanza 6.072 tok/s con 2 chips en bfp4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (original) | 4,0B | 262.144 | Apache 2.0 | GPU / CPU | BF16, referencia de calidad |
| Esta version (Tenstorrent Tensix BFP4) | 4,0B | 262.144 | Apache 2.0 | Tenstorrent Blackhole | Cuantizado bfp4/bfp8, KL 0,04267 / 0,00092 |
| GPT-4.1-nano-2025-04-14 | no disponible | no disponible | propietaria | nube | Comparable en MMLU-Pro (62,8 vs 69,6) |
| Qwen3-30B-A3B Non-Thinking | 30B (MoE) | no disponible | Apache 2.0 | GPU | Mayor calidad en algunas tareas, mucho mayor tamano |

## Limitaciones y advertencias

- El modelo es exclusivo para hardware Tenstorrent Tensix; no se puede cargar directamente en GPU sin desempaquetar a BF16.
- La cuantizacion bfp4 introduce una divergencia KL de 0,04267 frente a BF16, mayor que bfp8 (0,00092); para tareas sensibles a precision conviene usar bfp8.
- No soporta modo thinking: no genera bloques de razonamiento con etiquetas think.
- Riesgo de alucinacion inherente a modelos de 4B; no se han publicado evaluaciones especificas de la version cuantizada en tareas de fidelidad factual.
- La evaluacion KL se limita a ingles y coreano; el comportamiento en otros idiomas no esta verificado.
- Proyecto comunitario independiente: no hay soporte oficial de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de la licencia del modelo base.
- El rendimiento medido depende de versiones concretas de ttnn (0.83.0) y tensix-runner; cambios de version pueden alterar los resultados.
- Con 4 chips el throughput sostenido baja respecto a 2 chips en bfp4 (159,79 vs 166,82 tok/s), lo que sugiere ineficiencias de escalado en esa configuracion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai
