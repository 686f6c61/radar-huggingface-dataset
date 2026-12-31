# superbolt-labs/Swift-Qwen4-35B-A3B-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GGUF es la familia de cuantizaciones GGUF publicada por superbolt-labs sobre el modelo base `ukisai/Swift-Qwen4-35B-A3B`, un transformer de mezcla dispersa de expertos (Sparse MoE) con 35 000 millones de parametros totales y aproximadamente 3 000 millones activos por token. El modelo combina capas de atencion completa con capas lineales/recurrentes de tipo SSM, e incorpora una tabla Engram independiente en BF16 sin cuantizar, un borrador nativo de decodificacion especulativa (MTP) y un proyector multimodal `mmproj` en BF16.

La contribucion principal de superbolt-labs son las cuantizaciones "SuperBolt Dynamic", calibradas con una matriz de importancia disjunta de cinco dominios (imatrix) y verificadas mediante divergencia KL en FP64 frente a la referencia BF16. La familia cubre desde `SB-Q8_0` (34,81 GiB en GPU, KLD medio 0,0153) hasta `SB-IQ3_XXS` (13,98 GiB, KLD 0,1186), con un umbral de calidad declarado de 0,20 nats de KLD que excluye explicitamente `SB-Q2_K_XL`.

Es relevante ahora porque resuelve el cuello de botella de memoria de un MoE de 35B en hardware de consumo y de gama profesional compacta: mantiene la tabla Engram completa en BF16 con 0 GiB de VRAM adicional (streaming desde NVMe/RAM via `--ple`), logra hasta 1,28x de aceleracion en decodificacion con el borrador MTP y conserva el 102,5 % del rendimiento BF16 en tool calling agentico (BFCL Hard Live: 77,9 % frente a 76,0 %). El repositorio acumula 10 569 descargas desde su publicacion el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE hibrida: capas de atencion completa GQA (10 capas) + capas lineales/recurrentes tipo SSM (30 capas), con tabla Engram independiente |
| Parametros totales | ~35B (20 480 458 752 parametros reportados en metadatos del Hub) |
| Parametros activos | ~3B por token |
| Longitud de contexto | Limite nativo por peticion de 1M tokens; capacidad KV agregada variable segun cuantizacion (hasta 1,63M tokens en IQ3_XXS con 32 GB) |
| Tipos de cuantizacion | SB-Q8_0, SB-Q6_K_XL, SB-Q5_K_XL, SB-Q4_K_XL, SB-IQ4_XS, SB-Q3_K_XL, SB-IQ3_XXS (SB-Q2_K_XL retenida por superar el umbral de KLD) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp); ficheros auxiliares en BF16 |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina 10 capas de atencion completa con group-query attention (GQA) y 30 capas lineales o recurrentes de tipo state-space model (SSM), lo que reduce el coste del cache KV: solo las capas de atencion completa consumen memoria por token (10,62 KiB/token en KV Q8_0, 20,00 KiB/token en BF16 y 5,62 KiB/token en Q4_0), mientras que las capas recurrentes mantienen un estado fijo. Sobre esta base se anade una tabla Engram ("ple", positional/logical embedding table) que en esta familia de cuantizaciones se mantiene integramente en BF16 sin cuantizar (38,15 GiB) y se transmite de forma perezosa desde NVMe o RAM del host mediante `--ple`, sin ocupar VRAM de la GPU.

El proceso de cuantizacion de superbolt-labs va mas alla de una cuantizacion K-quants estandar: usa una matriz de importancia (imatrix) calibrada con un conjunto disjunto de cinco dominios y asigna precision de forma dinamica segun sensibilidad por tensor ("SuperBolt Dynamic"). Cada nivel se valida con divergencia KL en FP64 contra la referencia BF16, reportando KLD medio y tasa de coincidencia top-1 %. Se incluye tambien un modelo borrador MTP (`mtp-Swift-Qwen4-35B-A3B-BF16.gguf`, 3,6 GiB) para decodificacion especulativa nativa y un proyector multimodal BF16. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO; esa informacion no esta disponible en la model card.

## Capacidades

- Generacion de texto y razonamiento multi-paso dentro de la ventana de contexto nativa (hasta 1M tokens por peticion).
- Tool calling / function calling con soporte verificado: BFCL Hard Live sobre 104 casos, con 77,9 % (81/104) para `SB-Q4_K_XL` frente al 76,0 % (79/104) del BF16 de referencia y 0 errores.
- Capacidades multimodales a traves del proyector `mmproj-Swift-Qwen4-35B-A3B-BF16.gguf`.
- Decodificacion especulativa nativa con el borrador MTP incluido (hasta 1,28x de aceleracion en decodificacion).
- Flujos de agente con ejecucion de herramientas encadenadas.
- Soporte de cuantizacion de KV cache (>Q8_0, Q4_0) para ampliar el contexto efectivo en memoria limitada.
- No se reportan capacidades de audio ni cobertura multilingue detallada: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens por peticion, lo que permite mantener el historial completo del cliente y documentos de referencia sin truncados. Con KV Q8_0 (10,62 KiB/token) una GPU de 32 GB con `SB-Q4_K_XL` dispone de 141K tokens de cache en 32 GB o 912K si el prompt es corto.
- Agentes autonomos con tool calling: los datos BFCL Hard Live muestran retencion del rendimiento BF16 en tareas de seleccion de herramientas, lo que hace viable desplegar flujos con APIs externas y varios pasos sin perder precision con la cuantizacion Q4_K_XL o IQ4_XS.
- Generacion de codigo en pipelines de CI/CD: el modelo puede integrarse en automatizaciones de revision de PR, generacion de tests o analisis de ficheros largos, aprovechando el contexto extendido y el bajo coste de cache KV por token de las capas SSM.
- Despliegue en equipos compactos tipo DGX Spark GB10: con `SB-IQ4_XS` (18,79 GiB en GPU) y el borrador MTP se obtienen 40,2 tokens/s en decodificacion y 28,5-32 tokens/s en cuantizaciones menores, suficiente para uso interactivo en estaciones de trabajo pequenas.
- Analisis de documentos extensos con tablas Engram completas: al mantener la tabla Engram en BF16 sin cuantizar pero con 0 GiB de VRAM via `--ple`, se preserva la capacidad de recuperacion de conocimiento en el contexto sin penalizar el presupuesto de GPU.
- Asistentes con entrada de imagen: el proyector `mmproj` permite procesar vision junto con texto en el mismo flujo de generacion, util para clasificacion de capturas o extraccion de informacion de documentos escaneados.

## Benchmarks y rendimiento

Los datos publicados son de calidad (KLD y top-1 %) y de rendimiento de inferencia (tokens/s) sobre DGX Spark GB10, no de benchmarks academicos como MMLU o HumanEval.

| GGUF | VRAM en GPU | Disco (con Engram) | KLD medio | Top-1 % | GB10 base (tg128) | GB10 spec (draft-mtp) | KV disponible (24G/32G · Q8_0) |
|---|---:|---:|---:|---:|---:|---:|---|
| SB-Q8_0 | 34,81 GiB | 72,96 GiB | 0,0153 | 96,01 % | — | — | 48G: 11,2G (1,10M) |
| SB-Q6_K_XL | 27,51 GiB | 65,66 GiB | 0,0182 | 95,38 % | — | — | 32G: 3,0G (288K) |
| SB-Q5_K_XL | 24,17 GiB | 62,32 GiB | 0,0225 | 95,20 % | 31,1 tok/s | — | 32G: 6,3G (609K) |
| SB-Q4_K_XL | 21,03 GiB | 59,18 GiB | 0,0333 | 93,80 % | 31,6 tok/s | 38,5 tok/s | 24G: 1,5G (141K) / 32G: 9,5G (912K) |
| SB-IQ4_XS | 18,79 GiB | 56,94 GiB | 0,0391 | 93,60 % | 31,4 tok/s | 40,2 tok/s | 24G: 3,7G (357K) / 32G: 11,7G (1,16M) |
| SB-Q3_K_XL | 16,79 GiB | 54,94 GiB | 0,0809 | 90,86 % | 32,0 tok/s | 36,2 tok/s | 24G: 5,7G (550K) / 32G: 13,7G (1,35M) |
| SB-IQ3_XXS | 13,98 GiB | 52,13 GiB | 0,1186 | 89,12 % | 28,5 tok/s | — | 24G: 8,5G (821K) / 32G: 16,5G (1,63M) |

Adicionalmente, BFCL Hard Live (104 casos, 0 errores) arrojo 77,9 % para `SB-Q4_K_XL` frente al 76,0 % del BF16 de referencia. El umbral de publicacion de superbolt-labs es de 0,20 nats de KLD medio en cinco dominios; `SB-Q2_K_XL` quedo retenida por marcar 0,3782 nats. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: 13,98 GiB (IQ3_XXS) hasta 34,81 GiB (Q8_0) en GPU; la tabla Engram BF16 (38,15 GiB) se sirve desde NVMe/RAM con `--ple` y 0 GiB de VRAM.
- GPU recomendadas: DGX Spark GB10 con 32 GB (datos de throughput publicados); la variante Q8_0 requiere ~35 GiB, por lo que no cabe en 32 GB con KV y exige 48 GB o mas.
- GPU de consumo: `SB-IQ3_XXS` (13,98 GiB) y `SB-Q3_K_XL` (16,79 GiB) entran en tarjetas de 24 GB con margen razonable para KV; `SB-Q4_K_XL` (21,03 GiB) cabe en 24 GB pero con solo 1,5 GiB de cache KV Q8_0 (141K tokens).
- Opciones de despliegue: llama.cpp (libreria oficial del repo), con soporte de `--ple` para Engram y borrador MTP; compatible con endpoints (`endpoints_compatible`). No se publican recetas especificas para vLLM o TGI.
- Rendimiento medido en GB10: prefill `pp2048` medido (valor no publicado en la card), decode `tg128` entre 28,5 y 32,0 tok/s segun cuantizacion; con MTP entre 36,2 y 40,2 tok/s. Latencia por token no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B (SuperBolt Dynamic GGUF) | ~35B total / ~3B activos | 1M nativo por peticion | KLD 0,0153-0,1186 segun cuantizacion; 40,2 tok/s (IQ4_XS + MTP en GB10) | Apache 2.0 | Puede descargarse desde Hugging Face (ID superbolt-labs/Swift-Qwen4-35B-A3B-GGUF) |
| Swift-Qwen4-35B-A3B BF16 (ukisai) | ~35B / ~3B | No disponible | 31,4 tok/s base en GB10 (referencia de cuantizacion) | No disponible | Puede descargarse desde Hugging Face (ID ukisai/Swift-Qwen4-35B-A3B) |
| Otros MoE GGUF del mismo rango | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas con modelos de terceros en la informacion proporcionada; las cifras de la tabla solo son comparables dentro de la propia familia.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: el KLD pasa de 0,0153 (Q8_0) a 0,1186 (IQ3_XXS) y del 96,01 % al 89,12 % de coincidencia top-1 %; en tareas sensibles a baja precision conviene validar con datos propios.
- `SB-Q4_K_XL` en GPU de 24 GB deja solo 1,5 GiB de KV cache Q8_0 (141K tokens), muy por debajo del contexto nativo; el uso real queda limitado a prompts cortos.
- El borrador MTP acelera decodificacion pero introduce un fichero adicional de 3,6 GiB en disco y memoria; no se publica informacion sobre su tasa de aceptacion.
- Los modelos Engram en BF16 requieren almacenamiento NVMe rapido (38,15 GiB) y ancho de banda adecuado; con disco lento el streaming puede convertirse en el cuello de botella.
- No hay informacion sobre sesgos, toxicidad ni evaluaciones de seguridad del modelo base; se desconoce el impacto de la cuantizacion en estos aspectos.
- No se han publicado idiomas soportados; si el uso es multilingue conviene medir antes de produccion.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de `ukisai/Swift-Qwen4-35B-A3B` conviene revisar tambien la licencia del modelo base (no disponible en la informacion).
- La model card no documenta datos de entrenamiento (tokens, composicion, alineamiento), lo que dificulta evaluar riesgos de alucinacion o contaminacion de benchmarks.
- La variante `SB-Q2_K_XL` no se publica por superar el umbral de KLD de 0,20 nats; usar cuantizaciones por debajo de IQ3_XXS implicaria asumir esa perdida de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbolt-labs/Swift-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Coleccion de la familia: https://huggingface.co/collections/superbolt-labs/swift-qwen4-35b-a3b-6b31be8fc9173d0a8b9b5928
- Repositorio de evaluaciones: https://github.com/superbolt-labs/evals
- Repositorio de recetas y launchers: https://github.com/superbolt-labs/recipes
- Assets de benchmarks agenticos (contexto visual de la card): https://huggingface.co/superbolt-labs/Swift-Qwen4-35B-A3B-GGUF/resolve/main/assets/agentic_benchmarks_light.png
