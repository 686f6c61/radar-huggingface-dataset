# PaoAI/DeepSeek-V4.1-Flash-1214-PaoAI-STRIX-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-PaoAI-STRIX-GGUF es un empaquetado comunitario en formato GGUF, publicado por PaoAI, de una cuantización EXL3 del modelo DeepSeek-V4.1-Flash-1214 (autor original: deepseek-ai). El modelo base es un transformer de tipo mixture-of-experts (MoE) con 384 expertos, memoria Engram en disco de 195 GiB y visión multimodal nativa, con una longitud de contexto declarada de 262.144 tokens en KV F16. Este repositorio no distribuye el modelo original, sino dos niveles de cuantización (2,5 bpw y 2,9 bpw) más ficheros auxiliares específicamente optimizados para dos equipos AMD Strix Halo (gfx1151) en paralelo.

La relevancia del paquete reside en que demuestra la inferencia de un MoE de gran escala y contexto largo sobre hardware consumer de AMD (2× 128 GB de memoria unificada), mediante tensor parallel TP=2, decodificación especulativa paralela con el drafter DSpine2 (Apache 2.0) y lectura directa desde NVMe con io_uring. La model card reporta métricas medidas con un motor propietario sellado (ghcr.io/guevae2/paoai-engine:2.4.0), no con llama.cpp estándar, lo que conviene tener en cuenta al evaluar su reproducibilidad.

El repositorio es de reciente creación (29 de diciembre de 2026), no tiene descargas ni likes registrados, y declara licencia MIT heredada del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con 384 expertos, memoria Engram en disco y visión multimodal nativa |
| Parametros totales | no disponible (el recuento de parámetros no se ha verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (KV en F16) |
| Tipos de cuantizacion | EXL3 a 2,5 bpw (Hero Default) y 2,9 bpw (Max-Quality); sidecar Engram en Q8_0; drafter DSpine2 en IQ4_NL/MXFP4; proyector de visión mmproj en BF16 |
| Idiomas soportados | inglés y chino (en, zh) |
| Licencia | MIT (modelo base); drafter DSpine2 bajo Apache 2.0 |
| Formato de pesos | GGUF (librería llama.cpp); EXL3 para los pesos cuantizados |

Nota: la model card indica explícitamente que el recuento de parámetros no está verificado y no debe inferirse tamaño ni VRAM a partir de los ficheros.

## Arquitectura y entrenamiento

El modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 es un MoE de 384 expertos con memoria Engram almacenada en disco (194,56 GiB en Q8_0, residente únicamente en el Box 1), visión multimodal nativa mediante proyector BF16 y ventana de contexto de 262.144 tokens con caché KV en F16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, porque la model card proporcionada describe exclusivamente el empaquetado de inferencia, no el entrenamiento del modelo base.

El paquete añade varias innovaciones de inferencia: cuantización EXL3 en dos niveles de precisión; decodificación especulativa paralela con el drafter DSpine2-b8-IQ4_NL-MXFP4 (7,16 GiB, B=5) declarada sin pérdida (0,000000 de deriva KLD respecto a BF16); tensor parallel TP=2 sobre dos máquinas Strix Halo comunicadas por USB4/Thunderbolt sobre TCP con el motor paoai-engine 2.4.0; y lectura directa de la tabla Engram desde NVMe con io_uring (QD=128). Según la model card, el motor es retrocompatible con Qwen4-35B-A3B, Inkling-2-Mini, Qwen3.8-Flash-Next y Qwen3.8-27B.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento y modo de pensamiento: la model card referencia una prueba de dominio "Think" (7.801 tokens) con tasas de acierto del 62,6 % en 2,5 bpw y del 65,2 % en 2,9 bpw, pero no detalla el mecanismo ni menciona etiquetas think.
- Generación y edición de código: pruebas de escritura de código y de edición sobre 8K tokens con 92,9 % de aceptación del drafter en edición.
- Uso de herramientas y llamadas a funciones: batería de 17 herramientas sobre 29,5K tokens con 16/16 aprobados en ambos niveles.
- Vision multimodal: entrada de imagen y texto (pipeline image-text-to-text) mediante mmproj-BF16, con pruebas 3/3 y 2/2 aprobadas.
- Decodificación especulativa paralela integrada en el paquete (DSpine2) para acelerar la generación.
- Capacidades multilingües limitadas a inglés y chino según las etiquetas del repositorio.

## Casos de uso

- Inferencia de contexto largo en local sobre dos equipos Strix Halo: el modelo cabe en 2× 128 GB de memoria unificada y procesa prompts de hasta 256K tokens, lo que permite resumir documentos extensos o analizar repositorios completos sin enviar datos a la nube.
- Atención al cliente automatizada con historial largo: la ventana de 262.144 tokens permite mantener conversaciones multi-turno con contexto acumulado de varias sesiones y documentación de producto embebida.
- Agentes con uso de herramientas: la batería de 17 herramientas aprobada a 29,5K tokens y las velocidades de generación de 65–73 t/s lo hacen apto para flujos agénticos multi-paso ejecutados en infraestructura propia.
- Asistencia de edición de código en editor o CI: la aceptación del 92,9 % en edición sobre 8K tokens y los 71–75 t/s de generación permiten integrar el modelo en pipelines de revisión de parches o reescritura de ficheros completos.
- Análisis de documentos con imágenes: el proyector de visión BF16 permite procesar capturas de pantalla, diagramas o páginas escaneadas junto al texto en una misma conversación.
- Investigación sobre decodificación especulativa: el paquete incluye el drafter DSpine2 y métricas de aceptación y KLD que sirven como referencia reproducible para estudiar especulación sin pérdida en MoE cuantizados.
- Servicio de generación con endpoints compatibles: la etiqueta endpoints_compatible y el soporte GGUF facilitan exponer el modelo mediante servidores compatibles con la API de OpenAI en entornos autogestionados.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card y se midieron en 2× 128 GB Strix Halo (gfx1151), Linux, 120 W de STAPM sostenido, KV en F16, con drafter DSpine2 y mmproj cargados. Las celdas muestran pp/tg en t/s.

Comparativa de cuantizaciones frente a BF16:

| Tier | Ficheros y tamaño (ambos equipos) | KLD 4×4096 WT2 vs BF16 | Same Top-1 | Edición 8K (pp/tg) | Needle 64K (pp/tg) | Needle 256K (261.174 t) |
|---|---:|---:|---:|---:|---:|---|
| 2,5 bpw EXL3 (Hero) | 5 shards, 164,76 GiB | 0,092695 | 91,73 % | 1.371 / 75,7 t/s | 1.474 / 36,6 t/s | 1.180 / 37,4 t/s (PASS) |
| 2,9 bpw EXL3 (Max-Quality) | 6 shards, 190,08 GiB | 0,064432 | 93,34 % | 1.349 / 72,1 t/s | 1.453 / 34,3 t/s | 1.166 / 30,5 t/s (PASS) |

Dominios a 8K y batería de herramientas (pp/tg):

| Tier | Prosa 8K (7.760 t) | Código 8K (7.768 t) | Edición 8K (8.083 t) | Think 8K (7.801 t) | 17 herramientas (29,5K) | Visión (mmproj-BF16) |
|---|---:|---:|---:|---:|---:|---:|
| 2,5 bpw | 1.376 / 34,0 (42,5 % acc) | 1.374 / 44,0 (56,4 %) | 1.371 / 75,7 (92,9 %) | 1.373 / 45,0 (62,6 %) | 16/16 PASS (71,5–73,2 tg) | 3/3 PASS (215–235 pp / 58,9–72,7 tg) |
| 2,9 bpw | 1.353 / 35,4 (49,4 % acc) | 1.350 / 43,7 (59,2 %) | 1.349 / 72,1 (92,9 %) | 1.339 / 45,0 (65,2 %) | 16/16 PASS (65,5–69,6 tg) | 2/2 PASS (158–228 pp / 57,2–66,6 tg) |

Curva de contexto de 8K a 256K (12/12 needles exactos, pp/tg):

| Tier | 8K | 16K | 32K | 64K | 128K | 256K |
|---|---:|---:|---:|---:|---:|---:|
| 2,5 bpw | 1.384 / 40,3 | 1.482 / 38,5 | 1.504 / 37,0 | 1.474 / 36,6 | 1.362 / 33,6 | 1.180 / 37,4 |
| 2,9 bpw | 1.351 / 36,2 | 1.459 / 39,5 | 1.491 / 35,3 | 1.453 / 34,3 | 1.347 / 30,9 | 1.166 / 30,5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores miden velocidad, fidelidad de cuantización (KLD) y recuperación de agujas, no calidad de razonamiento general.

## Requisitos de hardware

- Espacio en disco total del repositorio: 598,6 GB. El tier Hero ocupa 164,76 GiB en cada equipo; el tier Max-Quality, 190,08 GiB.
- Memoria necesaria por equipo: dos equipos con 128 GB de memoria unificada cada uno (AMD Strix Halo, gfx1151), conectados por USB4/Thunderbolt con tensor parallel TP=2.
- Sidecars: engram-Q8_0 (194,56 GiB) solo en el Box 1; drafter DSpine2 (7,16 GiB) en ambos; mmproj-BF16 (0,91 GiB) solo en el Box 1.
- Margen de memoria libre reportado con Hero 2,5 bpw a 256K: 16,3 / 19,1 GiB por equipo. Con Max-Quality a 256K: 4,8 / 6,7 GiB.
- Consumo: entorno medido a 120 W de STAPM sostenido. No cabe en GPUs consumer convencionales de 24–48 GB (RTX 4090, 5090) ni en A100/H100 individuales por el tamaño del modelo y de la tabla Engram.
- Motor de despliegue: ghcr.io/guevae2/paoai-engine:2.4.0. El repositorio declara librería llama.cpp y formato GGUF, pero las métricas publicadas corresponden al motor propietario citado, no a llama.cpp estándar; compatibilidad y rendimiento con llama.cpp, Ollama, vLLM o TGI no están documentados.
- Latencia y throughput según la model card: 1.371–1.504 t/s de lectura de prompt (1.180 t/s a 256K); 34,0–75,7 t/s de generación; TTFT de 5,64 s en 8K, 44,33 s en 64K y 3,69 min en 256K con el tier Hero. Iowait de NVMe activo del 0,05–0,09 %.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (ni DeepSeek V3/R1, Qwen3 MoE u otros MoE cuantizados) para construir una comparativa con cifras homogéneas. La model card menciona únicamente compatibilidad del motor con Qwen4-35B-A3B, Inkling-2-Mini, Qwen3.8-Flash-Next y Qwen3.8-27B, sin tablas de rendimiento comparativo. Por tanto, la comparativa con alternativas se considera no disponible.

## Limitaciones y advertencias

- Es una cuantización a 2,5/2,9 bpw: la model card reporta KLD de 0,092695 y 0,064432 frente a BF16 y coincidencia de top-1 del 91,73 % y 93,34 %, lo que implica degradación medible en precisión numérica y posible pérdida de calidad en tareas exigentes.
- Las métricas de calidad presentadas (tasas de acierto en prosa, código, edición y think) son bajas en varios dominios (42,5–65,2 %) y no equivalen a benchmarks estandarizados; no hay MMLU, HumanEval ni GSM8K publicados.
- Todo el rendimiento reportado está vinculado a un motor propietario (ghcr.io/guevae2/paoai-engine:2.4.0) y a un entorno de hardware concreto (2× Strix Halo). No se garantiza el mismo rendimiento ni la misma operatividad en llama.cpp, Ollama u otros motores compatibles con GGUF.
- El repositorio es un paquete comunitario de PaoAI no afiliado a DeepSeek; el mantenimiento, la trazabilidad del empaquetado y la actualización de los ficheros dependen del autor.
- Licencias mixtas: pesos del modelo base bajo MIT, drafter DSpine2 bajo Apache 2.0 con ficheros de aviso propios; conviene revisar DSPINE2_LICENSE y DSPINE2_NOTICE antes de redistribuir.
- Idiomas limitados a inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- No se documentan sesgos conocidos, pero al no haber evaluación independiente del modelo base ni de la cuantización, el riesgo de alucinación y de sesgos heredados no está cuantificado.
- Requisito de despliegue muy específico: dos máquinas Strix Halo con 128 GB y conexión USB4/Thunderbolt, lo que excluye la mayoría de infraestructuras estándar. El repositorio tiene 0 descargas registradas y fecha de creación del 29 de diciembre de 2026, por lo que no hay validación externa de la comunidad.
- El recuento de parámetros no está verificado y no se debe inferir tamaño de modelo ni de VRAM a partir de los ficheros del repo.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/PaoAI/DeepSeek-V4.1-Flash-1214-PaoAI-STRIX-GGUF
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor de inferencia: ghcr.io/guevae2/paoai-engine:2.4.0
- Ficheros de licencia referenciados: LICENSE, DSPINE2_LICENSE, DSPINE2_NOTICE
- Imagen de benchmarks: assets/benchmark-table-ds41-v1.png
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios) en la información disponible.
