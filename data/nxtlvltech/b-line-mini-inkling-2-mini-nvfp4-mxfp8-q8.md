# nxtlvltech/B-Line-Mini-Inkling-2-Mini-NVFP4-MXFP8-Q8

## Resumen

B-Line-Mini-Inkling-2-Mini-NVFP4-MXFP8-Q8 es un empaquetado cuantizado del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario `nxtlvltech` (Mark Abass) bajo licencia Apache-2.0. Se trata de un transformer con arquitectura de bucle (looped transformer): 26,4B parametros totales con aproximadamente 3B activos, 24 capas fisicas que se recorren 48 veces a traves de 3 bucles de razonamiento, lo que lo situa en la categoria de modelos MoE grandes con activacion reducida.

El pack esta disenado para inferencia nativa en C++/SYCL mediante el motor B-Line v1.5.0 (construido sobre Xenithium de Niluthon), con hardware objetivo Intel Arc Pro B70 (32 GB), Arc Pro B60 (24 GB) o iGPU Panther Lake de 32-64 GB. La propuesta tecnica es conservar bit-exactos los shards de expertos MoE (20 capas en NVFP4 nativo y 4 en MXFP8 nativo) y comprimir el tronco denso en Q8_0 con proteccion de canales atipicos, logrando un tamano de 16,20 GiB con una perdida de calidad medida de KL 0,00032 con KV int8.

Su relevancia radica en que demuestra una via de cuantizacion casi sin perdida para modelos MoE de gran tamano sobre aceleradores Intel, con metricas de rendimiento verificadas (77,5-81,0 tok/s en generacion y 2.206 tok/s de prefill a 4K) y una comparativa publicada de cuatro niveles de cuantizacion para distintas gamas de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE (24 capas fisicas, 48 visitas en 3 bucles de razonamiento) |
| Parametros totales | 26,4B |
| Parametros activos | ~3B |
| Longitud de contexto | Hasta 32K por defecto (configuracion de ejemplo); el pack soporta 128K-256K con KV int4 segun la model card |
| Tipos de cuantizacion | NVFP4 (expertos L00-L19), MXFP8 (expertos L20-L23), Q8_0 block-32 (tronco denso), BF16/F32 exacto (controladores de bucle, routers, SConv, AttnRes, normas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (trunk.safetensors, expertos por capa, mtp/dflare.safetensors, vision.safetensors) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de transformer con bucles recurrentes: 24 capas fisicas se ejecutan 48 veces organizadas en 3 bucles de razonamiento, con controladores de bucle de rango 64 (`Inkling2MessageController`) que permanecen en BF16/F32 exacto en este pack. La mezcla de expertos (MoE) se distribuye en 24 shards por capa, todos preservados bit-exactos respecto al modelo original: las capas L00-L19 en NVFP4 nativo y L20-L23 en MXFP8 nativo, sumando 14,594 GiB.

El tronco denso (proyecciones de atencion, embeddings, `lm_head` y proyecciones densas) se ha empaquetado en Q8_0 con bloques de 32 y proteccion de 43 canales atipicos, alcanzando un SQNR minimo de 43,00 dB y medio de 44,96 dB. La model card no detalla el dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO al modelo base. Como innovaciones tecnicas destacables del pack, se incluye un drafter especulativo bit-exacto en BF16 (`mtp/dflare.safetensors`, 0,59 GiB) que comparte `Model::lm_head` en tiempo de ejecucion para ahorrar 463 MiB de VRAM, y un codificador de vision tambien en BF16 (0,59 GiB).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-paso mediante los 3 bucles recurrentes internos del transformer.
- Capacidades de vision segun la etiqueta `vision` y el archivo `vision.safetensors` incluido.
- Decodificacion especulativa mediante el drafter DFlare incluido (profundidad 5-7).
- Soporte de contexto largo (hasta 128K-256K con KV int4, segun la model card).
- Ejecucion concurrente con multiples slots (`--slots 8`, contexto 16K).
- Inferencia nativa en C++/SYCL sobre hardware Intel Arc.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Atencion al cliente en ingles: el modelo gestiona conversaciones multi-turno con hasta 32K de contexto por defecto (ampliable a 128K con KV int4), adecuado para historiales largos de soporte tecnico o comercial.
- Asistente de razonamiento en local sobre GPU Intel: con ~3B parametros activos y 77-81 tok/s en una Arc Pro B70, es viable como asistente personal o de equipo sin depender de la nube.
- Generacion de codigo en entornos con hardware Intel: el modelo puede desplegarse en estaciones con Arc Pro B60/B70 y servir como copiloto local mediante el servidor B-Line (`bline-server`).
- Procesamiento de documentos con vision: el codificador de vision BF16 incluido permite analizar imagenes junto con texto en pipelines de extraccion de informacion.
- Servicio multiusuario de baja latencia: con `--slots 8` y contexto de 16K se alcanzan 142-145 tok/s agregados, adecuado para equipos pequenos (hasta 8 usuarios concurrentes) en una unica GPU.
- Evaluacion de cuantizacion en produccion: el pack sirve como referencia Tier-1 lossless (KL 0,00032 con KV int8) para comparar otras recetas de cuantizacion sobre el mismo modelo base.
- Despliegue en iGPU Panther Lake: con 32-64 GB de memoria unificada, el modelo cabe en portatiles o mini-PC con Arc B390 para inferencia on-device.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Top-5 KL vs referencia (`--kv int8`) | 0,00032 |
| Top-5 KL vs referencia (`--kv int4`) | 0,00253 |
| Perplejidad de referencia | 4,1529 (corpus de 2.065 tokens, 5 dominios) |
| Rubrica greedy determinista | 5/5 |
| Generacion `T=1.0, top_p=0.95` (1x B70, DFlare) | 77,5-81,0 tok/s |
| Generacion greedy `T=0.0` (1x B70, DFlare) | 89,6 tok/s (vs. 84,7 tok/s de vLLM Python) |
| Generacion sin drafter (Plain) | 54,41 tok/s (`T=1.0`) / 54,65 tok/s (greedy) |
| Prefill 4K | 2.206 tok/s |
| Prefill 32K | 1.930-1.966 tok/s |
| Prefill 128K | 1.230 tok/s |
| Concurrencia C=8 (ctx 16K) | 142,2 tok/s wall / 144,7 tok/s sum (`T=1.0`) |
| SQNR del tronco Q8_0 | Min. 43,00 dB / medio 44,96 dB |
| KL de expertos MoE | 0,0000 (bit-exacto) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18,03 GiB en pico con DFlare y contexto de 32K en KV int8; 16,20 GiB de pesos en disco.
- GPU objetivo: 1x Intel Arc Pro B70 (32 GB) o 1x Intel Arc Pro B60 (24 GB); tambien iGPU Panther Lake Arc B390 con 32-64 GB.
- No cabe en GPU consumer de NVIDIA/AMD con 12-16 GB; el pack esta orientado exclusivamente a hardware Intel Arc con SYCL.
- Opciones de despliegue: motor B-Line v1.5.0 (`bline-server`) con inferencia nativa C++/SYCL; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Configuracion recomendada: `--tp 1 --card 0 --kv int8 --context 32768 --slots 1 --graphs 1 --drafter 1`.
- Para 128K-256K o B60 (24 GB), usar `--kv int4`; para 8 usuarios concurrentes, `--slots 8 --drafter 0`.
- Latencia y throughput: ver seccion de benchmarks (medidos en 1x Arc Pro B70 con 608 GB/s de ancho de banda).

## Comparativa con modelos similares

| Pack | Tamano en texto | Receta de expertos | KL nativo (int8/int4) | GPU objetivo | VRAM pico | Velocidad (1x B70) |
|---|---|---|---|---|---|---|
| Este pack (NVFP4+MXFP8+Q8) | 16,20 GiB | L0-19 NVFP4 + L20-23 MXFP8 | 0,0003 / 0,0025 | B70 32 GB / B60 24 GB | 18,03 GiB (32K int8) | 77,5-81,0 tok/s `T=1.0` |
| B-Line B50 IQ3S | 11,78 GiB | 24L IQ3_S | 0,078 / 0,103 | Arc Pro B50 16 GB | 14,87 GiB (256K int4) | 50,1 tok/s `T=1.0` |
| B-Line B580 IQ2S-Mix | 9,84 GiB | 6L IQ3_S + 18L IQ2_S | 0,115 / 0,135 | Arc B580 12 GB | 11,18 GiB (32K int8) | 63,85 tok/s `T=1.0` |
| B-Line B580 IQ2S | 9,19 GiB | 24L IQ2_S | 0,128 / 0,157 | Arc B580 12 GB | 11,22 GiB (128K int4) | 51,2 tok/s `T=1.0` |

Los cuatro packs comparten el mismo modelo base (Inkling-2-Mini, 26,4B/3B activos) y la misma licencia Apache-2.0; la diferencia esta en el equilibrio entre fidelidad (KL), tamano y GPU objetivo. Este pack es el de mayor calidad y el unico con expertos bit-exactos, pero exige 24-32 GB de VRAM. No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay datos de rendimiento multilingue.
- El pack esta disenado exclusivamente para el motor B-Line v1.5.0 y hardware Intel Arc con SYCL; no es directamente usable en vLLM, llama.cpp u otros runners.
- Las metricas de KL y SQNR proceden del autor del pack; no se han verificado de forma independiente en la informacion disponible.
- No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) que permitan comparar calidad con otros modelos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de factualidad.
- El modelo base no detalla su dataset de entrenamiento ni si recibio RLHF/DPO, lo que limita la evaluacion de sesgos.
- El uso de KV int4 (necesario para 128K-256K o B60) degrada la calidad (KL 0,00253 frente a 0,00032 con int8).
- La licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` deben verificarse en su propia model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un pack reciente (creado el 23 de diciembre de 2026) sin validacion de la comunidad.

## Enlaces

- Hugging Face del pack: https://huggingface.co/nxtlvltech/B-Line-Mini-Inkling-2-Mini-NVFP4-MXFP8-Q8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor B-Line: https://github.com/nxtlvlyt/b-line
- Packs hermanos: https://huggingface.co/nxtlvltech/Inkling-2-Mini-B-Line-NVFP4-MXFP8-Q8, https://huggingface.co/nxtlvltech/Inkling-2-Mini-B-Line-B50-IQ3S, https://huggingface.co/nxtlvltech/Inkling-2-Mini-B-Line-B580-IQ2S-Mix, https://huggingface.co/nxtlvltech/Inkling-2-Mini-B-Line-B580-IQ2S
