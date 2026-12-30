# Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Instruct-2507-Tenstorrent-Tensix es una version cuantizada y empaquetada del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole) mediante el stack tt-metal/ttnn y el runtime tensix-runner. El modelo original es un transformer causal de 4.000 millones de parametros (3.600 millones sin embeddings) con 36 capas, atencion GQA (32 cabezas de consulta, 8 de clave-valor) y una ventana de contexto nativa de 262.144 tokens.

La contribucion de este repositorio no es el modelo base sino el formato de pesos: los bloques de atencion y MLP se almacenan en block floating point `bfloat4_b` (carpeta `bfp4-packed/`, 3,612 GB) o `bfloat8_b` (carpeta `bfp8-packed/`, 5,428 GB), mientras el resto de tensores permanece en BF16. Se trata de una cuantizacion GPTQ especifica para el formato BFP de Tensix, con metricas de divergencia KL publicadas frente al modelo original.

Es relevante porque permite ejecutar un modelo de 4B con contexto de 256K sobre hardware Tenstorrent de bajo consumo (180 W TDP en Blackhole p300c), con cifras medidas de throughput y eficiencia energetica, algo poco habitual en el ecosistema open source, dominado por CUDA. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con GQA; 36 capas; 32 cabezas Q y 8 KV |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Block floating point `bfloat4_b` (atencion y MLP) y `bfloat8_b` (atencion y MLP); resto en BF16; GPTQ |
| Idiomas soportados | no disponibles (la model card del base menciona mejoras en cobertura multilingue de cola larga, sin listado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/` (formato Tensix BFP, no GGUF ni safetensors estandar) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 36 capas con atencion por grupos de consulta (GQA) y 262.144 tokens de contexto nativo. Es la version "non-thinking" de la familia Qwen3-4B: no genera bloques de razonamiento con etiquetas think y no requiere el flag `enable_thinking=False`. Segun la model card del base, se entreno en dos fases (pretraining y post-training) con mejoras declaradas en instruction following, razonamiento logico, matematicas, ciencia, codigo, uso de herramientas y comprension de contexto largo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

La capa especifica de este repositorio es la cuantizacion: Xylolabs aplica GPTQ para producir pesos en block floating point `bfloat4_b` y `bfloat8_b` en las capas de atencion y MLP, dejando el resto en BF16. El empaquetado se descomprime a BF16 con `tensix_bfp.packed unpack` y se ejecuta con tensix-runner sobre kernels Tensix (tt-metal/ttnn). La divergencia medida frente al modelo original es de KL media 0,04267 para BFP4 y 0,00092 para BFP8, calculada sobre 16.272 posiciones en ingles y coreano (plantilla plana y de chat).

## Capacidades

- Generacion de texto en modo instruct, sin modo thinking (no emite etiquetas think).
- Razonamiento logico, matematicas y ciencia, con mejoras declaradas frente a Qwen3-4B no-thinking en MMLU-Pro, GPQA, AIME25 y HMMT25.
- Generacion y comprension de codigo.
- Uso de herramientas (tool calling / function calling) segun la model card del base.
- Comprension de contexto largo de hasta 262.144 tokens.
- Capacidades multilingues con mejoras en conocimiento de cola larga (sin listado de idiomas en la informacion disponible).
- Ejecucion sobre hardware Tenstorrent Tensix (Blackhole p300c) con decodificacion trazada y soporte de MTP desactivado por defecto.
- Integracion con el runtime tensix-runner (v0.4.0 o superior) y el proyecto oTensix bajo el nombre corto `qwen3-instruct:4b`.

## Casos de uso

- Analisis de documentos extensos: con 262.144 tokens de contexto nativo, el modelo puede procesar contratos, informes o bases de codigo completas en una sola pasada sin troceado, algo poco comun en modelos de 4B.
- Asistente de codigo en entornos con hardware Tenstorrent: el modelo soporta tool calling y puede integrarse en flujos de autocompletado o revision de codigo sobre TT-QuietBox 2, aprovechando el throughput medido de 113,96 tok/s en modo estable con BFP4 en una sola Blackhole p300c.
- Atencion al cliente multi-turno: la ventana de 256K permite mantener historiales largos de conversacion y documentacion de producto en contexto, con respuestas alineadas a preferencias del usuario segun las mejoras declaradas del modelo base.
- Generacion aumentada por recuperacion (RAG) de gran volumen: al admitir decenas de miles de tokens de contexto recuperado, es adecuado para busqueda documental corporativa en ingles y coreano, los idiomas sobre los que se publico la KL de la cuantizacion.
- Evaluacion de cuantizacion en produccion: las dos carpetas (BFP4 y BFP8) permiten comparar en el mismo hardware el compromiso entre calidad (KL 0,00092 frente a 0,04267) y consumo (73,5 W frente a 78,6 W en una chip, 0,645 frente a 0,903 J/token).
- Despliegue en entornos de bajo consumo energetico: con 73,5 W y 0,645 J/token en BFP4 sobre una Blackhole p300c, encaja en escenarios de inferencia en el borde o en centros de datos con restricciones de potencia.
- Prototipado de agentes con razonamiento multi-paso: el modelo base declara mejoras en tool usage y tareas abiertas, y puede orquestarse desde tensix-runner o oTensix para pipelines de agentes.

## Benchmarks y rendimiento

Rendimiento del modelo base Qwen3-4B-Instruct-2507 frente a alternativas, segun la model card del base:

| Benchmark | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | no disponible |

Rendimiento medido de esta version empaquetada en Tenstorrent Blackhole p300c (180 W TDP, relojes de stock, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.109,28 | 102,76 | 81,80 | 113,96 | 73,5 | 0,645 |
| `bfp4-packed/` | 2 | 6.072,06 | 145,41 | 111,80 | 166,82 | 128,0 | 0,767 |
| `bfp4-packed/` | 4 | 4.371,92 | 127,84 | 112,09 | 159,79 | 204,3 | 1,279 |
| `bfp8-packed/` | 1 | 4.302,26 | 84,06 | 72,02 | 87,11 | 78,6 | 0,903 |
| `bfp8-packed/` | 2 | 6.604,26 | 124,29 | 106,53 | 135,38 | 138,6 | 1,024 |
| `bfp8-packed/` | 4 | 7.877,70 | 132,95 | 114,50 | 144,26 | 218,8 | 1,517 |

Fidelidad: las capas 0, 18 y 35 alcanzan PCC >= 0,999968 y la decodificacion greedy de 32 tokens coincide con Transformers (32/32 o 31+1/32).

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c; el repositorio tambien menciona Wormhole como marca de Tenstorrent). No esta pensado para GPU NVIDIA ni CPU.
- Memoria: los pesos empaquetados ocupan 3,612 GB (BFP4) y 5,428 GB (BFP8); el repositorio completo mide 7,5 GB.
- Configuraciones validadas: 1, 2 y 4 chips Blackhole p300c (TT-QuietBox 2), con 73,5 W a 218,8 W medidos segun configuracion y formato.
- Throughput medido: hasta 166,82 tok/s en modo estable con BFP4 en 2 chips; 113,96 tok/s en 1 chip; hasta 7.877,70 tok/s de prefill (pp512) con BFP8 en 4 chips.
- Despliegue: tensix-runner v0.4.0 o superior, con kernels de tensix-kernels (rama v0.4.0), ttnn 0.83.0 y tt-metal; tambien integrable en oTensix como `qwen3-instruct:4b`.
- No disponible: requisitos de VRAM en GPU, compatibilidad con vLLM, llama.cpp, Ollama o TGI, y latencias en hardware no Tenstorrent.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-Tenstorrent-Tensix (este) | 4,0B | 262.144 | Apache 2.0 | Tenstorrent Blackhole/Wormhole | Cuantizado BFP4/BFP8; KL 0,04267 / 0,00092 |
| Qwen3-4B-Instruct-2507 (base) | 4,0B | 262.144 | Apache 2.0 | GPU/CPU generico | Pesos BF16 originales; referencia de calidad |
| Qwen3-4B Non-Thinking | 4,0B | 262.144 | Apache 2.0 | GPU/CPU generico | Version previa; MMLU-Pro 58,0 frente a 69,6 |
| Qwen3-30B-A3B Non-Thinking | 30B totales (MoE) | 262.144 | Apache 2.0 | GPU | Mas grande; MMLU-Pro 69,1, GPQA 54,8 |

## Limitaciones y advertencias

- El modelo no tiene modo thinking: no genera bloques de razonamiento con etiquetas think, por lo que tareas que se beneficien de cadena de pensamiento explicita pueden requerir otro modelo de la familia.
- La cuantizacion BFP4 introduce una divergencia medible (KL media 0,04267 sobre 16.272 posiciones en ingles y coreano); para tareas sensibles a precision conviene usar BFP8 (KL 0,00092).
- Las metricas de KL solo cubren ingles y coreano; el comportamiento en otros idiomas no esta verificado en la informacion disponible.
- El formato de pesos es propietario de Tensix (block floating point empaquetado): no es cargable directamente en vLLM, llama.cpp u Ollama sin conversion previa a BF16 con `tensix_bfp.packed unpack`.
- Requiere hardware Tenstorrent y el stack tensix-runner/tensix-kernels; la primera ejecucion compila kernels y es mas lenta.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinacion y sesgos: no se publican analisis especificos en la informacion disponible; aplican los riesgos habituales de un modelo de 4B.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de cambios (`NOTICE`) y la licencia del modelo base.
- El repositorio tiene muy poca traccion (18 descargas, 0 likes) y las fechas de creacion y actualizacion son posteriores a la fecha actual, lo que sugiere metadatos no verificados; conviene validar el contenido antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de empaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Proyecto oTensix: https://github.com/XylolabsInc/oTensix
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
