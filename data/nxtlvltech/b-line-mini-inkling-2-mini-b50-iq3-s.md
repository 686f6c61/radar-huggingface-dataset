# nxtlvltech/B-Line-Mini-Inkling-2-Mini-B50-IQ3-S

## Resumen

B-Line-Mini-Inkling-2-Mini-B50-IQ3-S es un pack de cuantizacion publicado por nxtlvltech (Mark Abass) sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer con arquitectura de bucle (looped transformer) de 26,4 mil millones de parametros totales y aproximadamente 3 mil millones activos, con 24 capas fisicas que se visitan 48 veces. El pack esta disenado especificamente para ejecutarse en una unica GPU Intel Arc Pro B50 de 16 GB mediante el motor B-Line v1.5.0, construido sobre Xenithium (Apache-2.0).

La propuesta del pack es comprimir los expertos enrutados (MoE) a IQ3_S en las 24 capas, manteniendo el tronco denso en Q8_0 sin perdidas (1,602 GiB) y los controladores de bucle, routers, SConv, AttnRes y normas en BF16/F32 exactos. El resultado ocupa 11,78 GiB de pesos de texto y permite servir hasta 262.144 tokens de contexto con KV cache en int4 y un drafter especulativo DFlare cuantizado a int4, todo dentro de 14,87 GiB de VRAM.

Es relevante porque demuestra una via practica para desplegar un MoE de 26,4B con contexto de 256K en hardware de consumo profesional de gama media (16 GB), con metricas de calidad verificadas frente al tier sin perdidas y velocidades medidas en placa real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con MoE (24 capas fisicas, 48 visitas en bucle) |
| Parametros totales | 26,4B |
| Parametros activos | ~3B |
| Longitud de contexto | Hasta 262.144 tokens (256K) con KV int4 en B50 |
| Tipos de cuantizacion | IQ3_S (expertos enrutados), Q8_0 (tronco denso), BF16/F32 (controladores, routers, normas), int4/int8 para KV cache y drafter |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards por capa) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de bucle: 24 capas fisicas que se ejecutan en 48 visitas, lo que multiplica la profundidad efectiva sin aumentar el numero de parametros almacenados. La componente MoE tiene aproximadamente 3B de parametros activos sobre 26,4B totales. El pack conserva el tronco denso en Q8_0 y los controladores de bucle de rango 64, routers, SConv, AttnRes y normas en BF16/F32 sin tocar, de modo que solo los expertos enrutados se cuantizan.

La cuantizacion IQ3_S se aplica con dithering de signo de cero exacto (±1e-7), lo que produce un SQNR de pesos de entre 16,76 y 17,26 dB. Los tensores se reempaquetan sin perdidas en mosaicos SOA-16 alineados a 32B con LUT BF16 preconvertida y seis operaciones de inversion de signo XOR, con resultado bit-exacto respecto a libggml-base (0,000e+00 de diferencia). El pack incluye un drafter especulativo DFlare en BF16 (0,59 GiB) que se cuantiza a int4 en carga mediante --drafter-int4 1. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento en multiples pasos mediante la estructura de bucle del transformer.
- Ejecucion de MoE con ~3B parametros activos, lo que reduce el coste computacional por token.
- Contexto largo de hasta 256K tokens con KV cache en int4.
- Decodificacion especulativa mediante el drafter DFlare incluido en el pack.
- Ejecucion en GPUs Intel Arc (B50, B60, B70, B580) mediante kernels SYCL/Xe2 ESIMD.
- Soporte de concurrencia: hasta 8 slots simultaneos con contexto de 16K por slot.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno con hasta 256K tokens de contexto, lo que permite mantener historiales largos y documentacion de referencia en el mismo prompt sin truncar.
- Analisis de documentos extensos: con 262.144 tokens de contexto, se pueden procesar informes, contratos o bases de codigo completas en una sola pasada, util para resumenes y extraccion de informacion en entornos con GPU Intel Arc de 16 GB.
- Despliegue en estaciones de trabajo con GPU Intel Arc Pro B50: el pack cabe en 14,87 GiB de VRAM con DFlare y contexto completo, lo que habilita inferencia local en hardware de gama media sin necesidad de GPUs de datacenter.
- Servicio multi-usuario en un solo equipo: la configuracion C=8 con 13,00 GiB de VRAM y 16K de contexto por slot permite atender hasta ocho sesiones concurrentes en una B50, adecuado para equipos pequenos o prototipos internos.
- Generacion de texto en tiempo real: las velocidades medidas en B70 (43,48 tok/s en modo plain, 50,06 tok/s con DFlare-i4 a T=1.0) son suficientes para aplicaciones interactivas de chat y autocompletado.
- Evaluacion e investigacion de arquitecturas looped transformer: el pack permite reproducir el modelo base con calidad cercana al tier sin perdidas (Top-5 KL de 0,07794 en int8 y 0,10344 en int4) para experimentos de investigacion sobre MoE y bucle.
- Integracion en pipelines de generacion por lotes: el prefill de 4K a 1.190,5 tok/s y la concurrencia de 129,50 tok/s agregados con C=8 lo hacen viable para procesamiento por lotes de textos en ingles.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Top-5 KL vs Tier-1 (KV int8) | 0,07794 |
| Perplejidad (KV int8) | 4,2147 |
| Top-1 (KV int8) | 93,80% |
| Rubrica determinista (KV int8) | 5/5 |
| Top-5 KL vs Tier-1 (256K, KV int4) | 0,10344 |
| Perplejidad (256K, KV int4) | 4,1892 |
| Top-1 (256K, KV int4) | 92,64% |
| Rubrica determinista (256K, KV int4) | 5/5 |
| Plain vs DFlare (bit-exact) | 3/3 |
| Velocidad plain, 1x B70, T=1.0 | 43,48 tok/s |
| Velocidad plain, 1x B70, T=0.0 | 43,60 tok/s |
| Velocidad DFlare-i4, 1x B70, T=1.0 | 50,06 tok/s |
| Velocidad DFlare-i4, 1x B70, T=0.0 | 54,15 tok/s |
| Prefill 4K, 1x B70 | 1.190,5 tok/s (95,4% del baseline T1) |
| Concurrencia C=8, 1x B70 | 129,50 tok/s agregados (+34,7%) |

Las metricas de calidad se midieron sobre un corpus de 2.065 tokens en cinco dominios frente al tier sin perdidas. Las velocidades se midieron en placa real sobre una Intel Arc Pro B70 (608 GB/s) con B-Line v1.5.0 y Copy Lookup desactivado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,43 GiB en modo plain; 14,87 GiB con DFlare (--drafter-int4 1) a 256K de contexto con KV int4; 13,00 GiB con C=8 y contexto de 16K por slot.
- GPU objetivo: 1x Intel Arc Pro B50 (16 GB). El pack tambien es compatible con Intel Arc B60, B70 y B580 segun las etiquetas del autor, aunque el tier-2 esta dimensionado para B50.
- Cabe en GPU de consumo: si, en Intel Arc Pro B50 (16 GB) y superiores con margen bajo el limite de seguridad de 15,2 GiB.
- Opciones de despliegue: B-Line v1.5.0 (bline-server), construido sobre Xenithium; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medidos en B70 con 43,48 tok/s (plain) y 50,06 tok/s (DFlare-i4) a T=1.0; el rendimiento en B50 y B580 escala con el ancho de banda de memoria de la tarjeta.
- Integridad: el pack incluye SHA256SUMS para verificar todos los shards antes de servir.

## Comparativa con modelos similares

| Pack | Tamano texto | Receta de expertos | KL (int8/int4) | GPU objetivo | VRAM pico | Velocidad (1x B70) |
|---|---:|---|---:|---|---|---|
| Inkling-2-Mini NVFP4-MXFP8-Q8 | 16,20 GiB | L0..19 NVFP4 + L20..23 MXFP8 | 0,0003 / 0,0025 | B70 (32 GB) / B60 (24 GB) | 18,03 GiB (32K int8) | 77,5-81,0 tok/s T=1.0 |
| B50 IQ3_S (este pack) | 11,78 GiB | 24L IQ3_S | 0,078 / 0,103 | B50 (16 GB) | 14,87 GiB (256K int4) | 50,1 tok/s T=1.0 |
| B580 IQ2_S Mix | 9,84 GiB | 6L IQ3_S + 18L IQ2_S | 0,115 / 0,135 | B580 (12 GB) | 11,18 GiB (32K) | 63,85 tok/s T=1.0 |
| B580 IQ2_S | 9,19 GiB | 24L IQ2_S | 0,128 / 0,157 | B580 (12 GB) | 11,22 GiB (128K int4) | 51,2 tok/s T=1.0 |

Los cuatro packs comparten el mismo tronco Q8_0 sin perdidas y se diferencian en la receta de cuantizacion de expertos y la GPU objetivo. Este pack (B50 IQ3_S) es el intermedio en tamano y el unico dimensionado para 256K de contexto en 16 GB. La comparativa con modelos externos al ecosistema Inkling no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El pack solo soporta ingles (en); no se documentan otros idiomas.
- La cuantizacion IQ3_S introduce perdida de calidad medible: Top-5 KL de 0,07794 en int8 y 0,10344 en int4, con Top-1 de 92,64% a 256K, frente a 0,0003/0,0025 del tier NVFP4-MXFP8.
- Requiere el motor B-Line v1.5.0 y kernels SYCL/Xe2 ESIMD; no es portable a CUDA ni a otras GPU sin reconversion.
- La VRAM pico (14,87 GiB) queda muy cerca del limite de 16 GB de la B50; no hay margen para otras cargas en la misma GPU.
- El rendimiento en B50 y B580 es inferior al medido en B70, ya que escala con el ancho de banda de memoria.
- No se documentan sesgos conocidos, riesgo de alucinacion, soporte de tool calling ni capacidades de agentes en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar los terminos del modelo base thinkingmachines/Inkling-2-Mini y del motor Xenithium antes de produccion.
- El pack se publico en diciembre de 2026 con 0 descargas y 0 likes; no hay validacion de la comunidad fuera de las metricas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/B-Line-Mini-Inkling-2-Mini-B50-IQ3-S
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor B-Line: https://github.com/nxtlvlyt/b-line
- Tier NVFP4-MXFP8-Q8: https://huggingface.co/nxtlvltech/Inkling-2-Mini-B-Line-NVFP4-MXFP8-Q8
- Tier B580 IQ2_S Mix: https://huggingface.co/nxtlvltech/Inkling-2-Mini-B-Line-B580-IQ2S-Mix
- Tier B580 IQ2_S: https://huggingface.co/nxtlvltech/Inkling-2-Mini-B-Line-B580-IQ2S
