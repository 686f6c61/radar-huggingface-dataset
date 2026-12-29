# Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix

## Resumen

Nanbeige4.3-3B-Tenstorrent-Tensix es una exportacion cuantizada del modelo Nanbeige4.3-3B de Nanbeige, preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El repositorio incluye dos builds en el formato de coma flotante en bloque propietario de Tenstorrent: BFP8-packed (5,406 GB) y BFP4-packed (4,316 GB). El problema que resuelve es disponer de pesos listos para el stack `ttnn`/`tensix-runner` sin necesidad de convertir el checkpoint original en tiempo de ejecucion.

El modelo base es un transformer de 3.000 millones de parametros, con licencia Apache 2.0, orientado a generacion de texto. Esta ficha cubre la variante cuantizada: la arquitectura, el entrenamiento y las capacidades heredadas corresponden al modelo upstream Nanbeige4.3-3B, mientras que la informacion especifica de esta exportacion se centra en la precision numerica, el tamano de los ficheros y las metricas de rendimiento y fidelidad en hardware Blackhole.

La relevancia actual es acotada pero clara: es una de las pocas exportaciones publicas de un modelo de 3B para el ecosistema Tenstorrent con datos medidos de KL divergence frente al modelo original, lo que permite cuantificar el coste de precision de BFP4 frente a BFP8 antes de desplegar en produccion sobre silicio no NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Nanbeige4.3-3B; detalles finos no disponibles en esta ficha) |
| Parametros totales | 3B (segun denominacion del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8-packed y BFP4-packed (formato en bloque de Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp8-packed/` y `bfp4-packed/`, consumibles con `tensix-runner`; libreria declarada `transformers` |
| Tamano del repositorio | 9,7 GB |
| Revision upstream | 2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12 |

## Arquitectura y entrenamiento

No se publica en esta model card informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Todos esos datos corresponden al modelo base Nanbeige/Nanbeige4.3-3B y deben consultarse en su model card upstream.

La innovacion tecnica de esta exportacion es la cuantizacion en formato de coma flotante en bloque (BFP, block floating point) propia de Tenstorrent, con dos niveles de precision. Los pesos se empaquetan en carpetas especificas (`bfp8-packed/` y `bfp4-packed/`) y se ejecutan mediante el runner `tensix-runner` junto con los kernels `tensix-kernels` (version v0.4.0 en el ejemplo de arranque). La primera ejecucion compila los kernels y tarda mas. La model card reporta el coste de la cuantizacion medido como KL divergence frente al checkpoint de origen: 0,006692 de KL media en BFP8 y 0,110068 en BFP4, con un 97,10 % de coincidencia top-1 en WikiText-2 para BFP8 y un 85,30 % para BFP4.

## Capacidades

- Generacion de texto autonoma o condicionada por prompt.
- Modo conversacional (se reportan metricas especificas de "Chat KL" y "top-1" conversacional).
- Razonamiento y generacion de codigo: capacidad heredada del modelo base; no se detalla en esta ficha.
- Capacidad multilingue: no especificada en esta model card; debe consultarse el modelo base.
- Ejecucion en hardware Tenstorrent Tensix via `tensix-runner`, con soporte de traceado de ejecucion (`--trace`).
- Compatible con la libreria `transformers` segun los tags del repositorio (la inferencia real se realiza con `tensix-runner`).
- No se documentan tool calling, function calling, capacidades de agente ni vision en esta model card.

## Casos de uso

- Prototipado en hardware Tenstorrent Blackhole: validar el pipeline completo (`hf download` + `tensix-runner run`) con un modelo de 3B antes de escalar a modelos mayores del Model Zoo.
- Evaluacion de precision numerica BFP8 frente a BFP4: el repositorio incluye CSV con KL divergence por tamano de fichero (`accuracy-by-size.csv`) y graficas de KL media y acuerdo top-1, utiles para decidir el build en funcion de la tolerancia a degradacion.
- Servicio de generacion de texto en produccion sobre QuietBox 2: con el build BFP8-packed en 2 chips se miden 85,2 tok/s en decode (tg128) y 4.717 tok/s en prefill (pp512).
- Inferencia en cluster con tensor parallelism (TP2/TP4): el repo documenta escalado a 2 y 4 chips, permitiendo servir peticiones concurrentes con mayor throughput agregado.
- Entornos de investigacion academica o interna con presupuesto de contexto moderado: el modelo de 3B en BFP8-packed ocupa solo 5,4 GB empaquetados, encajando en una sola tarjeta Blackhole p300c.
- Integracion en pipelines de generacion de texto con licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin obligaciones de copyleft, siempre que se cumplan los avisos de NOTICE y la licencia del modelo upstream.
- Benchmark de referencia en hardware Tenstorrent: los datos de pp512, tg128 y julios por token documentados permiten comparar entre configuraciones (1, 2 y 4 chips) antes de aprovisionar.

## Benchmarks y rendimiento

Metricas de fidelidad reportadas en la model card (KL divergence y coincidencia top-1 frente al checkpoint de origen):

| Build | Tamano empaquetado | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BFP8-packed | 5,406 GB | 0,008688 | 97,10 % | 0,003542 | 97,91 % | 0,007847 | 97,07 % | 0,006692 |
| BFP4-packed | 4,316 GB | 0,130402 | 85,30 % | 0,072286 | 89,56 % | 0,127517 | 85,68 % | 0,110068 |

Rendimiento en QuietBox 2 (Blackhole p300c, batch 1, `ttnn 0.83.0`, `--kernels`, media de 3 ejecuciones):

| Build | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | Vatios | J/tok | Greedy-32 | PCC minima por capa |
|---|---:|---:|---:|---:|---:|---:|---|---:|
| bfp4-packed | 1 | 3.297 | 67,1 | 56,7 | 78,1 | 1,11 | 32/32 | 0,99999 |
| bfp4-packed | 2 (TP2) | 3.934 | 86,8 | 70,5 | 140,5 | 1,35 | 31+1/32 | 0,99999 |
| bfp4-packed | 4 (TP4) | 6.373 | 104,9 | 89,3 | 229,0 | 1,99 | 30+2/32 | 0,99999 |
| bfp8-packed | 1 | 2.813 | 54,2 | 47,5 | 76,9 | 1,38 | 31+1/32 | 0,99998 |
| bfp8-packed | 2 (TP2) | 4.717 | 85,2 | 73,1 | 140,4 | 1,59 | 32/32 | 0,99999 |
| bfp8-packed | 4 (TP4) | 4.477 | 87,8 | 77,1 | 233,0 | 2,34 | 32/32 | 0,99999 |

Otros datos de la model card: BFP4 descodifica un 19-24 % mas rapido que BFP8, a cambio de una KL de 0,11 frente a 0,0067.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware especifico: aceleradores Tenstorrent Tensix; las pruebas oficiales se hicieron en Blackhole p300c (QuietBox 2). Compatibilidad con Wormhole no se documenta explicitamente en esta ficha.
- No es ejecutable en GPU NVIDIA, AMD ni Apple Silicon: para esos destinos existen builds alternativos publicados por el mismo autor (GGUF, NVFP4, MLX 8/6/4-bit).
- Memoria: BFP8-packed ocupa 5,406 GB empaquetados y BFP4-packed 4,316 GB, ambos aptos para un solo chip p300c.
- Escalado multi-chip: TP2 y TP4 documentados con 2 y 4 chips.
- Despliegue: `tensix-runner` (GitHub XylolabsInc/tensix-runner) con `tensix-kernels` v0.4.0; los pesos se descargan con `hf download --include "bfp8-packed/*"`.
- Latencia/throughput: ver tabla de benchmarks (tg128 d0 y d4096 en tok/s; pp512 en tok/s).
- Eficiencia energetica: entre 1,11 y 2,34 J/tok segun build y numero de chips.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Soporte hardware | Fidelidad vs original |
|---|---|---|---|---|---|---|
| Nanbeige4.3-3B-Tenstorrent-Tensix (BFP8) | 3B | BFP8 | no disponible | Apache 2.0 | Tenstorrent Tensix | KL 0,0067 (media) |
| Nanbeige4.3-3B-Tenstorrent-Tensix (BFP4) | 3B | BFP4 | no disponible | Apache 2.0 | Tenstorrent Tensix | KL 0,11 (media) |
| Nanbeige/Nanbeige4.3-3B (upstream) | 3B | FP16/BF16 (original) | no disponible | Apache 2.0 | GPU/CPU genericos | referencia |
| Xylolabs Nanbeige4.3-3B-GGUF | 3B | GGUF (varias) | no disponible | Apache 2.0 | CPU/GPU | no disponible |
| Xylolabs Nanbeige4.3-3B-NVFP4 | 3B | NVFP4 | no disponible | Apache 2.0 | NVIDIA Blackwell | no disponible |
| Xylolabs Nanbeige4.3-3B-MLX-8/6/4-bit | 3B | MLX entero | no disponible | Apache 2.0 | Apple Silicon | no disponible |

La comparativa de rendimiento entre los distintos formatos no esta disponible en la documentacion accesible; solo se comparan entre si los dos builds Tenstorrent.

## Limitaciones y advertencias

- Solo ejecutable en hardware Tenstorrent Tensix; no es portable a GPU ni a CPU con el mismo checkpoint.
- El build BFP4 reduce el tamano un 20 % (4,316 GB frente a 5,406 GB) a costa de una KL media 16 veces mayor (0,11 frente a 0,0067) y de una coincidencia top-1 de 85,30 % frente a 97,10 % en WikiText-2.
- Requiere compilar kernels en la primera ejecucion, lo que aumenta el tiempo de arranque.
- Requiere la herramienta `tensix-runner` y `tensix-kernels` (v0.4.0 en el ejemplo); cambios de version pueden romper compatibilidad.
- No se documenta la longitud de contexto, los idiomas soportados ni el rendimiento en benchmarks estandar.
- Riesgo de alucinacion y sesgos: no evaluados en esta ficha; deben asumirse los del modelo base Nanbeige4.3-3B.
- Licencia Apache 2.0, permisiva para uso comercial; revisar NOTICE y LICENSE del repositorio.
- Aviso de marcas: el proyecto es comunitario, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de redactar la ficha; madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision upstream usada: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-tenstorrent-tensix/
- Formatos alternativos:
  - https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
  - https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
  - https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
  - https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
  - https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
