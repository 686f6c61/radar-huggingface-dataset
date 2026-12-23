# nxtlvltech/Muse-Glimmer-1.5-30B-B-Line

## Resumen

Muse-Glimmer-1.5-30B B-Line es un paquete de cuantizaciones, adaptadores y complementos opcionales publicado por nxtlvltech sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`, un transformer denso de 30.000 millones de parametros con 52 capas (39 de ventana deslizante de 2048 tokens y 13 capas globales NoPE) y una ventana de contexto nativa de 1 millon de tokens. El repositorio no contiene un modelo nuevo, sino un conjunto de artefactos derivados: packs cuantizados en 4 y 8 bits, una torre de vision ViT-G/14, un borrador de decodificacion especulativa de pesos completos (`DBlaze-P8`) y un adaptador de atencion dispersa (`KVQSA-13Global`) para contexto largo.

El objetivo declarado es el despliegue local de un modelo multimodal de 30B en GPU Intel Arc Pro B70 (32 GB) y B60 (24 GB) mediante el runtime B-Line (v1.5.0/v1.5.1+), con rutas SYCL y cuantizacion mixta de precision. La relevancia practica esta en las cifras de rendimiento que el autor reporta: hasta 3.930 tok/s de prefill a 32K en 2x B70 y 101,74 tok/s (T=1.0) con 1M de contexto en una sola B70 usando el adaptador KVQSA.

La licencia es Apache-2.0 y el unico idioma declarado es ingles. El repositorio ocupa 93,3 GB, por lo que la descarga debe hacerse por subcarpetas con `hf download --include "<subcarpeta>/*"`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text); 52 capas: 39 de ventana deslizante de 2048 tokens + 13 capas globales NoPE |
| Parametros totales | 30B (modelo base); el borrador `DBlaze-P8` anade 2,77B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens nativo; atencion dispersa KVQSA sobre las 13 capas globales |
| Tipos de cuantizacion | `W4-g32` (int4_asym_g32), `QAT-g256` (INT4 QAT oficial de Meta), `IQ4-XS`, `Mix-A18` (5,215 bpw), `Mix-B22` (6,268 bpw), `Q8-g128` para la torre de vision, KV en `int4` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 para el borrador `DBlaze-P8`); el repositorio hermano del borrador ofrece GGUF (`bf16`/`q8_0`/`q4_k_m`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B con una mezcla de atencion local y global: 39 capas con ventana deslizante de 2048 tokens y 13 capas globales sin codificacion posicional (NoPE), lo que habilita el contexto nativo de 1M. Sobre esa base, el paquete B-Line aplica cuantizacion post-entrenamiento con metodos de calibracion imatrix (packs `Mix-A18` y `Mix-B22`), una capa QAT INT4 `g256` byte-exacta del autor original sin recuantizacion, y una torre de vision ViT-G/14 de 50 capas en `Q8-g128`.

Los complementos opcionales son tres: `KVQSA-13Global`, un adaptador de atencion dispersa que selecciona los top-512 tokens en las capas globales para sostener 1M de contexto con KV en VRAM o RAM de host; `DBlaze-P8`, un borrador DFlash-2 de 5 capas y 2,77B de parametros entrenados para decodificacion especulativa; y `Engram-L1-Graft-V3`, un injerto de tablas de memoria en la capa 1 (requiere tablas Engram locales de DeepSeek-V4.1 aportadas por el usuario, sin pesos donantes redistribuidos). La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de pensamiento segun la model card del base (etiquetas think).
- Procesamiento de imagen y texto (`image-text-to-text`) mediante la torre ViT-G/14 opcional, con 22/22 aciertos reportados en Q&A visual en TP1, TP2 y TP4.
- Contexto largo real de hasta 1M tokens con el adaptador KVQSA; 8/8 en pruebas NIAH con KV en RAM de host a 960K.
- Decodificacion especulativa con borrador de pesos completos: 6,08 tokens por paso en prosa y +10,4% en chat.
- Mejora de QA factual y de codigo mediante el injerto Engram: +23,81% en Strict EM factual (70,00% a 86,67%) y +76,47% en QA de API de codigo/CAD (28,33% a 50,00%).
- Ejecucion en GPU Intel Arc Pro con SYCL/XMX y reparto multi-GPU (1x, 2x y 4x B70; B60 de 24 GB).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos en local: con 1M de contexto y KVQSA, el modelo puede ingerir contratos, expedientes o bases de codigo completas en una sola pasada sin troceado, manteniendo 101,74 tok/s en una B70.
- Asistente visual sobre capturas y diagramas: la torre ViT-G/14 en Q8 permite Q&A sobre imagenes con 63-85 ms de codificacion en GPU o 2,10 GiB de RAM de host en modo CPU, util en estaciones sin VRAM libre.
- Generacion y revision de codigo con soporte de API: el injerto Engram eleva el QA de APIs de codigo y CAD del 28,33% al 50,00%, adecuado para asistentes de autocompletado y consulta de documentacion tecnica.
- Despliegue en estaciones de trabajo con Intel Arc Pro B60 de 24 GB: el pack `IQ4-XS` (13,81 GiB) deja margen para KV y vision en una unica tarjeta de 24 GB.
- Servicio de chat de baja latencia en 2x o 4x B70: la decodificacion especulativa con `DBlaze-P8` y el overlay QAT alcanzan 243-249 tok/s en 2x y 317,9 tok/s en 4x a T=1.0, apto para atencion al cliente automatizada en ingles.
- Prefill masivo para RAG: 3.930 tok/s de prefill a 32K en 2x B70 permite reindexar o resumir lotes grandes de contexto en pipelines por lotes.
- Evaluacion de cuantizaciones: los packs `Mix-A18` (KL 0,00823, 96,0% top-1) y `Mix-B22` (KL 0,00189, 97,8% top-1) sirven para medir el compromiso precision/velocidad antes de fijar una receta de produccion.

## Benchmarks y rendimiento

Datos reportados por el autor en Intel Arc Pro B70 con `W4-g32` + `QAT-g256` + `DBlaze-P8` y KV `int4`:

| Configuracion | Contexto y KV | T=1.0, p=0.95 (tok/s) | Greedy T=0.0 (tok/s) | NIAH | VRAM pico por tarjeta |
|---|---|---:|---:|:---:|---:|
| 1x B70, 1 slot, KVQSA | 1.000.000 tok en VRAM | 101,74 (+86% vs v1.5.0) | 189,32 | PASS | 21,72-21,85 GiB |
| 1x B70, KV global en RAM de host | 256K | 70,89 | no disponible | no disponible | no disponible |
| 2x B70, 8 x 120K = 960K KV en RAM de host | 960K | 418,73 | 720,39 | 8/8 PASS | 10,59 GiB |

Otras cifras de la model card:

| Metrica | Valor |
|---|---|
| Decodificacion 1x / 2x / 4x B70 (T=1.0) | 164-170 / 243-249 / 317,9 tok/s |
| Prefill a 32K en 2x B70 | 3.930 tok/s |
| Torre de vision, codificacion en GPU | 63-85 ms, cos 0,9869 vs FP32, +1,99 GiB en tarjeta 0 |
| Torre de vision, offload a CPU | 2,10 GiB RAM de host, cos 0,9972, 0,0% de caida en decodificacion de texto |
| Vision Q&A | 22/22 (100%) en TP1/TP2/TP4 |
| Borrador DBlaze-P8 | 6,08 tok/paso en prosa, +10,4% en chat |
| Engram L1 Graft V3 | +23,81% Strict EM factual (70,00% a 86,67%, p=1,1e-5), 87,50% en C++ en vivo (21W/0L), -7,54% PPL en prosa factual, +76,47% QA de codigo/CAD, -3,57% PPL en chat general, +0,30 ms/paso |
| Fidelidad de cuantizacion | Mix-A18: KL 0,00823, 96,0% top-1; Mix-B22: KL 0,00189, 97,8% top-1 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: de 13,81 GiB (`IQ4-XS`) a 20,35 GiB (`Mix-B22`); con `W4-g32` + `QAT-g256` y 1M de contexto, el pico medido es de 21,72-21,85 GiB por tarjeta.
- GPU recomendadas: Intel Arc Pro B70 (32 GB) en configuraciones de 1x, 2x y 4x; Intel Arc Pro B60 (24 GB) con el pack `IQ4-XS` para maximo margen de KV.
- No cabe en GPU de consumo: el tamano minimo del pack (13,81 GiB) y el requisito de SYCL/XMX descartan tarjetas consumer convencionales; no se documenta soporte para RTX 4090, A100 ni H100.
- Opciones de despliegue: runtime B-Line v1.5.0/v1.5.1+ con SYCL; el borrador `DBlaze-P8` tiene repositorio GGUF hermano para `llama.cpp` (`bf16`, `q8_0`, `q4_k_m`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 164-170 tok/s en 1x B70, 243-249 tok/s en 2x, 317,9 tok/s en 4x (T=1.0); 3.930 tok/s de prefill a 32K en 2x; 63-85 ms de codificacion de imagen en GPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de benchmarks frente a alternativas.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara cobertura multilingue.
- Riesgo de alucinacion no cuantificado; el injerto Engram mejora el QA factual medido, pero no elimina el problema.
- El repositorio depende del runtime B-Line y de GPU Intel Arc Pro con SYCL; no hay evidencia de funcionamiento en CUDA ni en GPU de consumo.
- El injerto `Engram-L1-Graft-V3` requiere que el usuario aporte tablas Engram locales de DeepSeek-V4.1; sin ellas el complemento no es funcional.
- Las cifras de rendimiento y calidad proceden del autor y de su propio runtime; no hay verificacion independiente en la informacion disponible.
- El repositorio pesa 93,3 GB; descargar el conjunto completo es innecesario y debe hacerse por subcarpetas.
- La licencia Apache-2.0 cubre los artefactos del paquete, pero conviene revisar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en produccion.

## Enlaces

- Repositorio principal: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime B-Line: https://github.com/nxtlvlyt/b-line
- Borrador DBlaze-P8 (repo GGUF hermano): https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-DBlaze-P8
- Injerto Engram L1 Graft V3 (repo hermano): https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-Engram-L1-Graft-V3
