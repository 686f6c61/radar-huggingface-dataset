# urakozz/Qwen3.8-27B-DSpine-b16-W4A16-g64-AutoRound

## Resumen

Este repositorio contiene una cuantizacion de 4 bits del modelo borrador (draft model) `tencent/Qwen3.8-27B-DSpine-b16`, un drafter de decodificacion especulativa basado en la tecnica DSpine de Tencent. No es un modelo de lenguaje autonomo: funciona dentro de un servidor de decodificacion especulativa que le proporciona el embedding y la cabeza del modelo objetivo `Qwen/Qwen3.8-27B`, y desde el que recibe los estados ocultos a partir de los cuales genera sus borradores. La cuantizacion la firma el usuario urakozz y emplea AutoRound 0.18.0 con esquema W4A16, grupo 64 y simetria, empaquetado como GPTQ.

El interes de esta ficha es doble. Por un lado, documenta un caso practico de cuantizacion de un drafter especulativo sin perdida de calidad de salida: el modelo objetivo verifica cada token, de modo que un drafter cuantizado solo puede alterar cuantos tokens se aceptan por paso, nunca el texto generado. Por otro, esta afinado especificamente para el motor `intel-arc-inference-server` sobre tarjetas Intel Arc Pro B70 (Battlemage, Xe2), con kernels propios Level Zero/OpenCL y una ventana de atencion de 8192 tokens.

El modelo base DSpine-b16 es un bloque causal de 16 tokens que se refina de forma serial mediante un puente de codigo (code bridge). El repositorio pesa 1,8 GB en total: 1,01 GB de pesos int4 mas 0,76 GB de tablas seriales precalculadas. La licencia es Apache 2.0, igual que la del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador de decodificacion especulativa (DSpine, bloque causal de 16 con code bridge y refinamiento serial) |
| Parametros totales | 287.639.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (ventana de atencion del motor) |
| Tipos de cuantizacion | W4A16, grupo 64, simetrica, empaquetado GPTQ (auto_round:auto_gptq); normas y code bridge en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors + serial_tables.safetensors), receta en dflash_recipe.json |

## Arquitectura y entrenamiento

El drafter original DSpine, desarrollado por Tencent (Zhang, Chen, Sun, Gu, Qiao, Sun, Jiang; "Draft in Parallel, Condition Through Depth: Adjacent Causal Injection for Speculative Decoding"), propone un bloque causal de 16 tokens que se genera en paralelo y se refina de forma serial mediante inyeccion causal adyacente. La pieza central es un code bridge (`read_weight`, `early_read_weights`, `feature_write_weights`, `gate` con bias, `predecessor_gate`, `prev`) que escribe informacion tras cada capa y del que depende el refinamiento serial. El modelo no incluye embedding ni cabeza de lenguaje: los toma del objetivo en tiempo de ejecucion.

La cuantizacion se realizo con AutoRound 0.18.0 (commit `f7bf9630`), esquema W4A16, grupo 64, simetrica, 200 iteraciones de ajuste, 128 muestras, batch 8 y semilla 42. Se empaquetaron en int4 las 36 lineales (`fc` y las `q/k/v/o_proj` y `gate/up/down_proj` de cada capa); se mantuvieron en bf16 bit a bit las normas y todo el code bridge, porque el refinamiento serial depende del redondeo del puente. La calibracion ejecuta el forward propio del drafter alimentado con los estados ocultos del objetivo int4 en las capas 1, 16, 31, 46 y 61 (32 bloques por muestra, 2304 filas de contexto), usando 69 peticiones de sesiones de programacion agentica grabadas con opencode y reservando una sesion separada como conjunto de validacion. El export se verifico contra el original: todas las lineales listadas estan empaquetadas y todos los tensores conservados en precision original son identicos bit a bit.

## Capacidades

- Generacion de borradores para decodificacion especulativa: propone cadenas de 15 tokens o arboles best-first de 15 nodos que el objetivo verifica en una sola pasada de 16 filas.
- Refinamiento serial mediante code bridge, que mejora la tasa de aceptacion en salidas estructuradas.
- Rendimiento destacado en codigo, edicion de ficheros y JSON: en la replica del autor, un arbol de 15 nodos lee 8,4 / 9,7 / 9,6 tokens por ronda en codigo / ediciones / JSON, frente a 6,5 / 6,4 / 6,9 del drafter DFlash 2 con bloque de 8.
- No soporta tool calling, agentes, vision, audio ni modo thinking por si mismo: es un componente de infraestructura de inferencia, no un modelo conversacional.
- Multilingue: no disponible; hereda el comportamiento del objetivo, pero no se documenta nada especifico.
- Integracion con el motor intel-arc-inference-server mediante kernels propios (GEMM int4 de lote pequeno, atencion DPAS sobre ventana de 8192 tokens, code bridge y refinamiento serial en tarjeta).

## Casos de uso

- Aceleracion de inferencia en produccion sobre Intel Arc Pro B70: desplegar el objetivo `urakozz/Qwen3.8-27B-W4A16-g64-AutoRound-GPTQ` junto a este drafter con `--spec dflash --draft-model` para reducir el numero de pasos del objetivo por token generado, manteniendo la salida greedy bit a bit identica a la del objetivo sin especulacion.
- Generacion de codigo asistida: el drafter rinde especialmente en salidas estructuradas, con 8,4 tokens aceptados por ronda en codigo, lo que lo hace adecuado para asistentes de programacion donde la latencia por token es critica.
- Edicion de ficheros y parcheo automatizado: con 9,7 tokens por ronda en ediciones de ficheros, encaja en pipelines de agentes que aplican diffs o reescriben bloques de codigo de forma iterativa.
- Emision de JSON estructurado: 9,6 tokens por ronda en JSON lo hace util para servicios que devuelven respuestas serializadas (APIs, extraccion de datos, function calling del objetivo).
- Llamadas a herramientas en agentes: el autor reporta una mejora de x1,31 en tool calls frente al drafter DFlash 2 por defecto en el mismo motor, lo que lo convierte en opcion para orquestadores de agentes con muchas llamadas estructuradas.
- Despliegue en una sola tarjeta B70: al caber en una unica tarjeta con 1,01 GB de pesos int4 mas 0,76 GB de tablas, permite montar un servidor de inferencia especulativa en hardware de gama profesional sin cluster.
- Evaluacion de tecnicas de cuantizacion de drafters: sirve como referencia reproducible (receta AutoRound, calibracion con estados del objetivo int4, verificacion bit a bit) para equipos que quieran cuantizar sus propios drafters sin degradar la calidad de salida.

## Benchmarks y rendimiento

Calidad medida replicando el drafter sobre las continuaciones del objetivo int4 para 48 prompts en 8 categorias (codigo, ediciones de ficheros, JSON, matematicas, razonamiento, chat, prosa, resumen), comparando tokens aceptados por ronda frente al original bf16:

| Metrica | Greedy | T 0.7 |
|---|---|---|
| Cadena de 15 | 4,76 vs 4,79 (-0,6 %) | 4,60 vs 4,64 (-0,9 %) |
| Arbol de 15 nodos | 5,46 vs 5,47 (-0,2 %) | 5,23 vs 5,31 (-1,5 %) |

Rendimiento en una B70, greedy, frente al drafter DFlash 2 por defecto sobre los mismos prompts (mismo texto en ambos lados):

| Categoria | Aceleracion frente a DFlash 2 |
|---|---|
| Codigo | x1,14 |
| Tool calls | x1,31 |
| Prosa | x0,84 (mas lento) |

La media geometrica de 36 peticiones favorece a DSpine en codigo y tool calls, pero la prosa es mas lenta, por lo que DFlash 2 sigue siendo el drafter por defecto del motor y DSpine es opcional.

## Requisitos de hardware

- VRAM estimada: 1,01 GB de pesos int4 mas 0,76 GB de tablas seriales; hay que anadir la memoria del objetivo (un modelo de 27B en W4A16) y las activaciones del servidor.
- GPU objetivo: Intel Arc Pro B70 (Battlemage, Xe2), una sola tarjeta. El motor usa kernels Level Zero/OpenCL propios.
- Multi-tarjeta: `--parallel tp` rechaza este drafter hasta que exista su forma tensor-parallel.
- Cabe en GPU de consumo: no disponible; el autor solo valida Arc Pro B70 y no documenta soporte en RTX 4090 ni similares.
- Opciones de despliegue: `intel-arc-inference-server` (rama principal, disponible en la proxima release) mediante `b70-serve`. Carga en SGLang, vLLM o el soporte DSpine de MLX no esta probada.
- Latencia y throughput: el autor reporta x1,14 en codigo y x1,31 en tool calls frente a DFlash 2 en una B70; no se publican valores absolutos de tokens por segundo.
- Descarga: `hf download urakozz/Qwen3.8-27B-W4A16-g64-AutoRound-GPTQ` y `hf download urakozz/Qwen3.8-27B-DSpine-b16-W4A16-g64-AutoRound`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (DSpine-b16 W4A16) | 287,6 M | 8192 | int4 grupo 64 + bf16 en puente | Apache 2.0 | Arbol de 15 nodos, 8,4-9,7 tokens/ronda en codigo/ediciones/JSON |
| tencent/Qwen3.8-27B-DSpine-b16 (original) | 287,6 M | no disponible | bf16 | Apache 2.0 | Referencia de calidad; 4,05 GB de pesos |
| DFlash 2 (drafter por defecto del motor) | no disponible | no disponible | no disponible | no disponible | Bloque de 8; 6,5/6,4/6,9 tokens/ronda en codigo/ediciones/JSON; mejor en prosa (x1,19 relativo) |

No se dispone de datos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo `Qwen/Qwen3.8-27B` (o su version int4) y un servidor de decodificacion especulativa no puede generar texto.
- Solo validado en una tarjeta Intel Arc Pro B70; el modo tensor-parallel lo rechaza y no hay pruebas en SGLang, vLLM ni MLX.
- La aceleracion depende del tipo de contenido: mejora codigo y tool calls, pero es mas lenta que DFlash 2 en prosa (x0,84), por lo que no es una sustitucion universal.
- La calibracion se hizo con 69 peticiones de sesiones de programacion agentica; el rendimiento en otros dominios (texto literario, conversacion abierta, idiomas distintos del ingles) no esta medido.
- La calidad se evalua como tokens aceptados por ronda, no como perplejidad ni exactitud en tareas; no hay benchmarks tipo MMLU, HumanEval o GSM8K.
- El repositorio no incluye `selected_prefix_bridge.codebook` ni `selected_prefix_bridge.out` (este ultimo es todo ceros en el original); las tablas seriales se precalculan contra la cabeza bf16 del objetivo, de modo que cambiar de objetivo puede invalidarlas.
- Licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE de Tencent sobre DSpine debe conservarse.
- Riesgo de alucinacion y sesgos: no aplica de forma directa al drafter, que no decide el contenido; cualquier sesgo proviene del objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/urakozz/Qwen3.8-27B-DSpine-b16-W4A16-g64-AutoRound
- Modelo base: https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-27B
- Objetivo int4 usado en la calibracion: https://huggingface.co/urakozz/Qwen3.8-27B-W4A16-g64-AutoRound-GPTQ
- Motor de inferencia: https://github.com/urakozz/intel-arc-inference-server
- AutoRound: https://github.com/intel/auto-round
