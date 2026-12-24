# nxtlvltech/Tencent-Hy4.1-Flash-B-Line

## Resumen

Tencent Hy4.1-flash es un modelo multimodal de tipo image-text-to-text con arquitectura MoE (mixture of experts), desarrollado por Tencent. La ficha corresponde a un repositorio de cuantizaciones publicado por el usuario nxtlvltech bajo el nombre Tencent-Hy4.1-Flash-B-Line, derivado del modelo base tencent/Hy4.1-flash-INT4 y orientado especificamente a GPUs Intel Arc Pro de la familia Battlemage (B70 y B60).

El repositorio agrupa varios packs de cuantizacion (INT4 sin perdida, IQ3_S, IQ2_S, IQ2_XXS, mas componentes opcionales de vision y decodificacion especulativa) con el objetivo de reducir el peso del modelo desde 80,53 GiB hasta 45,97 GiB y hacerlo ejecutable en configuraciones de 1 a 4 tarjetas Arc Pro B70 o 2 a 4 Arc Pro B60, manteniendo metricas de acuerdo con el modelo de referencia (KL y top-1) documentadas por el autor.

Su relevancia actual es que permite desplegar un modelo MoE multimodal de gran tamano en hardware Intel Arc de consumo profesional, con soporte de contexto declarado de hasta 1M tokens (con KV en int4) y decodificacion especulativa opcional que eleva el rendimiento hasta 44,4 tok/s en 3x Arc Pro B70.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (componente de vision SigLIP2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (con KV en int4, segun el autor) |
| Tipos de cuantizacion | INT4-g128 lossless, IQ3_S, IQ2_S, IQ2_XXS, FP8-E4M3 (engram), Q8-g128 (vision) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-1.0 (licencia "other") |
| Formato de pesos | safetensors, compressed-tensors |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Tencent con un modulo de vision separado basado en SigLIP2 (27 capas, resolucion hasta 2048x2048). El repositorio incluye un componente denominado Engram en formato nativo FP8-E4M3 de 4 capas (L1, L11, L21, L31) que el autor marca como requerido para la calidad completa y que se ejecuta desde RAM del host o NVMe sin ocupar VRAM.

La cuantizacion se realiza por dominios con matrices de importancia (imatrix de 5 dominios) y ofrece distintos equilibrios entre tamano y fidelidad: el pack INT4-Main es lossless (KL 0.00000, 100% top-1), mientras que los packs IQ3_S, IQ2_S e IQ2_XXS degradan progresivamente (KL 0.02085, 0.06291 y 0.11192; 95,62%, 91,25% y 89,69% de acuerdo top-1). Se incluye ademas un borrador especulativo DFly2.1 de 5 capas con KV e indice compartidos que acelera la generacion sin perder exactitud (exact_match). No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes (image-text-to-text) mediante la torre de vision SigLIP2 opcional.
- Razonamiento y matematicas (el autor reporta metricas por dominio en los packs cuantizados).
- Tool calling y function calling (dominio "tool" evaluado con 92-97% de acuerdo top-1 segun el pack).
- Decodificacion especulativa para acelerar la inferencia con DFly2.1.
- Contexto largo: hasta 1M tokens con KV en int4 y prueba NIAH exacta documentada por el autor.
- Modo de razonamiento con etiquetas think (segun la model card).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo acepta imagenes y texto y puede mantener conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite adjuntar documentos extensos o multiples imagenes en una misma sesion.
- Atencion al cliente automatizada: con soporte de tool calling y contexto largo, puede integrarse con sistemas de tickets, CRM y bases de conocimiento para resolver consultas que requieran consultar APIs externas.
- Analisis de documentos e imagenes en entornos aislados: al ejecutarse en GPUs Intel Arc Pro en local, es adecuado para sectores con requisitos de privacidad donde no se permite enviar datos a la nube.
- Generacion asistida de codigo y tareas de razonamiento: el dominio "tool" y "math" evaluado por el autor sugiere uso en pipelines de asistencia al desarrollo y resolucion de problemas numericos.
- Investigacion con contexto masivo: el soporte de 1M tokens con KV en int4 permite tareas de recuperacion sobre corpus largos (NIAH exacto reportado) para investigacion academica o analisis de logs.
- Prototipado y evaluacion de decodificacion especulativa: el pack DFly2.1 permite experimentar con tecnicas de aceleracion de inferencia en entornos de investigacion.
- Despliegue de bajo presupuesto en hardware Intel: los packs IQ2 e IQ3 estan disenados para caber en 2x B60 (48 GB) o 3x B70 (96 GB), lo que facilita pruebas de concepto sin infraestructura NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. El autor proporciona metricas de fidelidad de cuantizacion y rendimiento de inferencia, que se resumen a continuacion:

| Pack | Tamano | KL medio | Acuerdo top-1 | Hardware | Tokens/s (plain / DFly2.1) |
|---|---:|---:|---:|---|---:|
| INT4-Main | 80,53 GiB | 0,00000 | 100,00% | 4x B70 (128 GB) | 30,3 / 37,0 |
| INT4-Main | 80,53 GiB | 0,00000 | 100,00% | 3x B70 (96 GB) | 30,7 / no disponible |
| 3xB70-96GB-IQ3S-Flagship | 71,14 GiB | 0,02085 | 95,62% | 3x B70 (96 GB) | 34,8 / 44,1-44,4 |
| 2xB70-64GB-IQ2S-Mix | 57,56 GiB | 0,06291 | 91,25% | 2x B70 (64 GB) | 32,3 / 40,6-42,6 |
| 2xB60-48GB-IQ2XXS-Mix | 45,97 GiB | 0,11192 | 89,69% | 2x B60 (48 GB) | 32,4 / no disponible |

## Requisitos de hardware

- VRAM estimada: entre 20,60 GiB y 27,12 GiB por tarjeta segun pack y configuracion (INT4-Main en 3x o 4x B70); el pack IQ2XXS cabe en 22,74 GiB por tarjeta en 2x B60.
- GPU recomendadas: Intel Arc Pro B70 (hasta 4x para 128 GB) e Intel Arc Pro B60 (2x o 4x para 48/96 GB).
- Compatibilidad con consumer GPU: no se documenta soporte para GPUs NVIDIA o AMD; los requisitos apuntan exclusivamente a Intel Arc Pro Battlemage con el runtime B-Line v1.5.4+.
- Opciones de despliegue: B-Line (runtime propio del autor), con soporte de mmap o pread para el componente Engram en RAM/NVMe y de decodificacion especulativa DFly2.1.
- Latencia y throughput: prefill de 4K de 312 a 471,9 tok/s en 3x y 4x B70; generacion de 30,3 a 44,4 tok/s segun pack y modo; con concurrencia C=4 en 4x B70 se reportan 88,5 tok/s.
- La torre de vision SigLIP2 (0,62 GiB) puede ejecutarse en GPU o en CPU sin coste de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tencent-Hy4.1-Flash-B-Line (esta ficha) | no disponible | hasta 1M (KV int4) | 30-44 tok/s en Intel Arc Pro | tencent-hy-1.0 | Hugging Face, runtime B-Line |
| tencent/Hy4.1-flash-INT4 (base) | no disponible | no disponible | referencia lossless (KL 0) | tencent-hy-1.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La informacion disponible corresponde a un repositorio de cuantizaciones mantenido por un tercero (nxtlvltech), no a la model card oficial de Tencent; la fidelidad de las metricas depende de las pruebas del autor.
- Los packs IQ2 e IQ3 introducen perdida de calidad medible (KL de 0,02 a 0,11; acuerdo top-1 de 89,69% a 95,62%), lo que puede afectar tareas sensibles como matematicas o tool calling.
- El componente Engram en FP8 es obligatorio para la calidad completa; omitirlo degrada el modelo.
- La ejecucion esta orientada al runtime B-Line v1.5.4+ y a GPUs Intel Arc Pro Battlemage; no se documenta compatibilidad con vLLM, llama.cpp ni Ollama.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones independientes de sesgos.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingue fuera del ingles.
- Restricciones comerciales: la licencia tencent-hy-1.0 ("other") debe revisarse antes de uso comercial; no se detallan los terminos en la informacion proporcionada.
- El contexto de 1M tokens requiere KV en int4 y configuraciones de 3x o 4x B70; en configuraciones menores puede no estar disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/Tencent-Hy4.1-Flash-B-Line
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Repositorio del runtime B-Line: https://github.com/nxtlvlyt/b-line
