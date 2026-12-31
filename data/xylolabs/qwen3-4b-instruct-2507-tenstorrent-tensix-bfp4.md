# Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo Qwen3-4B-Instruct-2507 de Alibaba, empaquetada por Xylolabs en formatos de punto flotante en bloque (BFP) especificos para aceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole). El modelo conserva la arquitectura transformer causal de 4.000 millones de parametros (3.600 millones sin embeddings) y 36 capas con atencion GQA (32 cabezas de consulta, 8 de clave/valor), pero sustituye los pesos de atencion y MLP por formatos `bfloat4_b` o `bfloat8_b`, manteniendo el resto en BF16.

Su relevancia reside en que permite ejecutar un modelo de 4B con ventana de contexto nativa de 262.144 tokens sobre hardware Tenstorrent sin GPU convencional: con el paquete BFP4 el repositorio ocupa 3,612 GB y el BFP8 5,428 GB. La cuantizacion BFP4 introduce una divergencia media de KL de 0,04267 frente al modelo original, mientras que BFP8 la reduce a 0,00092, ambas medidas sobre 16.272 posiciones en ingles y coreano.

El modelo base es Qwen3-4B-Instruct-2507, la version "non-thinking" de Qwen3-4B, sin modo de razonamiento explicito (no emite etiquetas think). Esta pensada para generacion de texto, codigo, matematicas y uso de herramientas, con soporte multilingue y de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con atencion GQA; variant V1 |
| Parametros totales | 4.000 millones (3.600 millones sin embeddings, segun el modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (atencion y MLP) y `bfloat8_b`; resto de pesos en BF16 |
| Idiomas soportados | no disponible (la model card solo menciona evaluacion en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; desempaquetado a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-4B-Instruct-2507 original. La arquitectura subyacente es un transformer causal de 36 capas con 32 cabezas de consulta y 8 de clave/valor (GQA), 4.000 millones de parametros totales (3.600 millones excluyendo embeddings) y una ventana de contexto nativa de 262.144 tokens. El modelo base se entreno en dos fases (preentrenamiento y postentrenamiento), aunque Xylolabs no detalla el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO.

La innovacion de esta publicacion es el empaquetado especifico para Tenstorrent: las capas de atencion y MLP se convierten a formatos de punto flotante en bloque (`bfloat4_b` para BFP4, `bfloat8_b` para BFP8) mediante la herramienta `tensix-bfp-gptq`, mientras el resto de pesos permanece en BF16. El paquete BFP4 reduce el tamano a 3,612 GB frente a los 5,428 GB del BFP8. La fidelidad se mide con divergencia KL sobre 16.272 posiciones en ingles y coreano: 0,04267 para BFP4 y 0,00092 para BFP8. La model card reporta ademas que las capas 0, 18 y 35 alcanzan una PCC (correlacion de Pearson) mayor o igual a 0,999968, y que la decodificacion greedy de 32 tokens coincide con Transformers en 32/32 o 31+1/32 casos.

## Capacidades

- Generacion de texto con seguimiento de instrucciones, razonamiento logico, comprension de texto, matematicas, ciencia y programacion (mejoras respecto al Qwen3-4B original segun el autor del modelo base).
- Soporte de uso de herramientas (tool calling) y function calling.
- Capacidad de razonamiento en multiples pasos y generacion de codigo; el modelo base destaca en tareas agenticas.
- Multilingue, segun la model card del modelo base ("mejoras sustanciales en cobertura de conocimiento de cola larga en multiples idiomas"); la cuantizacion se valida solo en ingles y coreano.
- Comprension de contexto largo de hasta 262.144 tokens.
- Sin modo de razonamiento explicito: el modelo no genera etiquetas think y no requiere desactivar el modo thinking.

## Casos de uso

- Atencion al cliente automatizada de larga duracion: el modelo puede mantener conversaciones multi-turno con trav�s de su ventana de 262.144 tokens, por lo que puede cargar historicos extensos o bases de conocimiento de referencia sin truncar el contexto.
- Generacion de codigo en produccion sobre hardware Tenstorrent: soporta tool calling y puede integrarse en pipelines de CI/CD ejecutando el modelo en placas Blackhole o Wormhole con `tensix-runner`, evitando la dependencia de GPUs NVIDIA.
- Procesamiento de documentos extensos: analisis, extraccion y resumen de contratos, informes tecnicos o libros completos que superan la ventana tipica de 8K-32K tokens, aprovechando el contexto de 262.144 tokens.
- Asistentes agenticos de multiples pasos: dado su soporte de function calling y razonamiento encadenado, puede orquestar llamadas a herramientas y APIs en tareas medioambientales.
- Inferencia en entornos con bajo TDP: en Blackhole p300c (180 W TDP) el paquete BFP4 con 1 chip alcanza 102,76 tokens/s en generacion y 0,645 J/token, adecuado para despliegues edge o embebidos con restricciones energeticas.
- Evaluacion y prototipado en plataforma Tenstorrent: sirve como punto de entrada para equipos que quieran validar modelos de 4B en la pila `tt-metal`/`ttnn` con metricas de PCC y KL antes de comprometer un despliegue mayor.
- Educacion e investigacion sobre cuantizacion BFP: el par BFP4/BFP8 con metricas KL documentadas permite estudiar el compromiso entre tamano de repositorio (3,612 GB frente a 5,428 GB) y fidelidad numerica.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo base Qwen3-4B-Instruct-2507 y se comparan con otros modelos:

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | no disponible |

Rendimiento del modelo cuantizado en Tenstorrent Blackhole p300c (180 W TDP, reloj de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tokens/s) | tg128 d0 (tokens/s) | d4096 (tokens/s) | Steady (tokens/s) | Potencia (W) | J/token |
|---|---|---|---|---|---|---|---|
| `bfp4-packed/` | 1 | 3.109,28 | 102,76 | 81,80 | 113,96 | 73,5 | 0,645 |
| `bfp4-packed/` | 2 | 6.072,06 | 145,41 | 111,80 | 166,82 | 128,0 | 0,767 |
| `bfp4-packed/` | 4 | 4.371,92 | 127,84 | 112,09 | 159,79 | 204,3 | 1,279 |
| `bfp8-packed/` | 1 | 4.302,26 | 84,06 | 72,02 | 87,11 | 78,6 | 0,903 |
| `bfp8-packed/` | 2 | 6.604,26 | 124,29 | 106,53 | 135,38 | 138,6 | 1,024 |
| `bfp8-packed/` | 4 | 7.877,70 | 132,95 | 114,50 | 144,26 | 218,8 | 1,517 |

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole `p300c`, TT-QuietBox 2; se mencionan tambien Wormhole). No esta disenado para ejecutarse en GPU NVIDIA o AMD en su formato empaquetado.
- Huella de almacenamiento: 3,612 GB (BFP4) o 5,428 GB (BFP8) para los pesos empaquetados; el repositorio completo ocupa 7,5 GB.
- Inferencia escalable a 1, 2 o 4 chips: en BFP4 el mejor throughput de generacion observado es con 2 chips (166,82 tokens/s en steady; 145,41 tg128 d0), mientras que en BFP8 mejora al escalar a 4 chips (144,26 tokens/s steady).
- Eficiencia energetica: el mejor caso es BFP4 con 1 chip (73,5 W, 0,645 J/token). Con 4 chips el consumo sube a 204,3 W en BFP4 y 218,8 W en BFP8.
- Despliegue: `tensix-runner` v0.4.0 o superior, `tensix-kernels` (rama v0.4.0), `tensix-bfp-gptq` para desempaquetar a BF16, y `oTensix` (nombre corto `qwen3-instruct:4b`). La primera ejecucion compila los kernels y tarda mas.
- Compatibilidad con consumer GPU: no disponible; la model card no documenta ejecucion en GPU convencional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-Instruct-2507 Tensix BFP4 (este) | 4,0B (3,6B sin embeddings) | 262.144 | BFP4/BFP8 para Tenstorrent | Apache 2.0 | Hugging Face, 15 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (original) | 4,0B (3,6B sin embeddings) | 262.144 | BF16 | Apache 2.0 | Hugging Face, modelo oficial de Qwen |
| Qwen3-30B-A3B Non-Thinking | 30B (MoE, activos no disponibles) | no disponible | no disponible | no disponible | Qwen |
| GPT-4.1-nano-2025-04-14 | no disponible | no disponible | propietario | propietario | API OpenAI |

En conocimiento y razonamiento, el modelo base supera a GPT-4.1-nano en MMLU-Pro (69,6 frente a 62,8), GPQA (62,0 frente a 50,3) y AIME25 (47,4 frente a 22,7), y se acerca al Qwen3-30B-A3B en MMLU-Pro (69,1). La version empaquetada por Xylolabs anade la ventaja de ejecucion en hardware Tenstorrent, a cambio de la perdida de fidelidad cuantificada por KL.

## Limitaciones y advertencias

- Cuantizacion BFP4 con divergencia KL media de 0,04267: puede degradar tareas sensibles a precision numerica; la variante BFP8 (KL 0,00092) es mas fiel a costa de mayor tamano (5,428 GB frente a 3,612 GB).
- Evaluacion de fidelidad limitada a 16.272 posiciones en ingles y coreano; no hay datos publicados por idioma ni en tareas de codigo o matematicas tras la cuantizacion.
- Riesgo de alucinacion inherente a un modelo de 4.000 millones de parametros: en MMLU-Pro el modelo base obtiene 69,6 y en SuperGPQA 42,8, por debajo de modelos mayores.
- El modelo base no dispone de modo de razonamiento explicito (no emite etiquetas think); tareas que requieran cadenas de pensamiento largas y verificables pueden verse limitadas.
- Dependencia de la pila Tenstorrent: requiere `tensix-runner`, kernels compilados y placas Blackhole/Wormhole; no se ofrece ruta de ejecucion en GPU convencional en esta publicacion.
- La licencia Apache 2.0 permite uso comercial, pero el aviso legal indica que es un proyecto comunitario independiente no afiliado ni patrocinado por Tenstorrent Inc.; las marcas "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son propiedades de sus titulares.
- Repositorio con muy poca traccion (15 descargas, 0 likes) y actualizaciones recientes (29 de diciembre de 2026): riesgo de mantenimiento bajo, conviene fijar versiones de kernels y runner.
- El paquete no incluye pesos listos para `transformers` directo: hay que desempaquetar con `tensix_bfp.packed unpack` si se quiere BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio oTensix: https://github.com/XylolabsInc/oTensix
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
