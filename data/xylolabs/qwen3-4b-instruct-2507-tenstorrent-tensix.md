# Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Instruct-2507-Tenstorrent-Tensix es una version cuantizada y empaquetada del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, preparada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El paquete incluye pesos en formato block-floating-point (`bfloat4_b` y `bfloat8_b`) compatibles con el stack `tt-metal`/`ttnn`/`tt-forge`, junto con el runtime `tensix-runner` necesario para cargarlos y ejecutar inferencia.

El modelo base es un transformer causal de 4.000 millones de parametros (3.600 millones sin embeddings), 36 capas y atencion con GQA (32 cabezas de consulta, 8 de clave/valor), con una ventana de contexto nativa de 262.144 tokens. Esta orientado a modo no-thinking: no genera bloques de razonamiento con etiquetas think, lo que simplifica el despliegue en produccion y reduce la latencia de salida.

Su relevancia radica en que demuestra la viabilidad de ejecutar un LLM de 4B en hardware no-GPU de Tenstorrent con cuantizacion de bloque agresiva (4 bits en atencion y MLP), manteniendo una fidelidad numerica alta: con `bfloat8_b` la divergencia KL media es de 0,00092 sobre 16.272 posiciones en ingles y coreano, y con `bfloat4_b` sube a 0,04267. El repo ocupa 7,5 GB e incluye dos carpetas empaquetadas de 3,612 GB y 5,428 GB respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con GQA, 36 capas |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | `bfloat4_b` (atencion y MLP) y `bfloat8_b` (atencion y MLP); resto en BF16; block-floating-point empaquetado |
| Idiomas soportados | No disponible de forma explicita; la evaluacion KL cubre ingles y coreano; el modelo base declara mejoras multilingues |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/` (desempaquetables a BF16 con `tensix_bfp.packed unpack`) |
| Cabezas de atencion | 32 Q / 8 KV (GQA) |
| Tamano del repo | 7,5 GB |
| Hardware objetivo | Tenstorrent Tensix (Blackhole p300c, Wormhole) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer causal decoder-only de 36 capas con atencion agrupada por consultas (GQA), 32 cabezas de consulta y 8 de clave/valor, lo que reduce el coste de memoria del KV cache frente a atencion multi-cabeza completa. El entrenamiento incluye fases de preentrenamiento y postentrenamiento, con mejoras declaradas en seguimiento de instrucciones, razonamiento logico, comprension de texto, matematicas, ciencia, codigo y uso de herramientas, ademas de cobertura de conocimiento de cola larga en multiples idiomas.

La version de Xylolabs no reentrena el modelo: aplica cuantizacion de bloque con formato block-floating-point (BFP) sobre las capas de atencion y MLP, dejando el resto en BF16, y empaqueta los pesos para el stack de Tenstorrent (`tt-metal`, `ttnn`, `tt-forge`). El proceso de cuantizacion se apoya en el repositorio `tensix-bfp-gptq`. La fidelidad se mide con divergencia KL sobre 16.272 posiciones (plantilla plana y de chat): 0,00092 para `bfloat8_b` y 0,04267 para `bfloat4_b`. En Blackhole, las capas 0, 18 y 35 alcanzan un PCC de al menos 0,999968, y la decodificacion greedy de 32 tokens coincide con Transformers en 32/32 o 31+1/32 casos. El modelo base no soporta modo thinking y no emite bloques de razonamiento con etiquetas think.

## Capacidades

- Generacion de texto en modo instruct, con alineacion mejorada para tareas subjetivas y abiertas.
- Razonamiento logico y resolucion de problemas multi-paso (ZebraLogic, AIME25, HMMT25 en los benchmarks del modelo base).
- Generacion de codigo y tareas de programacion multilingue (LiveCodeBench v6, MultiPL-E, Aider-Polyglot).
- Matematicas y ciencia a nivel de competicion y graduado (GPQA, SuperGPQA).
- Comprension de contexto largo: ventana nativa de 262.144 tokens.
- Uso de herramientas y function calling, segun las mejoras declaradas del modelo base.
- Capacidades multilingues con mejoras en conocimiento de cola larga (sin lista cerrada de idiomas en la informacion disponible).
- Modo no-thinking: no genera bloques de razonamiento con etiquetas think, lo que simplifica el parseo de salidas.
- Ejecucion en aceleradores Tenstorrent Tensix mediante `tensix-runner`, con decodificacion trazada (traced decode).

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto nativo, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos de referencia largos sin truncar, y su modo no-thinking reduce la latencia de respuesta en produccion.
- Generacion de codigo en pipelines de CI/CD: el modelo base declara mejoras en uso de herramientas y codigo (MultiPL-E 76,8, LiveCodeBench v6 35,1), lo que permite integrarlo como asistente de revision o generacion de parches con function calling.
- Analisis de documentos largos en el borde: al ejecutarse en Blackhole con 73,5 W en configuracion de un chip y `bfp4-packed`, es adecuado para despliegues con restricciones termicas o de consumo donde no hay GPU disponible.
- Razonamiento estructurado y resolucion de acertijos logicos: el salto en ZebraLogic (80,2 frente a 35,2 de la version anterior) lo hace util para tareas de planificacion y validacion de restricciones.
- Asistente de matematicas y ciencia en entornos educativos: los resultados en AIME25 (47,4) y GPQA (62,0) permiten usarlo como tutor con explicaciones paso a paso, aunque sin modo thinking explicito.
- Prototipado en hardware Tenstorrent: el paquete sirve como referencia para validar el stack `ttnn`/`tt-forge` y el runtime `tensix-runner` antes de portar modelos mayores.
- Evaluacion de cuantizacion BFP: las dos carpetas (`bfp4-packed` y `bfp8-packed`) permiten comparar en el mismo hardware el compromiso entre tamano (3,612 GB frente a 5,428 GB) y fidelidad (KL 0,04267 frente a 0,00092).

## Benchmarks y rendimiento

Rendimiento del modelo base Qwen3-4B-Instruct-2507 segun la model card upstream:

| Benchmark | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 (25.02-25.05) | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2* | 15,9 | 24,8 | 9 | no disponible |

Rendimiento medido del paquete cuantizado en Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.109,28 | 102,76 | 81,80 | 113,96 | 73,5 | 0,645 |
| `bfp4-packed/` | 2 | 6.072,06 | 145,41 | 111,80 | 166,82 | 128,0 | 0,767 |
| `bfp4-packed/` | 4 | 4.371,92 | 127,84 | 112,09 | 159,79 | 204,3 | 1,279 |
| `bfp8-packed/` | 1 | 4.302,26 | 84,06 | 72,02 | 87,11 | 78,6 | 0,903 |
| `bfp8-packed/` | 2 | 6.604,26 | 124,29 | 106,53 | 135,38 | 138,6 | 1,024 |
| `bfp8-packed/` | 4 | 7.877,70 | 132,95 | 114,50 | 144,26 | 218,8 | 1,517 |

Fidelidad numerica: KL media de 0,04267 (`bfloat4_b`) y 0,00092 (`bfloat8_b`) sobre 16.272 posiciones; PCC de al menos 0,999968 en las capas 0, 18 y 35; coincidencia greedy-32 con Transformers en 32/32 o 31+1/32.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo se ejecuta sobre memoria y SRAM de los chips Tenstorrent Tensix. El peso empaquetado ocupa 3,612 GB en `bfp4-packed` y 5,428 GB en `bfp8-packed`.
- GPU recomendadas: no es un modelo para GPU NVIDIA/AMD; el runtime objetivo es `tensix-runner` sobre Tenstorrent Blackhole (p300c, 180 W TDP) o Wormhole. No hay datos de ejecucion en GPU en la informacion disponible.
- Cabe en GPU de consumo: no disponible; el paquete esta empaquetado para Tensix y requiere desempaquetar a BF16 para otro runtime, lo que elevaria el peso a aproximadamente 8 GB en BF16.
- Opciones de despliegue: `tensix-runner` (version mayor o igual a ce67aea), con soporte de `tt-metal`, `ttnn` y `tt-forge`; desempaquetado a BF16 con `tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en Blackhole p300c con un chip y `bfp4-packed`, 102,76 tok/s en tg128 (d0), 81,80 tok/s a 4.096 tokens de contexto y 113,96 tok/s en regimen estable, con 0,645 J/tok y 73,5 W. Con dos chips sube a 145,41 tok/s en tg128 y 166,82 tok/s en estable. Con cuatro chips el throughput baja respecto a dos en `bfp4-packed` (127,84 tok/s en tg128).
- Prefill: pp512 de 3.109,28 tok/s (1 chip, `bfp4`) a 7.877,70 tok/s (4 chips, `bfp8`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 4,0B | 262.144 | Apache 2.0 | Hugging Face | Version BF16 original; referencia de calidad |
| Este paquete (Xylolabs) | 4,0B | 262.144 | Apache 2.0 | Hugging Face | Cuantizado BFP para Tensix; 3,612 GB (`bfp4`) o 5,428 GB (`bfp8`) |
| Qwen3-30B-A3B Non-Thinking | 30B totales, ~3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face | Mejor en Aider-Polyglot (24,4) e IFEval (83,7); peor en GPQA (54,8) y ZebraLogic (33,2) |
| GPT-4.1-nano-2025-04-14 | no disponible | no disponible | Propietaria | API | Peor en casi todos los benchmarks mostrados; sin pesos abiertos |

Frente al modelo base, el paquete de Xylolabs sacrifica fidelidad numerica a cambio de reduccion de tamano (3,612 GB frente a aproximadamente 8 GB en BF16) y ejecucion en hardware Tensix. Frente a Qwen3-30B-A3B, el 4B-Instruct-2507 gana en conocimiento (MMLU-Pro 69,6 frente a 69,1), razonamiento (ZebraLogic 80,2 frente a 33,2) y GPQA (62,0 frente a 54,8), pero pierde en Aider-Polyglot (12,9 frente a 24,4) e IFEval (83,4 frente a 83,7).

## Limitaciones y advertencias

- El modelo no soporta modo thinking: no genera bloques de razonamiento con etiquetas think, por lo que tareas que se beneficien de cadena de pensamiento explicita pueden requerir prompting adicional.
- La cuantizacion `bfloat4_b` introduce una divergencia KL de 0,04267, notablemente superior a la de `bfloat8_b` (0,00092); para aplicaciones sensibles a la fidelidad conviene usar `bfp8-packed`.
- El paquete esta atado al stack de Tenstorrent (`ttnn 0.83.0`, `tensix-runner` mayor o igual a ce67aea); no es portable a otros runtimes sin desempaquetar a BF16.
- Los resultados de rendimiento se midieron en Blackhole p300c con configuracion concreta (batch 1, MTP off, decodificacion trazada); otros chips o versiones de software pueden variar.
- El escalado a cuatro chips en `bfp4-packed` reduce el throughput en tg128 respecto a dos chips (127,84 frente a 145,41 tok/s) y empeora la eficiencia energetica (1,279 frente a 0,767 J/tok).
- La evaluacion de fidelidad KL cubre solo ingles y coreano; no hay datos de fidelidad en otros idiomas.
- No se dispone de lista cerrada de idiomas soportados ni de evaluaciones de sesgo en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion especificas para este paquete; aplican las limitaciones generales de un modelo de 4B.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El numero de descargas (52) y likes (0) indica una adopcion muy baja; no hay evidencia de uso en produccion a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
