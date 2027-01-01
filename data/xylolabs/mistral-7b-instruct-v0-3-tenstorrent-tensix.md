# Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix

## Resumen

Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix es un empaquetado de pesos cuantizados de `mistralai/Mistral-7B-Instruct-v0.3` desarrollado por Xylolabs para ejecutarse en NPUs Tensix de Tenstorrent (Wormhole y Blackhole). No es un modelo nuevo: es una redistribucion optimizada de los pesos del modelo base en formato block floating point (`bfloat4_b` y `bfloat8_b`), pensada para el stack de software de Xylolabs (tensix-runner, tensix-kernels, oTensix) sobre las herramientas tt-metal, TT-NN y tt-forge de Tenstorrent.

El problema que resuelve es la brecha entre un modelo estandar de transformers y el hardware de aceleradores Tensix, que requiere pesos empaquetados en formatos BFP especificos y kernels adaptados. Se distribuye en dos variantes: BFP4 (4,466 GB empaquetado, atencion y MLP en `bfloat4_b`, resto en `bf16`) y BFP8 (7,956 GB, atencion y MLP en `bfloat8_b`, resto en `bf16`).

Su relevancia actual radica en que ofrece despliegue de un modelo de 7B en hardware de inferencia alternativo a GPU, con metricas publicadas de throughput y consumo energetico por token en Blackhole (TT-QuietBox 2), y con verificacion de fidelidad frente al modelo original mediante divergencia KL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-7B-Instruct-v0.3), pesos cuantizados en block floating point Tensix |
| Parametros totales | 7B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base; en el repo figuren pruebas con d4096) |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en capas de atencion y MLP; resto en `bf16` |
| Idiomas soportados | no disponible (las pruebas KL usan texto en ingles y coreano) |
| Licencia | Apache 2.0 (igual que el modelo base; modificaciones en `NOTICE`) |
| Formato de pesos | safetensors empaquetados (folders `bfp4-packed/` y `bfp8-packed/`), descomprimibles a BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es `mistralai/Mistral-7B-Instruct-v0.3`, un transformer decoder-only denso de 7B parametros e instruido por Mistral AI. Este repositorio no entrena ni ajusta el modelo: cuantiza y empaqueta sus pesos para ejecucion en Tensix. En concreto, las capas de atencion y MLP se almacenan en formato block floating point (`bfloat4_b` o `bfloat8_b`) y el resto de pesos en `bf16`.

El proceso de cuantizacion pasa por `tensix-bfp-gptq`, una herramienta de Xylolabs que empaqueta y desempaqueta los pesos BFP y permite descomprimir a BF16 para inspeccion. La fidelidad frente al modelo original se mide con divergencia KL sobre 16.288 posiciones en texto de ingles y coreano (WikiText-2 test y Wikipedia en coreano), con y sin plantilla de chat: KL media de 0,03221 para BFP4 y 0,00070 para BFP8.

## Capacidades

- Generacion de texto en formato conversacional (modelo Instruct v0.3).
- Razonamiento y respuesta a preguntas en general, heredados del modelo base.
- Capacidad multilingue: el model card cita pruebas en ingles y coreano, pero no se publica la lista completa de idiomas.
- Ejecucion en hardware Tenstorrent Tensix (Wormhole y Blackhole) via tensix-runner, tensix-kernels y oTensix.
- Decodificacion trazada (plain traced decode) con soporte de paralelismo por tensor TP2 y TP4 segun el numero de chips.
- No se menciona soporte de tool calling, function calling ni comportamiento de agente en el model card.
- Se indica explicitamente "MTP off" en las mediciones, es decir, decodificacion especulativa desactivada en los numeros publicados.

## Casos de uso

- Despliegue de un LLM de 7B en aceleradores Tenstorrent en lugar de GPU: el empaquetado BFP4 permite cargar el modelo en 4.466 GB y ejecutarlo con tensix-runner, con metricas de 82.47 tok/s en regimen estable en un chip Blackhole.
- Inferencia de baja latencia en entornos de borde con restriccion de potencia: el model card publica 0,995 J/token en BFP4 con un chip p300c limitado a 180 W, lo que sirve para estimar costes energeticos en instalaciones edge.
- Evaluacion comparativa de cuantizacion: la tabla de KL permite a investigadores medir la perdida de calidad de BFP4 frente a BFP8 (0,03221 frente a 0,00070) sobre texto en ingles y coreano antes de elegir una variante.
- Servicio conversacional con paralelismo multi-chip: con 2 chips Blackhole en TP2 se alcanzan 133.62 tok/s en regimen estable, un dato util para dimensionar un endpoint interno de chat.
- Investigacion en formatos block floating point: el repositorio sirve como caso practico de cuantizacion BFP en silicio personalizado, reutilizable como referencia para otros modelos empaquetados por la comunidad.
- Integracion en oTensix: al estar identificado como `mistral:7b`, puede invocarse desde ese runtime dentro de un flujo de automatizacion local sin reescribir la carga de pesos.
- Pruebas de regresion de kernels: el model card verifica coincidencia de decodificacion greedy frente a transformers (31/32 en BFP4 1 chip, 32/32 en BFP8 y en TP2), lo que lo hace util como test de referencia en el desarrollo de kernels TT-NN.

## Benchmarks y rendimiento

Rendimiento publicado en Tenstorrent Blackhole (TT-QuietBox 2), p300c con limite de placa de 180 W, batch 1, decodificacion trazada simple (MTP off), con tensix-runner y tensix-kernels sobre TT-NN 0.83.0:

| Carpeta | Chips | pp512 tok/s | tg128 tok/s | d4096 tok/s | Steady tok/s | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.276,13 | 72,07 | 69,33 | 82,47 | 82,0 | 0,995 |
| `bfp4-packed/` | 2 | 5.706,69 | 125,54 | 108,36 | 133,62 | 149,3 | 1,118 |
| `bfp4-packed/` | 4 | 8.029,99 | 124,11 | 119,51 | 126,84 | 208,0 | 1,640 |
| `bfp8-packed/` | 1 | 2.160,43 | 43,47 | 38,73 | 53,81 | 86,3 | 1,605 |
| `bfp8-packed/` | 2 | 5.006,02 | 90,87 | 81,31 | 94,42 | 149,6 | 1,584 |
| `bfp8-packed/` | 4 | 7.260,29 | 107,32 | 96,91 | 113,42 | 245,5 | 2,165 |

Calidad frente al modelo original (divergencia KL media sobre 16.288 posiciones, texto en ingles y coreano, con y sin plantilla de chat):

| Variante | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| BFP4 | Atencion y MLP en `bfloat4_b`; resto `bf16` | 4,466 | 0,03221 |
| BFP8 | Atencion y MLP en `bfloat8_b`; resto `bf16` | 7,956 | 0,00070 |

Verificacion de coincidencia de decodificacion greedy-32 frente a transformers: 31 de 32 tokens en BFP4 con 1 chip; 32 de 32 en BFP4 con 2 chips y en BFP8 con 1, 2 y 4 chips.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tensix de Tenstorrent, en concreto Wormhole y Blackhole. No se menciona ejecucion en GPU en la model card.
- Tamano en disco tras descarga: 4.466 GB en `bfp4-packed/` y 7.956 GB en `bfp8-packed/`; el repositorio completo ocupa 11,9 GB.
- Memoria necesaria: no disponible de forma explicita; como referencia, los pesos empaquetados suponen esos 4.466 GB o 7.956 GB mas el resto de estructuras en `bf16`.
- Escalado por chips: los datos publicados cubren configuraciones de 1, 2 y 4 chips Blackhole (TP2 y TP4). Con 1 chip BFP4 se obtienen 82,47 tok/s en regimen estable; con 2 chips BFP4, 133,62 tok/s; con 4 chips BFP4 el rendimiento no escala (126,84 tok/s) mientras el consumo sube a 208,0 W.
- Consumo: de 82,0 W (1 chip BFP4) a 245,5 W (4 chips BFP8) segun la tabla, con eficiencia entre 0,995 y 2,165 J/token.
- Opciones de despliegue: `tensix-runner` (v0.4.0 recomendado en el quickstart), con `tensix-kernels`, y `oTensix` como runtime de integracion. La descompresion a BF16 se hace con `tensix-bfp-gptq`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: no se publica latencia por token de peticion individual; los datos disponibles son tok/s agregados (pp512, tg128, d4096 y regimen estable).

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Hardware | Licencia | Rendimiento de referencia |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix (BFP4) | 7B | BFP4 empaquetado, 4,466 GB | Tenstorrent Blackhole / Wormhole | Apache 2.0 | 82,47 tok/s estables en 1 chip; 133,62 en 2 chips |
| Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix (BFP8) | 7B | BFP8 empaquetado, 7,956 GB | Tenstorrent Blackhole / Wormhole | Apache 2.0 | 53,81 tok/s estables en 1 chip; 94,42 en 2 chips |
| `mistralai/Mistral-7B-Instruct-v0.3` | 7B | BF16 (safetensors) | GPU / CPU | Apache 2.0 | No disponible en esta ficha; es el modelo de referencia con el que se valida la coincidencia greedy |
| Otros modelos de 7B en GPU (por ejemplo variantes cuantizadas GGUF/AWQ) | 7B | GGUF, AWQ, GPTQ | GPU NVIDIA, CPU | segun modelo | No disponible en la informacion proporcionada |

La comparativa relevante es interna: BFP4 reduce el tamano un 43,9 % respecto a BFP8 (4,466 frente a 7,956 GB) a cambio de multiplicar la KL media por unas 46 veces (0,03221 frente a 0,00070).

## Limitaciones y advertencias

- Modelo acoplado a hardware: los pesos solo son utiles con el stack de Tenstorrent (Tensix, tt-metal, TT-NN, tt-forge) y las herramientas de Xylolabs; no son pesos estandar listos para transformers sin descomprimir.
- Restriccion de uso especifica de Xylolabs: la model card no indica terminos adicionales, pero si advierte de que es un proyecto comunitario independiente y no afiliado a Tenstorrent Inc.; las marcas Tensix, Wormhole y Blackhole son de Tenstorrent.
- Cuantizacion BFP4: la divergencia KL de 0,03221 implica degradacion medible de la distribucion de salida; la coincidencia greedy es de 31 de 32 tokens en 1 chip, por lo que no se puede asumir igualdad exacta con el modelo base.
- Evaluacion de calidad limitada: la KL se calcula sobre 16.288 posiciones en ingles y coreano; no hay evaluaciones de benchmarks academicos ni cobertura de idiomas que confirme el comportamiento en castellano u otras lenguas.
- Idiomas: no se publica lista de idiomas soportados, por lo que no hay garantia documentada de calidad fuera del ingles y el coreano evaluados.
- Rendimiento: el escalado a 4 chips no mejora el throughput estable en BFP4 (126,84 tok/s frente a 133,62 tok/s con 2 chips) y empeora a 2,165 J/token en BFP8; conviene dimensionar con 1 o 2 chips.
- Datos de despliegue muy escasos: no hay instrucciones de produccion, gestion de concurrencia, ni soporte declarado de batching o de function calling, lo que limita su uso en aplicaciones de agente.
- Popularidad y soporte: 10 descargas y 0 likes en el repositorio, con actualizacion reciente (31 de diciembre de 2026) y creado el 11 de noviembre de 2026; es un proyecto joven con comunidad reducida.
- Riesgo de alucinacion inherente al modelo base de 7B e inexistencia de evaluacion especifica sobre alucinacion tras la cuantizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Benchmarks detallados: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
