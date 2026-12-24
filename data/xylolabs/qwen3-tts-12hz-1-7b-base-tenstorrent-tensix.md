# Xylolabs/Qwen3-TTS-12Hz-1.7B-Base-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3-TTS-12Hz-1.7B-Base-Tenstorrent-Tensix es una cuantizacion del modelo de sintesis de voz Qwen/Qwen3-TTS-12Hz-1.7B-Base de Qwen, adaptada para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole) mediante tensores empaquetados en formato TT-NN y cuantizacion en coma flotante de bloque (block floating point). El modelo se publica en dos variantes: `bfp4-packed` (1990,90 MiB) con pesos bfloat4_b en atencion y MLP del modulo Talker, y `bfp8-packed` (2662,90 MiB) con bfloat8_b en Talker, predictor de codigos y decoder de voz.

El problema que resuelve es la inferencia de TTS de 1,7B de parametros en hardware no convencional (NPU Tenstorrent) sin depender de GPUs, con un peso total del repositorio de 3,6 GB. Es relevante porque demuestra la viabilidad de cuantizacion agresiva en grillas BFP especificas de Tensix y aporta una via de despliegue alternativa para TTS sobre arquitecturas de bajo consumo: en Blackhole p300c se miden 35,0 W de potencia de chip en `bfp4-packed`.

La model card no aporta informacion sobre la arquitectura interna, los datos de entrenamiento, los idiomas o los benchmarks de calidad del modelo base, por lo que esos apartados quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de sintesis de voz Qwen3-TTS-12Hz; weights empaquetados en Tensix tiles TT-NN) |
| Parametros totales | 1,7B (segun identificador del modelo base; no confirmado en la model card) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b, bfloat8_b, bf16 (mixta por capas); block floating point GPTQ |
| Idiomas soportados | no disponibles (la model card indica `--language NAME`, por defecto automatico; la calibracion GPTQ de `bfp4-packed` usa texto en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`) |
| Variantes y tamano | `bfp4-packed`: 1990,90 MiB; `bfp8-packed`: 2662,90 MiB |
| Hardware objetivo | Tenstorrent Tensix (Blackhole p300c, Wormhole) via tt-metal, ttNN, tt-forge |
| Repo total | 3,6 GB |
| Numero de tensores | 976 por carpeta (verificado con `check --host`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion (RLHF/DPO) del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base. La model card de esta cuantizacion solo detalla la organizacion de los pesos: el modulo Talker (atencion y MLP) se cuantiza a bfloat4_b en `bfp4-packed` y a bfloat8_b en `bfp8-packed`; el predictor de codigos y el decoder de voz se cuantizan a bfloat8_b en ambas variantes; las cabeceras, la proyeccion de texto, el codificador de altavoz y el resto de capas permanecen en bf16.

La innovacion tecnica destacable es el uso de cuantizacion GPTQ sobre grillas de block floating point nativas de Tensix (bfloat4_b y bfloat8_b), empaquetando los pesos en tiles TT-NN cargables directamente por `tensix-runner` (v0.2.0 o superior) o desempaquetables con `tensix-bfp-gptq`. La calibracion GPTQ de la variante de 4 bits se realizo con texto en ingles, lo que puede introducir sesgo en modelos multilingues. El comando `check --host` verifica la lectura de los 976 tensores de cada carpeta sobre sus grillas BFP/bf16.

## Capacidades

- Sintesis de voz (text-to-speech) condicionada por audio de referencia y su transcripcion (`--ref-audio`, `--ref-text`), lo que permite clonacion o transferencia de estilo de voz.
- Generacion de voz con seleccion de idioma mediante `--language NAME` (por defecto, deteccion automatica).
- Inferencia en hardware Tenstorrent Tensix (Blackhole p300c, Wormhole) en modo eager.
- Ejecucion en dos precisiones seleccionables (`bfp4-packed` y `bfp8-packed`) con distinto compromiso de tamano.
- Sin datos sobre soporte de tool calling, agentes, vision, audio de entrada salvo la referencia, ni modo de razonamiento.

## Casos de uso

- Narracion de contenidos en entornos sin GPU: el modelo sintetiza voz a partir de texto y una referencia, ejecutandose en Blackhole p300c con 35 W de chip, lo que encaja en servidores edge o estaciones de bajo consumo.
- Generacion de audiolibros y articulos: con `bfp4-packed` (1990,90 MiB) el modelo cabe en memoria reducida de un acelerador Tensix y permite lotes de sintesis sin depender de CUDA.
- Clonacion de voz para doblaje o locucion personalizada: la interfaz acepta `--ref-audio` y `--ref-text`, de modo que se puede fijar el timbre del hablante de referencia en cada llamada.
- Integracion en pipelines de accesibilidad: conversion de texto a voz en aplicaciones de lectura para personas con discapacidad visual desplegadas sobre hardware Tenstorrent existente.
- Evaluacion de plataformas Tensix para TTS: el repo incluye dos carpetas (`bfp4-packed` y `bfp8-packed`) para comparar latencia, potencia y calidad en Blackhole p300c dentro de un mismo flujo de trabajo.
- Prototipado de asistentes de voz en off-premise con requisitos de soberania de hardware: al no requerir GPU NVIDIA, se puede montar sobre clústeres Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (WER, MOS, etc.) en la informacion disponible. La model card si aporta metricas de inferencia en un chip Tenstorrent Blackhole p300c, mediante `tensix-runner speak` en modo eager, 4 frases en ingles, seed 0 y valores por defecto; segunda pasada en caliente, sin contar la carga de pesos:

| Variante | Modo | RTF en caliente | Primer audio (s) | Audio generado (s) | Potencia de chip (W) |
|---|---|---:|---:|---:|---:|
| `bfp4-packed` | eager | 1,5419 | 6,78 | 17,60 | 35,0 |
| `bfp8-packed` | eager | 1,5432 | 6,60 | 17,12 | 34,6 |

Nota tecnica: un RTF superior a 1,0 indica que el tiempo de computo supera al tiempo de audio generado; ambos formatos estan en torno a 1,54, practicamente empatados. No hay tabla comparativa frente a modelos similares en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo exclusivo: aceleradores Tenstorrent Tensix (Blackhole p300c y Wormhole) con tt-metal, ttNN y tt-forge; las metricas publicadas son sobre un unico chip Blackhole p300c.
- Memoria de pesos: `bfp4-packed` 1990,90 MiB y `bfp8-packed` 2662,90 MiB; el repositorio completo ocupa 3,6 GB.
- No cabe en GPU consumer (RTX 4090, etc.) con los pesos empaquetados en tiles Tensix; requeriria desempaquetado con `tensix-bfp-gptq`, sin documentacion de despliegue en CUDA en la informacion disponible.
- Despliegue: `tensix-runner` v0.2.0 o superior (`tensix-runner speak ... [--language NAME]`); descarga con `hf download ... --include "bfp4-packed/*"`.
- Rendimiento medido: RTF en caliente de 1,5419 (`bfp4-packed`) y 1,5432 (`bfp8-packed`); primer audio a 6,78 s y 6,60 s respectivamente; 35,0 W y 34,6 W de chip.
- No hay datos de throughput, latencia por token ni opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) documentadas para esta cuantizacion.

## Comparativa con modelos similares

No disponible. La model card no compara esta cuantizacion con otras alternativas de TTS de tamano similar ni con otras cuantizaciones del mismo modelo base; la unica comparacion interna es entre `bfp4-packed` y `bfp8-packed`.

## Limitaciones y advertencias

- Sesgos conocidos no documentados; la calibracion GPTQ de `bfp4-packed` se realizo con texto en ingles, lo que puede afectar a la calidad en otros idiomas.
- Riesgo de alucinacion y artefactos de audio no evaluado en la model card; no hay metricas de calidad (MOS, WER, inteligibilidad) publicadas.
- Idiomas: no se listan idiomas soportados; el parametro `--language` existe, pero el conjunto exacto y su calidad no estan documentados.
- Restriccion de hardware fuerte: los pesos estan empaquetados en tiles Tensix TT-NN y no son directamente utilizables en CUDA ni en CPU; solo se ejecutan en Tenstorrent Tensix via `tensix-runner`.
- RTF cercano a 1,54 en Blackhole p300c: la generacion es mas lenta que tiempo real en el setup medido, lo que limita usos interactivos y requiere planificacion de capacidad.
- Licencia Apache 2.0; el base_model Qwen/Qwen3-TTS-12Hz-1.7B-Base se referencia en el commit `fd4b254389122332181a7c3db7f27e918eec64e3` y los cambios se detallan en `NOTICE`; conviene revisar condiciones del modelo base.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repositorio sin descargas ni likes registrados en el momento de redaccion (0 y 0) y creado el 2026-12-06, lo que indica bajo uso comunitario y ausencia de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Commit del base model referenciado: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base/tree/fd4b254389122332181a7c3db7f27e918eec64e3
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-tts-12hz-1.7b-base-tenstorrent-tensix/
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
