# Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4

## Resumen

Qwen3-4B-Instruct-2507-Tensix-BFP4 es una cuantizacion en bloque (block-floating-point) de Qwen/Qwen3-4B-Instruct-2507 empaquetada en los formatos `bfloat4_b` y `bfloat8_b` para aceleradores Tenstorrent Tensix (arquitectura Blackhole). La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent, y distribuye dos carpetas: `bfp4-packed` (pesos de atencion y MLP en 4 bits empaquetados, resto en BF16, 3,612 GB) y `bfp8-packed` (mismos tensores en 8 bits, resto BF16, 5,428 GB).

El modelo base es un transformer causal de 4,0B parametros (3,6B no-embedding), 36 capas, atencion GQA de 32 cabezas Q y 8 KV, con 262.144 tokens de contexto nativo y modo no-thinking. La cuantizacion se genero con GPTQ en aritmetica de bloque orientada al formato de las unidades Tensix, y la ejecucion se realiza con `tensix-runner`, no con PyTorch/Transformers sobre GPU convencional.

Su relevancia es de nicho pero clara: permite ejecutar un 4B de contexto largo y capacidad fuerte de razonamiento y codigo sobre hardware Tenstorrent Blackhole (TT-QuietBox 2), con tasa de transferencia reportada de hasta 166,82 tokens/s en decoding sostenido con dos chips y 0,645 J/token en configuracion de un chip, lo que supone una alternativa de baja potencia frente a GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (36 capas, GQA 32 Q / 8 KV) |
| Parametros totales | 4,0B (3,6B no-embedding, segun el modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Block-floating-point Tensix: `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8), con resto de tensores en BF16 |
| Idiomas soportados | no disponible (la cuantizacion solo se evalua con tokens en ingles y coreano) |
| Licencia | Apache 2.0 (hereda la del modelo base; cambios en NOTICE) |
| Formato de pesos | safetensors empaquetados (packed); desembalaje a BF16 con `tensix_bfp.packed unpack` |
| Tamano del repositorio | 7,5 GB |
| Formatos disponibles | `bfp4-packed` (3,612 GB empaquetado, KL medio 0,04267); `bfp8-packed` (5,428 GB empaquetado, KL medio 0,00092) |
| Hardware objetivo | Tenstorrent Tensix (Blackhole, p. ej. TT-QuietBox 2); no destinado a GPU consumer |
| Runtime | `tensix-runner` v0.2.0 o superior |
| Libreria declarada | transformers (tags), ejecucion real con tensix-runner |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B-Instruct-2507: transformador causal denso de 36 capas con atencion de grupo-query (32 cabezas de consulta y 8 de clave-valor) y 262.144 tokens de ventana nativa. Se entreno en dos fases (pretraining y post-training) y, segun la model card original, incorpora mejoras de instrucciones, razonamiento logico, comprension de texto, matematicas, ciencia, codigo, uso de herramientas y conocimiento en lenguas minoritarias. El modelo solo opera en modo no-thinking: no genera etiquetas think y no requiere `enable_thinking=False`.

El componente diferencial de esta publicacion no es el entrenamiento, sino la cuantizacion. Xylolabs convierte atencion y MLP a aritmetica de bloque Tensix (`bfloat4_b` y `bfloat8_b`) dejando el resto de tensores en BF16, y empaqueta los pesos en un formato que consume el runtime `tt-metal`/`ttnn`. No hay datos detallados en la informacion proporcionada sobre la calibracion GPTQ, el numero de muestras del dataset de calibracion ni el proceso de destilacion; la model card solo declara la divergencia medida frente al modelo original: KL medio de 0,04267 para BFP4 y 0,00092 para BFP8, calculado sobre 16.272 posiciones en ingles y coreano, con y sin plantilla de chat. La validacion numérica sobre Blackhole reporta PCC >= 0,999968 en las capas 0, 18 y 35, y coincidencia greedy-32 frente a Transformers de 32/32 o 31+1/32.

## Capacidades

- Generacion de texto autoregresiva con plantilla de chat, en modo no-thinking.
- Razonamiento logico y matematico de caracter general; el modelo base tiene mejoras especificas en instrucciones, razonamiento y matematicas.
- Generacion de codigo en multiples lenguajes (el modelo base esta evaluado en LiveCodeBench v6, MultiPL-E y Aider-Polyglot).
- Comprension de contexto largo, hasta 262.144 tokens, con mejoras declaradas para tareas de 256K.
- Uso de herramientas y function calling segun la model card del modelo base; no se documenta integracion especifica en `tensix-runner`.
- Capacitaciones multilingues del modelo base; sin embargo, la validacion de la cuantizacion solo cubre ingles y coreano.
- Ejecucion en aceleradores Tenstorrent Tensix con formatos BFP empaquetados y kernel optimizado de `ttnn`.
- No dispone de capacidades de vision ni de audio; no es un modelo multimodal.
- No dispone de modo thinking ni emite bloques think, por lo que no se debe esperar razonamiento explicito intermedio.

## Casos de uso

- Despliegue energeticamente eficiente en Blackhole: con `bfp4-packed` en un solo chip se miden 73,5 W y 0,645 J/token, lo que resulta adecuado para servidores o aplicaciones donde la potencia por token es un criterio critico.
- Generacion en tiempo real sobre TT-QuietBox 2: con dos chips se alcanzan 166,82 tokens/s en decoding sostenido y 145,41 en el primer tramo, suficiente para interfaces de chat interactivas.
- Contexto largo en un 4B: los 262.144 tokens nativos permiten resumir documentos extensos, analizar expedientes o revisar repositorios de codigo en una sola ventana, siempre que la memoria del dispositivo lo admita y la degradacion por cuantizacion sea asumible.
- Tareas de codigo asistido: el modelo base esta evaluado en LiveCodeBench v6 (35,1) y MultiPL-E (76,8); en produccion se usaria como generador de codigo o asistente de revision, con la precaucion de no hay validacion publica de la cuantizacion en estas tareas.
- Agentes y llamadas a herramientas en pipelines internos: el modelo base soporta function calling y el formato packed es compatible con el runtime de `tensix-runner`, lo que permite integrarlo en automatizaciones con multiples pasos.
- Pruebas de evaluacion de ecosistema Tensix: la publicacion sirve como modelo de referencia para medir el rendimiento de `ttnn` y validar kernels, gracias a la coincidencia greedy-32 con Transformers.
- Desarrollo de codigo educativo o generacion de respuestas en castellano: a nivel de modelo base Qwen3-4B-Instruct-2507 soporta varios idiomas, aunque la validacion numerica de esta cuantizacion no incluye castellano y debe verificarse antes de usarla en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta en la informacion disponible. Solo constan los datos de la model card sobre rendimiento de ejecucion y divergencia numerica.

Resultados del modelo base Qwen3-4B-Instruct-2507 (tabla de la model card original):

| Tarea | GPT-4.1-nano | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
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

Los datos se extraen de la model card del modelo base y no describen el efecto de la cuantizacion Tensix; no hay si quiera mediciones de estas tareas sobre las versiones BFP4 y BFP8.

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de serie, batch 1, decoding trazado, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tokens/s) | tg128 (tokens/s) | d4096 (tokens/s) | Sostenido (tokens/s) | W | J/token |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed` | 1 | 3.109,28 | 102,76 | 81,80 | 113,96 | 73,5 | 0,645 |
| `bfp4-packed` | 2 | 6.072,06 | 145,41 | 111,80 | 166,82 | 128,0 | 0,767 |
| `bfp4-packed` | 4 | 4.371,92 | 127,84 | 112,09 | 159,79 | 204,3 | 1,279 |
| `bfp8-packed` | 1 | 4.302,26 | 84,06 | 72,02 | 87,11 | 78,6 | 0,903 |
| `bfp8-packed` | 2 | 6.604,26 | 124,29 | 106,53 | 135,38 | 138,6 | 1,024 |
| `bfp8-packed` | 4 | 7.877,70 | 132,95 | 114,50 | 144,26 | 218,8 | 1,517 |

## Requisitos de hardware

- La ejecucion esta pensada para Tenstorrent Tensix (Blackhole p300c); no hay datos de ejecucion en GPU NVIDIA/AMD.
- VRAM estimada no disponible: el formato empaquetado ocupa 3,612 GB (BFP4) y 5,428 GB (BFP8) en disco, pero la memoria real requerida por dispositivo depende del runtime y no se especifica.
- GPU recomendadas: no aplica; el destino son tarjetas Tenstorrent. No cabe/utiliza GPU consumer como RTX 4090 mediante este paquete.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior con `tt-metal`/`ttnn`; el modelo no esta preparado para vLLM, llama.cpp, Ollama ni TGI.
- Desembalaje a BF16 disponible mediante `tensix_bfp.packed unpack`, pero no se documenta su ejecucion en hardware convencional.
- Throughput estimado en Blackhole: entre 87,11 y 166,82 tokens/s sostenidos segun cuantizacion y numero de chips; el primer token es mas lento (pp512 de 3.109 a 7.877 tokens/s).
- Eficiencia energetica: de 0,645 a 1,517 J/token segun configuracion; conviene usar un chip con BFP4 para maximizar eficiencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia | Divergencia / rendimiento |
|---|---:|---:|---|---|---|---|
| Qwen3-4B-Instruct-2507-Tensix-BFP4 (este) | 4,0B (3,6B no-embedding) | 262.144 | BFP4/BFP8 empaquetado | Tenstorrent Tensix | Apache 2.0 | KL 0,04267 (BFP4) / 0,00092 (BFP8) |
| Qwen3-4B-Instruct-2507 original | 4,0B (3,6B no-embedding) | 262.144 | BF16 | GPU/CPU estandar | Apache 2.0 | Referencia; benchmarks en tabla superior |
| Qwen3-4B Non-Thinking | 4,0B | 262.144 | BF16 | GPU/CPU estandar | Apache 2.0 | MMLU-Pro 58,0 vs 69,6 del 2507 |
| GPT-4.1-nano | no disponible | no disponible | API cerrada | Servicio en nube | Propietaria | MMLU-Pro 62,8 (referencia comparativa) |

No hay otras cuantizaciones Tensix publicas del mismo modelo en la informacion disponible para comparar directamente. Las alternativas de cuantizacion convencional (GPTQ, AWQ, GGUF Q4) no son intercambiables porque `ttnn` no consume esos formatos.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de 0,04267 en KL frente al modelo base, varias decenas de veces mayor que la de BFP8 (0,00092); no se recomienda para tareas que requieran maxima precision sin evaluar antes el impacto.
- La evaluacion de KL se limita a 16.272 posiciones en ingles y coreano, sin cobertura de castellano ni de otros idiomas, y sin validacion en matemáticas o codigo.
- El modelo base solo genera modo no-thinking: no produce etiquetas think ni razonamiento explicito, lo que limita su uso en tareas que se beneficien de cadenas de pensamiento visibles.
- Riesgo de alucinacion propio de un modelo de 4B: el conocimiento de cola larga es limitado y la cuantizacion puede aumentar errores en tareas de conocimiento factual.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario, sin aval de Tenstorrent; los cambios de cuantizacion se documentan en NOTICE y conviene revisar obligaciones de atribucion.
- Dependencia de un runtime muy especifico (`tensix-runner` v0.2.0+, `ttnn` 0.83.0) y de versiones concretas de `--kernels` (fechas de diciembre de 2026); la portabilidad a otras versiones no esta garantizada.
- Las mediciones de rendimiento se hicieron con batch 1, MTP desactivado y decoding trazado; el throughput con procesamiento por lotes puede diferir.
- La model card incluye un comando de descarga con un ID distinto (`Tenstorrent-Tensix`) al del repositorio actual; verificar el nombre antes de automatizar descargas.
- El conteo de descargas es muy bajo (27) y el proyecto tiene un unico autor comunitario; el soporte y la continuidad del mantenimiento son inciertos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-tenstorrent-tensix/
- Herramienta de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
