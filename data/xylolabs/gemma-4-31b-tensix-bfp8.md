# Xylolabs/gemma-4-31B-Tensix-BFP8

## Resumen

`Xylolabs/gemma-4-31B-Tensix-BFP8` es una cuantizacion en bloque (block floating point) de `google/gemma-4-31B` empaquetada en tiles nativos de la arquitectura Tensix de Tenstorrent, publicada por Xylolabs. El objetivo no es servir el modelo en GPUs convencionales, sino ejecutarlo directamente sobre aceleradores Wormhole y Blackhole mediante el runtime `tensix-runner` y el stack `tt-metal`/`ttnn`/`tt-forge`.

El repositorio ofrece dos variantes: `bfp8-packed/` (37,941 GB), que cuantiza atencion y MLP a `bfloat8_b` manteniendo el resto en `bf16`, y `bfp4-packed/` (27,537 GB), que baja el MLP a `bfloat4_b`. La variante BFP8 reporta una divergencia media de KL de 0,00154 frente al modelo original en BF16 sobre 8.184 posiciones de ingles y coreano, lo que la posiciona como la opcion de mayor fidelidad numerica del proyecto.

Su relevancia es acotada pero concreta: permite desplegar un modelo multimodal de ~31.000 millones de parametros sobre NPUs de bajo consumo (180 W TDP por chip) con decodificacion trazada y paralelismo tensorial de hasta 4 chips, algo que no cubren las cuantizaciones GGUF o AWQ orientadas a CUDA. El pipeline declarado es `image-text-to-text`, y el modelo base se distribuye sin plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del modelo base `google/gemma-4-31B`; pesos empaquetados en tiles Tensix |
| Parametros totales | 31B (segun el identificador del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (las pruebas de decodificacion usan `max_seq=4224`) |
| Tipos de cuantizacion | Block floating point: `bfloat8_b` y `bfloat4_b` (formato `bfp8-packed/` y `bfp4-packed/`); resto de capas en `bf16` |
| Idiomas soportados | no disponible (la evaluacion de KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp8-packed/`, `bfp4-packed/`); se pueden desempaquetar a BF16 con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

Este repositorio no entrena un modelo nuevo: es una cuantizacion post-entrenamiento del modelo base `google/gemma-4-31B`. La transformacion clave es el uso de block floating point con bloques compartidos (`bfloat8_b` y `bfloat4_b`), un formato que comparte exponente dentro de cada bloque y que encaja con el layout de tiles de los nucleos Tensix. En la variante BFP8 se cuantizan a `bfloat8_b` tanto la atencion como el MLP, dejando el resto de tensores en `bf16`; en BFP4 el MLP baja a `bfloat4_b` mientras la atencion se mantiene en `bfloat8_b`.

No se documentan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se describe ninguna innovacion de atencion o decodificacion especulativa propia. Lo que si se detalla es el proceso de empaquetado en tiles y la verificacion numerica frente al BF16 de referencia, medida como divergencia KL media y como coincidencia greedy en 32 posiciones de generacion.

## Capacidades

- Generacion de texto autoregresiva en modo decode plano (batch 1) sobre NPUs Tenstorrent.
- Procesamiento de imagen y texto, segun el pipeline declarado `image-text-to-text` heredado del modelo base.
- Prefill y decodificacion con paralelismo tensorial (TP2 y TP4) entre chips Blackhole.
- Coincidencia greedy casi exacta con el modelo en BF16: 32/32 posiciones en BFP8 y 31+1/32 en BFP4 con TP2.
- Desempaquetado a BF16 para inspeccion o reutilizacion fuera del runtime Tensix.
- No se documenta soporte de tool calling, function calling, modo de razonamiento (etiquetas think), audio ni agentes multi-paso en la informacion disponible.
- El modelo se publica sin plantilla de chat, por lo que no hay formato de conversacion predefinido.

## Casos de uso

- Inferencia en hardware Tenstorrent: ejecutar el modelo con `tensix-runner run ... --chips 2` sobre Blackhole `p300c` o Wormhole, aprovechando el empaquetado en tiles y evitando la conversion a formatos CUDA.
- Despliegue con restriccion de potencia: con 83,6 W medidos en un chip en BFP4 y 152,6 W en dos chips en BFP8, es adecuado para entornos con presupuesto termico y electrico estricto, como laboratorios o nodos edge.
- Evaluacion de fidelidad de cuantizacion: comparar BFP8 (KL 0,00154) y BFP4 (KL 0,02813) frente al BF16 para decidir el compromiso entre 37,941 GB y 27,537 GB de peso en disco.
- Servicio de chat multimodal interno: al heredar el pipeline image-text-to-text, puede atender consultas sobre imagenes en una aplicacion propia, aunque requiere aportar una plantilla de chat externa.
- Escalado horizontal por TP: repartir el modelo en 4 chips (TP4) para alcanzar 43,59 tok/s sostenidos en BFP4, util en despliegues con varios aceleradores disponibles.
- Investigacion en formatos block floating point: usar los pesos `bfloat8_b`/`bfloat4_b` y las metricas de paridad publicadas como referencia reproducible para estudiar el impacto de la cuantizacion por bloques en modelos de 31B.
- Generacion de texto por lotes pequenos (batch 1) en pipelines de extraccion o resumen, donde el throughput de 17-43 tok/s es suficiente y el coste energetico por token (4,585 J/tok en BFP4 a 1 chip) es el criterio dominante.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de inferencia en Blackhole `p300c` a 180 W TDP, con decodificacion trazada (`--kernels`), batch 1, `max_seq=4224` y ruta de texto, junto con la divergencia KL frente a BF16.

| Variante | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) | Paridad greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp4-packed/` | 1 | 696,48 | 17,27 | 16,22 | 18,23 | 83,6 | 4,585 | 32/32 (0,999993) |
| `bfp4-packed/` | 2 (TP2) | 1.321,09 | 30,07 | 28,04 | 31,08 | 157,1 | 5,055 | 31+1/32 (0,999991) |
| `bfp8-packed/` | 2 (TP2) | 679,21 | 22,39 | 21,36 | 23,27 | 152,6 | 6,559 | 32/32 (0,999992) |
| `bfp4` (ring) | 4 (TP4) | 1.093,99 | 38,18 | 37,66 | 43,59 | 271,9 | 6,238 | layer PCC 0,999991 |
| `bfp8-packed/` | 4 (TP4) | 741,92 | 30,13 | 28,30 | 34,78 | 278,9 | 8,019 | 31+1/32 (0,999992) |

| Variante | Tamano (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 27,537 | 0,02813 |
| `bfp8-packed/` | 37,941 | 0,00154 |

La KL se midio sobre 8.184 posiciones de ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Aceleradores objetivo: NPUs Tenstorrent Wormhole y Blackhole (chips Blackhole `p300c` en las mediciones publicadas). No es un modelo pensado para GPU CUDA.
- Memoria: el repo ocupa 58,7 GB en total; la variante BFP8 pesa 37,941 GB y la BFP4 27,537 GB, por lo que el reparto en memoria depende del numero de chips y del modo de paralelismo (TP2 o TP4).
- Consumo: 83,6 W con 1 chip en BFP4; 152,6 W con 2 chips en BFP8; 271,9-278,9 W con 4 chips.
- No se dispone de datos de VRAM para GPU consumer ni de compatibilidad con RTX 4090 u otras GPU; la informacion disponible solo cubre Tensix.
- Despliegue: `tensix-runner` (runtime de Xylolabs) sobre `tt-metal`/`ttnn`/`tt-forge`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 679-1.321 tok/s (pp512) y decodificacion de 17-44 tok/s segun variante y numero de chips, con `max_seq=4224`.
- El modelo se ejecuta en modo pretrained sin plantilla de chat; para una sola placa hay que usar `bfp4-packed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-31B-Tensix-BFP8` | 31B (base) | no disponible | KL 0,00154 vs BF16; 22,39 tok/s tg128 en 2 chips Blackhole | Apache 2.0 | Hugging Face, formato Tensix |
| `Xylolabs/gemma-4-31B-Tensix-BFP4` (misma familia) | 31B (base) | no disponible | KL 0,02813 vs BF16; 30,07 tok/s tg128 en 2 chips | Apache 2.0 | Hugging Face, formato Tensix |
| `google/gemma-4-31B` (modelo base) | 31B | no disponible | Referencia BF16 | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada, ni de resultados de benchmarks de tareas que permitan comparar frente a alternativas cuantizadas en otros formatos.

## Limitaciones y advertencias

- Dependencia fuerte de hardware: los pesos estan empaquetados en tiles Tensix y solo son ejecutables con `tensix-runner` sobre Wormhole o Blackhole; no hay ruta documentada para GPU.
- La variante BFP4 introduce una divergencia KL de 0,02813, unas 18 veces mayor que BFP8, con un caso de desacuerdo greedy en 32 posiciones bajo TP2.
- El modelo se distribuye sin plantilla de chat: cualquier uso conversacional exige aportar y validar una plantilla propia.
- La evaluacion de fidelidad se limita a 8.184 posiciones de ingles y coreano; no hay cobertura documentada de otros idiomas ni de tareas de razonamiento o codigo.
- No hay resultados publicados de benchmarks de tareas, por lo que no se puede estimar la degradacion funcional frente al modelo base mas alla de la KL.
- El modelo base es multimodal, pero las mediciones publicadas corresponden solo a la ruta de texto (`text path`), con batch 1 y `max_seq=4224`; el rendimiento con imagenes no esta caracterizado.
- Uso comercial permitido por Apache 2.0, con la obligacion de conservar `LICENSE` y `NOTICE` y de respetar las marcas de Tenstorrent, que no patrocina ni respalda el proyecto.
- El recuento de parametros de 31B procede del identificador del modelo base y no ha sido verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- El repositorio tiene un volumen de descargas bajo (92) y cero likes, lo que sugiere poca validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Detalles de evaluacion: `BENCHMARKS.md` en el repositorio de Hugging Face
- Assets del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
