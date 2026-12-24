# Xylolabs/Cosmos3-Nano-Text-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tensix-BFP4 es una cuantización del backbone de texto de nvidia/Cosmos3-Nano, empaquetada en tiles Tensix para su ejecución en NPUs de Tenstorrent (Wormhole y Blackhole). El proyecto lo desarrolla Xylolabs como proyecto comunitario independiente, sin afiliación con Tenstorrent Inc., y tiene como objetivo trasladar inferencia de un modelo transformador de gran contexto al hardware de aceleradores Tensix mediante formatos de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`).

La versión BFP4 cuantiza las capas de atención y MLP en `bfloat4_b`, manteniendo el resto en `bf16`, lo que reduce el peso empaquetado a 6,409 GB frente a los 9,881 GB de la variante BFP8. Según la model card, la pérdida de calidad medida con KL sobre 16.272 posiciones de WikiText-2 y Wikipedia en coreano es de 0,03028 para BFP4 y 0,00078 para BFP8.

Es relevante porque demuestra una ruta práctica de cuantización de bloque (block floating point) sobre hardware NPU no convencional, con métricas de rendimiento y energía publicadas en Blackhole p300c (prefill y decodificación, escalado a 1, 2 y 4 chips) y con verificación de coincidencia greedy frente a la implementación de referencia en transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone de texto de nvidia/Cosmos3-Nano, derivado de Qwen3-VL-8B segun la model card) |
| Parametros totales | No disponible (el recuento de la model card senala que no esta verificado; no debe inferirse del tamano) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card no la declara; los benchmarks de decodificacion llegan a d4096) |
| Tipos de cuantizacion | BFP4: atencion y MLP en `bfloat4_b`, resto en `bf16`; BFP8: atencion y MLP en `bfloat8_b`, resto en `bf16` |
| Idiomas soportados | No disponible (evaluacion KL incluye WikiText-2 en ingles y Wikipedia en coreano) |
| Licencia | OpenMDW-1.1 (con terminos Apache 2.0 heredados del upstream Qwen) |
| Formato de pesos | Tiles Tensix empaquetados (`text-bfp4-packed/`, `text-bfp8-packed/`), con utilidad de desempaquetado a bf16; el repo tambien usa safetensors en la libreria `transformers` |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto de nvidia/Cosmos3-Nano y aplica una cuantizacion de bloque en coma flotante (block floating point) orientada al pipeline `tt-metal`/`ttnn`/`tt-forge` de Tenstorrent. Las matrices de las capas de atención y MLP se almacenan en formato `bfloat4_b` (o `bfloat8_b` en la variante BFP8), y el resto de tensores permanece en `bf16`. Los pesos se empaquetan como tiles Tensix para ejecución directa mediante `tensix-runner`. La model card no detalla datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO o cuantizacion post-entrenamiento (GPTQ u otra), más allá del nombre del repositorio upstream `tensix-bfp-gptq`.

Como referencia de origen, la model card indica que NVIDIA identifica Qwen3-VL-8B (Apache 2.0) como fuente de inicializacion en Cosmos 3, tabla 2. El proceso de cuantizacion se evalúa con divergencia KL sobre 16.272 posiciones, en modo plano y con plantilla de chat; la variante BFP8 alcanza KL 0,00078 y la BFP4 KL 0,03028. En Blackhole p300c con decodificacion greedy de 32 tokens, la coincidencia frente a `transformers` es de 32/32 en todos los casos BFP4 y BFP8 TP4, y 31+1/32 en BFP8 con 1 chip/TP2, con PCC mínimo >= 0,999987. La decodificacion es "plain traced decode" con MTP desactivado, sobre TT-NN 0.83.0.

## Capacidades

- Generacion de texto autoregresiva con pipeline `text-generation`; la model card no detalla tareas específicas como razonamiento, código, matemáticas o visión.
- Soporte de plantilla de chat en la evaluacion (por ejemplo, `plain` y `chat-templated` en la medicion de KL).
- Inferencia en aceleradores Tensix (Wormhole y Blackhole) mediante `tensix-runner` y `ttnn`.
- Paralelismo tensorial TP2 y TP4 con `FABRIC_1D_RING` en Blackhole para escalar el rendimiento.
- La cuantizacion BFP4 reduce el peso a 6,409 GB empaquetados frente a 9,881 GB de BFP8.
- No se confirma en la información disponible tool calling, uso de agentes, multimodalidad, modo pensamiento ni las etiquetas think.

## Casos de uso

- Despliegue en NPUs Tenstorrent Blackhole (TT-QuietBox 2): ejecutar el modelo con `tensix-runner` sobre 1, 2 o 4 chips; con 2 chips BFP4 se obtienen 118,33 tok/s de generacion y 5.872,43 tok/s de prefill (pp512).
- Finos ajustes de memoria en edge/inferencia dedicada: la variante BFP4 almacena 6,409 GB empaquetados, adecuada cuando el presupuesto de memoria del acelerador es limitado y una KL de 0,03028 es aceptable.
- Evaluacion comparativa en investigacion: usar las dos variantes (BFP4 y BFP8) para estudiar la degradacion de calidad de block floating point frente a `bf16` en tareas de texto en inglés y coreano.
- Privacidad y despliegue on-prem: inferencia local en hardware Tensix para cargas de texto sin dependencia de servicios en la nube, lo que es relevante para entornos con requisitos de confidencialidad.
- Pipelines de generacion de texto en servidores de bajo consumo: la model card reporta 0,981 J/tok con BFP4 en 1 chip (83,1 W), lo que permite dimensionar costes energéticos en centros de datos.
- Validacion de despliegue en producción: el script de descarga (`hf download ... --include "text-bfp4-packed/*"`) y la utilidad `python -m tensix_bfp.packed unpack` permiten verificar pesos empaquetados y desempaquetarlos a bf16 para comprobaciones de correccion frente a `transformers`.
- Migracion de cargas Qwen3-VL-8B (backbone de texto): al proceder de un modelo base con origen Qwen, puede servir de referencia a equipos que ya operan esa familia y quieren probar cuantizacion BFP en NPU.

## Benchmarks y rendimiento

Rendimiento de Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decodificacion plain traced (MTP off), TT-NN 0.83.0:

| Variante | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| BFP4 | 1 | 4.247,49 | 80,96 | 69,32 | 84,71 | 83,1 | 0,981 |
| BFP4 | 2 | 5.872,43 | 118,33 | 100,89 | 126,35 | 149,7 | 1,185 |
| BFP4 | 4 | 7.570,38 | 114,91 | 101,43 | 123,76 | 228,8 | 1,848 |
| BFP8 | 1 | 3.492,79 | 51,16 | 44,94 | 53,98 | 80,1 | 1,483 |
| BFP8 | 2 | 4.918,79 | 83,99 | 74,93 | 89,48 | 154,5 | 1,727 |
| BFP8 | 4 | 7.020,36 | 97,80 | 87,86 | 102,54 | 249,6 | 2,435 |

Calidad (KL sobre 16.272 posiciones de WikiText-2 test y Wikipedia en coreano):

| Variante | Peso empaquetado (GB) | KL media |
|---|---:|---:|
| BFP4 | 6,409 | 0,03028 |
| BFP8 | 9,881 | 0,00078 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole; los datos de rendimiento son de Blackhole p300c (180 W TDP) en configuraciones de 1, 2 y 4 chips (TT-QuietBox 2).
- VRAM: no disponible como VRAM de GPU; el peso empaquetado es de 6,409 GB (BFP4) y 9,881 GB (BFP8).
- GPU consumer: no disponibles para este formato; los pesos empaquetados Tensix no estan pensados para CUDA. La model card no menciona rutas de ejecucion en RTX 4090, A100 o H100.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) con kernels (`--kernels`), paquete `tensix_bfp` para desempaquetado, stack `tt-metal`/`ttnn`/`tt-forge`, y TT-NN 0.83.0 como referencia de version.
- Consumo y rendimiento: BFP4 en 1 chip 83,1 W y 0,981 J/tok; en 2 chips 149,7 W y 1,185 J/tok; en 4 chips 228,8 W y 1,848 J/tok. BFP8 requiere mas energía por token (1,483–2,435 J/tok).
- Escalado: de 1 a 2 chips BFP4 mejora tg128 de 80,96 a 118,33 tok/s; a 4 chips se estabiliza en 114,91 tok/s, por lo que la configuracion de 2 chips es la de mejor relación rendimiento/energía.
- Repositorio: 13,8 GB, incluye ambas variantes empaquetadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Cosmos3-Nano-Text-Tensix-BFP4) | No disponible (sin verificar) | No disponible | pp512 4.247,49 tok/s; tg128 80,96 tok/s; KL 0,03028 (Blackhole 1 chip) | OpenMDW-1.1 + Apache 2.0 upstream | Hugging Face, 35 descargas, 0 likes |
| Variante BFP8 del mismo proyecto | No disponible | No disponible | pp512 3.492,79 tok/s; tg128 51,16 tok/s; KL 0,00078 (1 chip) | OpenMDW-1.1 + Apache 2.0 upstream | Hugging Face |
| nvidia/Cosmos3-Nano (modelo base) | No disponible | No disponible | No disponible en la informacion proporcionada | OpenMDW-1.1 | Hugging Face |
| Qwen3-VL-8B (fuente de inicializacion segun la model card) | 8B (segun nombre de familia) | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El recuento de parametros no esta verificado y la model card advierte explícitamente de no inferir el tamano ni la VRAM a partir de el.
- No se declara la longitud de contexto ni los idiomas soportados oficialmente; la evaluacion de KL solo cubre ingles y coreano.
- La cuantizacion BFP4 introduce una degradacion de calidad medible (KL 0,03028 frente a 0,00078 de BFP8), que puede ser inaceptable en tareas sensibles a la precisión.
- Los formatos empaquetados Tensix estan orientados a hardware Tenstorrent; no hay evidencia en la ficha de ejecucion en GPU NVIDIA/AMD ni mediante vLLM, llama.cpp, Ollama o TGI.
- La decodificacion de referencia se ha realizado con MTP desactivado; el rendimiento con decodificacion especulativa no esta documentado.
- Es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; no hay garantia de soporte empresarial.
- La licencia OpenMDW-1.1 se acompaña de terminos Apache 2.0 heredados de Qwen; conviene revisar `LICENSE`, `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de uso comercial.
- La coincidencia greedy frente a `transformers` es 31+1/32 en BFP8 con 1 chip/TP2, lo que indica pequeñas divergencias fuera de los casos TP4.
- Riesgo de alucinacion no evaluado en la documentación disponible; no hay benchmarks de sesgo o seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/cosmos3-nano-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Cosmos 3 (referencia): https://arxiv.org/html/2606.02800v2
- Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Licencia upstream Qwen: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE
