# Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix es un paquete de pesos cuantizados de Qwen3-4B-Instruct-2507, el modelo causal de 4.000 millones de parametros publicado por Qwen (Alibaba) en su variante no-thinking de julio de 2025. El repositorio no contiene un modelo nuevo, sino una conversion orientada al acelerador Tensix de Tenstorrent (Blackhole y Wormhole) mediante formatos de coma flotante por bloques `bfloat4_b` y `bfloat8_b`, distribuidos en dos carpetas empaquetadas (`bfp4-packed` y `bfp8-packed`).

La relevancia es doble: por un lado, Qwen3-4B-Instruct-2507 es un modelo de 4.000 millones de parametros con 262.144 tokens de contexto nativo y mejoras sustanciales en razonamiento, codigo y cobertura multilingue frente a la version previa; por otro, este repositorio demuestra la viabilidad de ejecutar modelos de ese tamano sobre hardware no-GPU de Tenstorrent con perdida de calidad medida (KL medio de 0,04267 en `bfloat4_b` y 0,00092 en `bfloat8_b` sobre 16.272 posiciones en ingles y coreano).

El proyecto es una iniciativa comunitaria independiente (no afiliada a Tenstorrent Inc.) con licencia Apache 2.0 heredada del modelo base, y requiere el runner especifico `tensix-runner` (v0.2.0 o superior) y la herramienta `tensix-bfp-gptq` para desempaquetar los pesos a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con GQA; 36 capas, 32 cabezas Q y 8 cabezas KV |
| Parametros totales | 4.000 millones (3.600 millones sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | `bfloat4_b` (atencion y MLP, resto BF16) y `bfloat8_b` (atencion y MLP, resto BF16); coma flotante por bloques para Tensix |
| Idiomas soportados | No disponible (la model card solo menciona evaluacion en ingles y coreano para la medicion de KL) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (carpetas `bfp4-packed/` de 3,612 GB y `bfp8-packed/` de 5,428 GB); repo total de 7,5 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer causal denso de 36 capas con atencion de consultas agrupadas (32 cabezas de query y 8 de key/value), 4.000 millones de parametros totales y 3.600 millones sin contar embeddings. Soporta de forma nativa una ventana de 262.144 tokens. Se entrena en dos fases (pretraining y post-training) y se publica como version "non-thinking" del Qwen3-4B original: no genera bloques con etiquetas think y no requiere el parametro `enable_thinking=False`.

Esta variante de Xylolabs aplica cuantizacion GPTQ con formato de coma flotante por bloques propietario de Tenstorrent: solo las matrices de atencion y MLP se almacenan en `bfloat4_b` o `bfloat8_b`, mientras el resto de tensores permanece en BF16. La perdida de fidelidad se mide como divergencia KL media sobre 16.272 posiciones en ingles y coreano (plantilla plana y de chat): 0,04267 para 4 bits y 0,00092 para 8 bits. En la evaluacion en Blackhole se reporta una correlacion de Pearson (PCC) de al menos 0,999968 en las capas 0, 18 y 35, y coincidencia de decodificacion greedy de 32 tokens con Transformers en 32/32 o 31+1/32 casos.

## Capacidades

- Generacion de texto en modo instructivo, sin modo de razonamiento explicito (no emite etiquetas think).
- Seguimiento de instrucciones, comprension de texto, razonamiento logico y matematicas.
- Generacion de codigo en multiples lenguajes (evaluado con LiveCodeBench v6, MultiPL-E y Aider-Polyglot).
- Uso de herramientas y llamadas a funciones (tool calling), declarado como capacidad reforzada en la version 2507.
- Comprension de contexto largo de hasta 262.144 tokens.
- Cobertura multilingue amplia, con mejoras en conocimiento de cola larga en varios idiomas.
- Alineacion con preferencias del usuario en tareas subjetivas y abiertas.
- Ejecucion en aceleradores Tenstorrent Tensix mediante `ttnn` 0.83.0 o superior, con decodificacion trazada y sin MTP (multi-token prediction).

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto puede mantener conversaciones multi-turno e incorporar documentacion extensa del producto sin truncados, y su alineacion mejorada reduce respuestas genericas.
- Asistencia de codigo en editor: el modelo obtiene 35,1 en LiveCodeBench v6 y 76,8 en MultiPL-E, por lo que sirve para autocompletado, refactorizacion y explicacion de codigo dentro de un IDE local.
- Agente con llamadas a funciones: el soporte de tool calling permite orquestar APIs en flujos de varios pasos (consulta de datos, escritura en sistemas externos, resumen posterior) con baja huella de memoria al ejecutarse cuantizado a 4 bits.
- Despliegue en hardware tenstorrent en entornos de borde: el paquete `bfp4-packed` ocupa 3,612 GB y alcanza 113,96 tokens/s sostenidos en una sola chip Blackhole con 73,5 W, lo que permite inferencia local en appliance sin GPU.
- Procesamiento de documentos largos: resumen, extraccion de entidades y preguntas sobre contratos, expedientes o manuales que superan los 100.000 tokens gracias a la ventana nativa de 262.144.
- Analisis y generacion de codigo en pipelines de CI/CD: integrado mediante `tensix-runner` en servidores con tarjetas Tenstorrent, generacion de tests, revisión de parches o descripciones de cambios automaticas.
- Asistente interno de conocimiento tecnico y cientifico: con 84,2 en MMLU-Redux y 62,0 en GPQA, resulta adecuado para busquedas guiadas sobre documentacion tecnica en ingles y coreano, los idiomas verificados en la evaluacion de cuantizacion.

## Benchmarks y rendimiento

Resultados de calidad del modelo base Qwen3-4B-Instruct-2507 (no son mediciones de la version cuantizada):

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

Mediciones en Tenstorrent Blackhole p300c (180 W TDP, frecuencias de fabrica, batch 1, `ttnn` 0.83.0):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Sostenido | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.109,28 | 102,76 | 81,80 | 113,96 | 73,5 | 0,645 |
| `bfp4-packed/` | 2 | 6.072,06 | 145,41 | 111,80 | 166,82 | 128,0 | 0,767 |
| `bfp4-packed/` | 4 | 4.371,92 | 127,84 | 112,09 | 159,79 | 204,3 | 1,279 |
| `bfp8-packed/` | 1 | 4.302,26 | 84,06 | 72,02 | 87,11 | 78,6 | 0,903 |
| `bfp8-packed/` | 2 | 6.604,26 | 124,29 | 106,53 | 135,38 | 138,6 | 1,024 |
| `bfp8-packed/` | 4 | 7.877,70 | 132,95 | 114,50 | 144,26 | 218,8 | 1,517 |

## Requisitos de hardware

- VRAM/DRAM: el paquete `bfp4-packed` ocupa 3,612 GB en disco y el `bfp8-packed` 5,428 GB; en ejecucion se necesita ademas memoria de trabajo para KV cache, que crece con los 262.144 tokens de contexto.
- Hardware objetivo: aceleradores Tenstorrent Blackhole p300c, con configuraciones validadas de 1, 2 y 4 chips; TT-QuietBox 2 como sistema de referencia.
- Consumo medido: 73,5 W en una chip con `bfp4-packed` y 218,8 W en cuatro chips con `bfp8-packed`.
- No cabe en GPU de consumo: los pesos estan en formato de coma flotante por bloques de Tensix, no en gguf ni safetensors estandar, por lo que no se ejecutan directamente en RTX 4090 ni en tarjetas NVIDIA o AMD.
- Despliegue: `tensix-runner` v0.2.0 o superior, con `ttnn` 0.83.0; para desempaquetar a BF16 se usa `tensix_bfp.packed unpack` de `tensix-bfp-gptq`.
- Throughput: hasta 166,82 tokens/s sostenidos con dos chips en `bfp4-packed` y 7.877,70 tokens/s de prefill (pp512) con cuatro chips en `bfp8-packed`; eficiencia energetica minima de 0,645 J/token en una chip con 4 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (MMLU-Pro) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Qwen3-4B-Instruct-2507 (BF16) | 4,0B | 262.144 | 69,6 | Apache 2.0 | HF, vLLM, llama.cpp, Ollama |
| Este repo (`bfp8-packed`) | 4,0B | 262.144 | no reevaluado; KL 0,00092 frente al base | Apache 2.0 | Tensix (`tensix-runner`) |
| Este repo (`bfp4-packed`) | 4,0B | 262.144 | no reevaluado; KL 0,04267 frente al base | Apache 2.0 | Tensix (`tensix-runner`) |
| Qwen3-4B Non-Thinking | 4,0B | 262.144 | 58,0 | Apache 2.0 | HF |
| GPT-4.1-nano | no disponible | no disponible | 62,8 | propietaria | API |

## Limitaciones y advertencias

- El modelo base es exclusivamente non-thinking: no produce razonamiento explicito y no debe esperarse el comportamiento de la version con thinking de Qwen3.
- La cuantizacion `bfloat4_b` introduce una divergencia KL de 0,04267, considerablemente mayor que la de 8 bits; en tareas sensibles a precision conviene usar `bfp8-packed`.
- Los formatos de peso son propietarios de Tenstorrent: no son compatibles con llama.cpp, vLLM, TGI, Ollama ni safetensors estandar sin desempaquetar a BF16.
- Software experimental: las mediciones proceden de compilaciones concretas de `tensix-runner` y `ttnn` entre el 14 y el 18 de diciembre de 2026, y el rendimiento puede variar entre versiones.
- No hay benchmark de calidad extremo a extremo publicado para la version cuantizada; solo KL y PCC de capas.
- El soporte multilingue no esta documentado de forma explicita en el repo; la evaluacion de KL solo cubre ingles y coreano.
- El repositorio tiene un uso muy reducido (27 descargas, 0 likes) y no cuenta con aval oficial de Tenstorrent Inc., cuyas marcas se mencionan solo como referencia.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto declara cambios en el archivo NOTICE respecto al modelo base; conviene revisar obligaciones de atribucion.
- Riesgo de alucinacion inherente a un modelo de 4.000 millones de parametros en tareas de conocimiento factual y calculo complejo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper de referencia (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
- Chat de Qwen: https://chat.qwen.ai
