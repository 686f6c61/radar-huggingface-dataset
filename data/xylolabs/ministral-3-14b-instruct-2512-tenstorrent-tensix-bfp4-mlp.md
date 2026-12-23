# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP es un paquete de pesos cuantizados en formato block floating point (BFP) del modelo mistralai/Ministral-3-14B-Instruct-2512-BF16, preparado por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo: es una adaptacion del decodificador de texto del Ministral-3-14B-Instruct-2512 orientada a hardware NPU de Tenstorrent mediante las pilas tt-metal, ttnn y tt-forge.

La cuantizacion se aplica de forma selectiva: en la variante bfp4, las capas MLP usan `bfloat4_b`, la atencion usa `bfloat8_b` y el resto de pesos permanece en BF16; en la variante bfp8, atencion y MLP usan `bfloat8_b` y el resto queda en BF16. El paquete incluye dos carpetas empaquetadas (`text-bfp4-packed/` de 10,593 GB y `text-bfp8-packed/` de 15,627 GB) con metricas de divergencia KL frente al modelo BF16 de referencia.

Su relevancia es practica: permite desplegar un modelo de 14B en NPUs Tenstorrent con un consumo medido de 70-75 W por chip en Blackhole p300c, con tasas de decodificacion de 20-29 tok/s segun numero de chips, y con una perdida de calidad medida (KL media de 0,01849 en bfp4 y 0,00046 en bfp8 sobre 12.104 posiciones de texto en ingles y coreano). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador de texto del Ministral-3-14B-Instruct-2512; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 14B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP en bfp4), `bfloat8_b` (atencion en bfp4; atencion y MLP en bfp8), resto en BF16 |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (`text-bfp4-packed/`, `text-bfp8-packed/`); descompresion a BF16 mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo subyacente es el decodificador de texto de Ministral-3-14B-Instruct-2512, un transformer de 14.000 millones de parametros con soporte multilingue en once idiomas. Xylolabs no ha reentrenado el modelo: ha aplicado cuantizacion post-entrenamiento con block floating point especifica para el formato de datos de los tensores Tensix de Tenstorrent, donde los bloques comparten exponente y se almacenan en 4 u 8 bits de mantisa (`bfloat4_b`, `bfloat8_b`).

La innovacion tecnica destacable es la cuantizacion selectiva por modulo: en la variante bfp4 se degradan a 4 bits unicamente las matrices MLP, manteniendo la atencion en 8 bits y el resto en BF16, lo que limita la perdida de calidad (KL media de 0,01849) frente a una cuantizacion uniforme. La variante bfp8 reduce la KL media a 0,00046. El paquete se ejecuta con `tensix-runner` (v0.2.0 o posterior) sobre chips Wormhole y Blackhole, con soporte de tensor parallelism (TP4 con `FABRIC_1D_RING`). No se dispone de datos de entrenamiento, dataset, RLHF/DPO ni detalles de la arquitectura interna del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto en once idiomas (en, fr, es, de, it, pt, nl, zh, ja, ko, ar).
- Modelo instruct: sigue instrucciones y plantillas de chat (la evaluacion KL cubre texto plano y con plantilla de chat).
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante tt-metal, ttnn y tt-forge.
- Decodificacion trazada (traced decode) con batch 1; MTP (multi-token prediction) desactivado en las mediciones publicadas.
- Tensor parallelism hasta 4 chips con `FABRIC_1D_RING`.
- Coincidencia con la referencia FP32 en 32/32 pasos greedy, con PCC minimo por capa >= 0,999968 en Blackhole.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia de texto en NPUs Tenstorrent: despliegue del decodificador de texto sobre Blackhole p300c o Wormhole usando `tensix-runner`, aprovechando el bajo consumo (70,6-74,8 W por chip) frente a GPUs equivalentes.
- Servicio multilingue de bajo consumo: atender peticiones en once idiomas con un modelo de 14B en un nodo de 1 a 4 chips, con 20-29 tok/s de decodificacion sostenida.
- Evaluacion de cuantizacion BFP: usar las dos variantes (bfp4 y bfp8) para medir el compromiso entre tamano (10,593 GB frente a 15,627 GB) y calidad (KL 0,01849 frente a 0,00046) en un pipeline de investigacion.
- Prototipado en TT-QuietBox 2: ejecutar el modelo en un sistema de escritorio con chips Blackhole para desarrollo de aplicaciones de generacion de texto sin GPU.
- Integracion en pipelines tt-forge: compilar y desplegar el modelo como parte de una pila Tenstorrent en produccion, con tensor parallelism a 4 chips para mayor throughput (28,86 tok/s en tg128 d=0 con bfp4).
- Benchmarking de energia por token: utilizar las metricas publicadas (3,222 J/tok en bfp4 con 1 chip) como referencia para comparar eficiencia energetica de despliegues alternativos.
- Generacion de texto en entornos con restricciones de memoria: la variante bfp4 empaquetada ocupa 10,593 GB, lo que permite cargar el modelo en configuraciones de un solo chip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son metricas de fidelidad y de ejecucion en Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `text-bfp8-packed/` | 1 | 3.173,27 | 20,77 | 19,78 | 20,66 | 70,6 | 3,420 |
| `text-bfp8-packed/` | 2 | 3.929,34 | 25,03 | 23,65 | 24,90 | 120,2 | 4,826 |
| `text-bfp8-packed/` | 4 | 4.211,81 | 28,72 | 26,89 | 28,55 | 203,3 | 7,123 |
| `text-bfp4-packed/` | 1 | 3.179,01 | 23,32 | 22,07 | 23,23 | 74,8 | 3,222 |
| `text-bfp4-packed/` | 2 | 3.955,53 | 25,42 | 24,00 | 25,27 | 117,9 | 4,665 |
| `text-bfp4-packed/` | 4 | 4.238,19 | 28,86 | 27,01 | 28,67 | 200,6 | 6,997 |

Metricas de fidelidad frente a la referencia BF16:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `text-bfp4-packed/` | MLP `bfloat4_b`; atencion `bfloat8_b`; resto BF16 | 10,593 | 0,01849 |
| `text-bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto BF16 | 15,627 | 0,00046 |

La KL se calcula sobre 12.104 posiciones de texto en ingles y coreano (WikiText-2 test, Wikipedia en coreano), en texto plano y con plantilla de chat. Todas las filas coinciden con la referencia FP32 en 32/32 pasos greedy (PCC minimo por capa >= 0,999968).

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (mediciones en Blackhole p300c, 180 W TDP). No se documenta ejecucion en GPU.
- VRAM: no aplica; el modelo se ejecuta en memoria de los chips Tensix. El tamano empaquetado es de 10,593 GB (bfp4) o 15,627 GB (bfp8); el tamano del repositorio completo es de 23,5 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c (TT-QuietBox 2 para 4 chips), con tensor parallelism TP4 mediante `FABRIC_1D_RING`.
- Despliegue: `tensix-runner` v0.2.0 o posterior; descarga con `hf download`; descompresion a BF16 con `python -m tensix_bfp.packed unpack` (tensix-bfp-gptq).
- Throughput medido: 3.173-4.238 tok/s en pp512 y 20,77-28,86 tok/s en tg128 d=0 segun carpeta y numero de chips.
- Consumo medido: 70,6-74,8 W con 1 chip, 117,9-120,2 W con 2 chips y 200,6-203,3 W con 4 chips.
- Eficiencia energetica: 3,222-3,420 J/tok con 1 chip; 4,665-4,826 J/tok con 2 chips; 6,997-7,123 J/tok con 4 chips.
- No se dispone de datos de latencia por peticion ni de requisitos de memoria del host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP (este) | 14B (no verificado) | no disponible | BFP4/BFP8 empaquetado para Tensix (Wormhole, Blackhole) | Apache 2.0 | Hugging Face, 43 descargas |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 (modelo base) | 14B | no disponible | BF16 safetensors | Apache 2.0 | Hugging Face |
| Variante bfp8 de este paquete (`text-bfp8-packed/`) | 14B | no disponible | BFP8/BF16 empaquetado para Tensix | Apache 2.0 | Incluida en el mismo repositorio |

No se dispone de datos de benchmarks de tareas ni de modelos comparables de otros fabricantes en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Es una cuantizacion post-entrenamiento: la variante bfp4 introduce una divergencia medible frente al BF16 (KL media 0,01849 frente a 0,00046 en bfp8); para tareas sensibles a la precision conviene usar bfp8.
- Solo se incluye el decodificador de texto; no se documentan capacidades multimodales aunque el modelo base pudiera tenerlas.
- Requiere hardware Tenstorrent (Wormhole o Blackhole) y `tensix-runner` v0.2.0 o posterior; no es ejecutable directamente en GPU con las herramientas habituales sin descomprimir a BF16.
- Las mediciones publicadas son con batch 1, decodificacion trazada y MTP desactivado; el rendimiento con lotes mayores o MTP activado no esta documentado.
- La evaluacion de fidelidad cubre solo ingles y coreano (12.104 posiciones); no hay evaluacion de calidad en el resto de idiomas soportados.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son heredados del modelo base.
- Licencia Apache 2.0, con la restriccion adicional del modelo base: no usar el modelo de forma que infrinja, se apropie indebidamente o vulnere derechos de terceros, incluidos derechos de propiedad intelectual.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
