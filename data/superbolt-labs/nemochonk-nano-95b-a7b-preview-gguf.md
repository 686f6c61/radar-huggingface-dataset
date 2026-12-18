# superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es la version cuantizada en formato GGUF del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por SuperBolt Labs. Se trata de un modelo de tipo mezcla de expertos (MoE) con 95.192.439.439 parametros totales y, segun la nomenclatura A7B, aproximadamente 7 mil millones de parametros activos por token, disenado para tareas conversacionales y de vision.

La relevancia de esta publicacion radica en que ofrece pesos GGUF optimizados para llama.cpp con soporte nativo de NemoChonk, incluyendo un proyector de vision (mmproj) y un borrador MTP (multi-token prediction) para decodificacion especulativa. Esto permite desplegar un modelo de casi 100.000 millones de parametros en hardware de consumo o estaciones de trabajo con una unica GPU, algo inviable con los pesos en BF16 originales.

La familia se publica de forma incremental tras pruebas basicas de chat e imagen, y las mediciones de KLD y velocidad se van anadiendo a medida que se completan. El repositorio ocupa 219,1 GB y contiene multiples variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer multimodal (segun nomenclatura A7B y etiqueta multimodal) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B (inferido de la nomenclatura A7B; no confirmado en la model card) |
| Longitud de contexto | No disponible (se mencionan pruebas con prompts de 4096 y 32768 tokens) |
| Tipos de cuantizacion | MXFP4-BF16, IQ4_XS, Q3_K_XL; proyector de vision Q8_0; borrador MTP Q4_K_M |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con arquitectura de mezcla de expertos: de los 95.192.439.439 parametros totales, solo una fraccion (aproximadamente 7B segun la nomenclatura A7B) se activa por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La etiqueta "multimodal" y la presencia de un proyector de vision (mmproj en Q8_0) confirman capacidad de procesamiento de imagenes ademas de texto.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona soporte de MTP (multi-token prediction) mediante un borrador dedicado, lo que habilita decodificacion especulativa en llama.cpp con `--spec-type draft-mtp`. La cuantizacion fue realizada por SuperBolt Labs y las mediciones de KLD estan pendientes en algunos casos (MXFP4-BF16) o disponibles para otras (IQ4_XS: 0,025689 nats; Q3_K_XL: 0,036947 nats).

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Procesamiento de imagenes mediante proyector de vision (mmproj Q8_0).
- Decodificacion especulativa con borrador MTP para acelerar la generacion.
- Compatible con endpoints (etiqueta endpoints_compatible).
- Soporte de plantillas de chat via `--jinja` en llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede mantener conversaciones multi-turno con entrada de imagenes usando el proyector mmproj, adecuado para entornos donde no se permite enviar datos a la nube.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o facturas combinando vision y generacion de texto en una sola pasada.
- Despliegue en estacion de trabajo con GPU unica: con cuantizacion Q3_K_XL (47,55 GiB) o IQ4_XS (50,14 GiB) cabe en GPUs de 48-64 GB como DGX Spark/GX10 o A6000, permitiendo servir un MoE de 95B en hardware asequible.
- Generacion de codigo asistida por contexto largo: las pruebas con prompts de hasta 32768 tokens sugieren capacidad para manejar repositorios o archivos extensos en tareas de programacion.
- Prototipado de agentes con decodificacion especulativa: el borrador MTP permite reducir latencia en pipelines interactivos donde la velocidad de decodificacion es critica.
- Evaluacion comparativa de cuantizaciones: las metricas KLD y de velocidad publicadas (prefill 295,7-725,4 tok/s; decode 28,8-32,8 tok/s) permiten elegir la variante segun el equilibrio calidad/rendimiento requerido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye mediciones de cuantizacion y velocidad:

| Cuantizacion | Tamano (GiB) | KLD medio (nats) | Prefill (tok/s) | Decode (tok/s) |
|---|---:|---:|---:|---:|
| MXFP4-BF16 | 54,04 | pendiente | 725,4 | 32,8 |
| IQ4_XS | 50,14 | 0,025689 | 295,7 | 28,8 |
| Q3_K_XL | 47,55 | 0,036947 | 301,6 | 28,9 |

Mediciones realizadas en una NVIDIA DGX Spark / GX10, con cache K/V en Q8_0, MTP activado y dos ejecuciones a 4096 y 32768 tokens de prompt con 128 tokens generados.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 47,55 GiB (Q3_K_XL) y 54,04 GiB (MXFP4-BF16), mas el proyector de vision (Q8_0) y el borrador MTP (Q4_K_M).
- GPU recomendadas: DGX Spark / GX10 (usada en las mediciones), A6000 48 GB (justo para Q3_K_XL), A100 80 GB, H100 80 GB.
- Cabe en GPU de consumo: no en RTX 4090 (24 GB) de forma completa; requeriria offload a CPU o cuantizaciones menores no publicadas.
- Opciones de despliegue: llama.cpp con soporte nativo de NemoChonk (llama-server con `--mmproj`, `--spec-type draft-mtp`, `-ctk q8_0 -ctv q8_0 --jinja`). Compatible con endpoints.
- Latencia y throughput estimados: prefill de 295,7-725,4 tok/s y decode de 28,8-32,8 tok/s segun cuantizacion, medidos en DGX Spark/GX10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GGUF | 95,2B (A7B) | No disponible | mistral-5-ecosystem-open-weight-license | GGUF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B (A7B) | No disponible | mistral-5-ecosystem-open-weight-license | Pesos originales (no especificado) |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la busqueda proporcionada. La unica comparacion directa posible es con el modelo base sin cuantizar, del que no se detallan especificaciones adicionales.

## Limitaciones y advertencias

- La familia se publica de forma incremental tras pruebas basicas de chat e imagen; no se garantiza estabilidad completa en producción.
- Las mediciones de KLD para la variante MXFP4-BF16 estan pendientes, por lo que su fidelidad respecto al modelo original no esta cuantificada.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni comportamiento en idiomas distintos del que se haya probado.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en el archivo LICENSE.md antes de desplegar en producción.
- El modelo requiere una version de llama.cpp con soporte nativo de NemoChonk; versiones antiguas no cargaran los pesos.
- El tamano minimo de cuantizacion publicado (47,55 GiB) impide su uso en GPUs de consumo de 24 GB sin offload a CPU, lo que degradaria notablemente la velocidad.
- No se especifican los idiomas soportados ni el contexto maximo efectivo, lo que dificulta planificar despliegues multilingues o de contexto muy largo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md en el repositorio del modelo base
