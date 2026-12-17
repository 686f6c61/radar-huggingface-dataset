# Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Thinking-2507-Tenstorrent-Tensix es una version cuantizada del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole). El modelo original es un transformer causal de 4.000 millones de parametros (3.600 millones sin embeddings) con 36 capas, atencion GQA (32 cabezas de consulta, 8 de clave/valor) y una ventana de contexto nativa de 262.144 tokens, especializado exclusivamente en modo de razonamiento ("thinking mode").

La relevancia de esta ficha radica en que demuestra la viabilidad de desplegar modelos de razonamiento de 4B en hardware no-GPU mediante cuantizacion en formato block-floating-point (bfloat4_b y bfloat8_b) empaquetado en tiles Tensix. El repositorio ofrece dos variantes: `bfp4-packed/` (3,612 GB empaquetados, KL medio de 0,04599 frente a BF16) y `bfp8-packed/` (5,428 GB, KL medio de 0,00087), lo que permite elegir entre maxima compresion y maxima fidelidad numerica.

El modelo conserva la licencia Apache 2.0 del modelo base y se distribuye en formato safetensors con tiles Tensix, requiriendo el runtime `tensix-runner` o las herramientas de `tensix-bfp-gptq` para su carga y desempaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), GQA (32 cabezas Q / 8 KV), 36 capas |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | bfloat4_b y bfloat8_b (block-floating-point en tiles Tensix); resto de tensores en BF16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre 16.256 posiciones en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal decoder-only con 36 capas y atencion con query grouping (GQA) de 32 cabezas de consulta y 8 de clave/valor, lo que reduce el coste de memoria KV en contextos largos de hasta 262.144 tokens. Qwen indica que el modelo ha pasado por fases de preentrenamiento y post-entrenamiento, con mejoras especificas en razonamiento logico, matematicas, ciencia, codigo y comprension de contexto largo respecto a la version anterior Qwen3-4B Thinking. Esta variante 2507 incrementa la longitud de razonamiento y esta disenada para tareas de alta complejidad; solo soporta modo thinking (no requiere `enable_thinking=True` y la plantilla de chat incluye por defecto la etiqueta think de apertura).

La adaptacion de Xylolabs cuantiza las capas de atencion y MLP a formatos block-floating-point propietarios de Tensix (`bfloat4_b` y `bfloat8_b`), manteniendo el resto de tensores en BF16 y almacenando todo como tiles Tensix empaquetados. La fidelidad numerica se mide con divergencia KL frente a BF16 sobre 16.256 posiciones en ingles y coreano (plantilla plana y de chat): 0,04599 para bfp4 y 0,00087 para bfp8. En Blackhole p300c con `bfp8-packed/`, las capas 0, 18 y 35 alcanzan PCC >= 0,999946 y la decodificacion greedy coincide con Transformers en 31/32 casos mas 1 empate (0 discrepancias).

## Capacidades

- Generacion de texto con razonamiento profundo en modo thinking obligatorio (etiquetas think gestionadas por la plantilla de chat).
- Razonamiento logico, matematico y cientifico de nivel avanzado (AIME25, HMMT25, GPQA, SuperGPQA).
- Generacion y resolucion de codigo (LiveCodeBench v6, CFEval, OJBench).
- Comprension de contexto largo: hasta 262.144 tokens nativos, con mejoras especificas en la version 2507.
- Instrucciones y alineacion con preferencias humanas (IFEval, Arena-Hard v2, WritingBench).
- Capacidades de agente y uso de herramientas segun la model card del modelo base (seccion Agent parcialmente truncada en la informacion disponible).
- Capacidades multilingues: no disponible en detalle; la evaluacion KL cubre ingles y coreano.
- No soporta modo no-thinking: el modelo solo funciona en modo razonamiento.

## Casos de uso

- Razonamiento matematico asistido: el modelo obtiene 81,3 en AIME25 y 55,5 en HMMT25, por lo que es adecuado para resolver problemas de competicion y verificar derivaciones paso a paso en entornos educativos o de investigacion.
- Generacion de codigo en pipelines de CI/CD: con LiveCodeBench v6 de 55,2 puede integrarse en revisiones automaticas de codigo, generacion de tests o correccion de errores, siempre que el entorno de ejecucion sea Tenstorrent Blackhole con `tensix-runner`.
- Analisis de documentos largos: la ventana de 262.144 tokens permite procesar contratos, informes tecnicos o bases de codigo completas en una sola pasada sin fragmentacion agresiva.
- Despliegue en hardware Tenstorrent de bajo consumo: con 71 W medidos y 0,853 J/token en Blackhole p300c, es adecuado para inferencia en el borde o en servidores con restricciones energeticas donde no hay GPU.
- Agentes de razonamiento multi-paso: las capacidades de agente del modelo base y el modo thinking lo hacen util para planificacion de tareas y uso de herramientas en entornos controlados.
- Evaluacion comparativa de cuantizacion: las dos variantes (bfp4 y bfp8) con metricas KL publicadas permiten estudiar el compromiso entre compresion (3,612 GB frente a 5,428 GB) y fidelidad numerica en hardware Tensix.
- Prototipado de inferencia en Blackhole/Wormhole: util para desarrolladores que quieran validar modelos de razonamiento en la pila `tt-metal`/`ttnn` antes de pasar a produccion.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Thinking-2507 frente a Qwen3-4B Thinking y Qwen3-30B-A3B Thinking (datos de la model card del modelo base):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 (25.02-25.05) | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |

Rendimiento de la variante cuantizada en Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`, `tensix-runner ce67aea`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 1 | 4.269,58 | 78,79 | 69,69 | 83,33 | 71,0 | 0,853 |

Fidelidad numerica frente a BF16: KL medio de 0,04599 para `bfp4-packed/` y 0,00087 para `bfp8-packed/` sobre 16.256 posiciones en ingles y coreano.

## Requisitos de hardware

- VRAM equivalente en Tensix: el repositorio ocupa 7,5 GB en total; `bfp4-packed/` pesa 3,612 GB y `bfp8-packed/` 5,428 GB empaquetados.
- Hardware objetivo: chips Tenstorrent Blackhole (probado en p300c de 180 W TDP) y, segun las etiquetas, tambien Wormhole; no esta pensado para GPU convencional.
- Cabe en una sola chip Blackhole p300c: las mediciones se realizaron con 1 chip.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) para carga directa; `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`) para desempaquetar tiles a BF16; pila `tt-metal`/`ttnn` 0.83.0 y `tt-forge` como dependencias.
- Latencia y throughput: 4.269,58 tok/s en prefill pp512, 78,79 tok/s en generacion tg128 con distancia 0, 69,69 tok/s con distancia 4.096 y 83,33 tok/s en decodificacion sostenida; consumo de 71 W y 0,853 J/token.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual de tiles Tensix; requeriria desempaquetado a BF16 y conversion adicional para esos runtimes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware |
|---|---:|---:|---|---|
| Qwen3-4B-Thinking-2507-Tenstorrent-Tensix (este) | 4,0B | 262.144 | Apache 2.0 | Tiles Tensix bfp4/bfp8, Blackhole/Wormhole |
| Qwen3-4B-Thinking-2507 (base) | 4,0B | 262.144 | Apache 2.0 | Safetensors BF16, GPU |
| Qwen3-4B Thinking | 4,0B | no disponible en la informacion | Apache 2.0 | Safetensors BF16, GPU |
| Qwen3-30B-A3B Thinking | 30B totales (MoE) | no disponible en la informacion | Apache 2.0 | Safetensors BF16, GPU |

El modelo cuantizado iguala el rendimiento del base en tareas de razonamiento (los benchmarks de la tabla corresponden al base, no al cuantizado) y anade la ventaja de ejecutarse en hardware Tenstorrent de 180 W TDP con 71 W medidos, a cambio de una perdida de fidelidad numerica cuantificada por KL (0,00087 en bfp8 y 0,04599 en bfp4).

## Limitaciones y advertencias

- Solo modo thinking: no existe modo no-thinking; la plantilla de chat inyecta la etiqueta think de apertura y la salida puede contener solo la etiqueta de cierre.
- La longitud de razonamiento es mayor que en versiones previas, lo que incrementa el coste de tokens por respuesta en tareas simples.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo de razonamiento, puede generar cadenas de pensamiento plausibles pero incorrectas.
- Idiomas soportados no detallados; la evaluacion KL solo cubre ingles y coreano.
- Restriccion de hardware: los pesos estan en formato de tiles Tensix y no se cargan directamente en GPU; para usar en GPU hay que desempaquetar a BF16 y convertir.
- La cuantizacion bfp4 introduce una divergencia KL de 0,04599 frente a BF16, que puede ser apreciable en tareas sensibles a la precision numerica.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero las marcas registradas de Tenstorrent no pueden usarse sin permiso.
- La seccion de benchmarks de agente de la model card del base aparece truncada en la informacion proporcionada; no hay datos completos de esa categoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- README del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/blob/768f209d9ea81521153ed38c47d515654e938aea/README.md
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
