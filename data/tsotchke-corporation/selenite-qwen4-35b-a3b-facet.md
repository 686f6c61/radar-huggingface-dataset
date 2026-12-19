# Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Facet

## Resumen

Selenite-Qwen4-35B-A3B-Facet es una compresion multimodal del modelo Qwen/Qwen4-35B-A3B (arquitectura MoE de Qwen4) desarrollada por Tsotchke-Corporation. Se presenta como una cuantizacion "certificada como sin perdida de comportamiento" construida con la tecnica GeoRefine BW16-Pack6 (combinada con FWHT-64, GSR-64 y escapes CSR sin perdida para la cola), junto con un almacen N-gram PLE de 8 bits mapeado en memoria fuera de la GPU (`ple.glcu`). El objetivo es reducir el consumo de VRAM y RAM manteniendo el comportamiento del modelo base.

La relevancia practica del modelo reside en su presupuesto de memoria: segun las mediciones del autor, los pesos ocupan 34,46 GB (32,09 GiB) en GPU, frente a los 113,65 GB (104,34 GiB) del BF16 completo del modelo padre, lo que permite ejecutar un MoE multimodal de 35B en una unica GPU de 48 GB o en un Mac de 64 GB. El modelo mantiene la modalidad image-text-to-text, soporte multilingue (en, zh y otros), y capacidades de razonamiento, codigo y uso agentico.

La ficha se basa en la informacion publicada en la model card y en el model-index del autor; los resultados de benchmarks y las metricas de VRAM proceden de esas declaraciones y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4-MoE) con componentes MTP, QSA indexer, PLE y GDN; compresion GeoRefine BW16-Pack6 + FWHT-64 + GSR-64 + escapes CSR sin perdida |
| Parametros totales | 35B (segun el nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, segun el nombre del modelo; no verificado) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) segun los presupuestos de KV publicados; longitud nativa del modelo padre no disponible |
| Tipos de cuantizacion | BW16-Pack6 (pesos packed de 16 bits con decodificacion en el kernel), PLE N-gram de 8 bits en `mmap`, KV con GLC-KV (compresion 4x) |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos packed BW16-Pack6 (2.782 tensores empaquetados) + `ple.glcu`; integracion con transformers, vLLM, SGLang y MLX; GGUF no disponible |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen/Qwen4-35B-A3B (commit `c06f0c19d9411aba77f8d5948f69ae825c7161cb`), un transformer MoE multimodal. La compresion GeoRefine BW16-Pack6 almacena los pesos en un formato empaquetado que los kernels nativos de CUDA y Metal decodifican al vuelo durante la multiplicacion matriz-vector, sin materializar matrices BF16 densas en memoria de GPU. A esto se anaden las transformadas FWHT-64 y GSR-64 y un mecanismo de escapes CSR sin perdida para la cola de valores.

El componente PLE (N-gram store) de 20,80 GB reside estrictamente fuera de la GPU mediante `mmap` del sistema operativo, con 0,0 GiB de VRAM consumida. La model card indica que se preservan bit a bit seis protecciones duras de Qwen4-MoE (router, shared-expert, HC, QSA indexer, PLE con offsets int64, GDN y MTP) con diferencia maxima 0,0.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si el modelo base empleo RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La certificacion de "sin perdida" se refiere a la fidelidad de la compresion respecto al modelo padre, no a un reentrenamiento: el autor reporta KL en tokens de 0,016305 nats (p95 0,0581), paridad de perplejidad de 11,8665 frente a 11,9012 (delta 0,292 %), coseno minimo de estados ocultos por capa de 0,990605 y acuerdo top-1 del 95,73 % sobre 32 prompts (936 tokens).

## Capacidades

- Generacion de texto, razonamiento y conocimiento general.
- Generacion de codigo con ejecucion de tests (HumanEval evaluado con ejecucion real de Python).
- Razonamiento matematico (GSM8K).
- Modalidad imagen-texto: el pipeline es image-text-to-text, con soporte de vision.
- Soporte multilingue con enfasis en ingles y chino.
- Capacidades de conversacion, uso agentico y razonamiento multi-paso (tags `conversational`, `agentic`, `reasoning`).
- Compatibilidad con endpoints y con los motores vLLM, SGLang y MLX (Apple Silicon).
- Soporte de decodificacion especulativa mediante MTP (multi-token prediction).
- Etiquetas think: los tags del modelo no detallan su uso; no disponible informacion adicional.

## Casos de uso

- Despliegue de un MoE multimodal de 35B en una unica GPU de 48 GB: gracias a los 34,46 GB de pesos en GPU y al PLE fuera de GPU, se puede servir el modelo en hardware de gama profesional (RTX PRO 6000, A6000) sin recurrir a configuraciones multi-GPU de 80 GB.
- Inferencia en Apple Silicon: la compatibilidad con MLX y el presupuesto de 64 GB de RAM permiten ejecutar el modelo en un Mac de 64 GB, util para desarrollo local y prototipado sin GPU dedicada.
- Atencion al cliente multimodal: el modelo acepta entradas de imagen y texto, por lo que puede gestionar conversaciones multi-turno con capturas o documentos escaneados, con presupuestos de contexto que llegan hasta 1M tokens segun el autor (39,83 GB de VRAM totales con KV de 1M).
- Generacion de codigo en produccion: con un pass@1 del 90 % en HumanEval (N=40, ejecucion real) y compatibilidad con vLLM/SGLang, puede integrarse en pipelines de revision o generacion de codigo con endpoints compatibles.
- Asistentes agenticos: los tags `agentic` y `reasoning` y el soporte de MTP para decodificacion especulativa lo hacen adecuado para flujos multi-paso con llamadas a herramientas; no se detalla soporte explicito de function calling en la informacion disponible.
- Analisis de documentos largos: con contexto de hasta 262K o 1M tokens y GLC-KV (compresion 4x), es viable procesar contratos, informes o repositorios completos en una sola pasada.
- Razonamiento matematico asistido: el 98,44 % en GSM8K (N=64, greedy) lo hace util para tutoria o resolucion de problemas paso a paso en entornos educativos o de soporte tecnico.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), comparados con el modelo padre BF16 en las mismas condiciones:

| Benchmark | Qwen/Qwen4-35B-A3B (BF16) | Selenite-Qwen4-35B-A3B-Facet | Delta |
|---|---:|---:|---:|
| ARC-Challenge (test, N=200) | 95,50 % (191/200) | 95,50 % (191/200) | 0,00 % |
| MMLU (test, N=200 estratificado) | 77,00 % (154/200) | 75,50 % (151/200) | -1,50 % |
| GSM8K (test, N=64, greedy 1024 tokens) | 95,31 % (61/64) | 98,44 % (63/64) | +3,13 % |
| HumanEval (test, N=40, ejecucion real) | 85,00 % (34/40) | 90,00 % (36/40) | +5,00 % |

Metricas de fidelidad de la compresion declaradas por el autor:

| Metrica | Resultado | Umbral |
|---|---|---|
| KL por token (BF16 vs Facet) | 0,016305 nats (p95 0,0581) | <= 0,03 |
| Paridad de perplejidad | 11,8665 vs 11,9012 (delta 0,292 %) | <= 1,5 % |
| Coseno minimo de estados ocultos (L0..L39) | 0,990605 (peor: L23) | >= 0,975 |
| Acuerdo top-1 de tokens | 95,73 % | no disponible |
| Protecciones duras Qwen4-MoE | 0,0 de diferencia maxima (bit-exact) | no disponible |

Rendimiento de kernel (RTX PRO 6000 Blackwell, L2 fria >200 MB): GEMV BW16-Pack6 en CUDA 1,40x mas rapido (0,0352 ms frente a 0,0493 ms, 2048x8192 M=2), 1,33x en 4096x2048 M=1 y 1,30x en 8192x2048 M=1.

## Requisitos de hardware

- VRAM de pesos: 32,09 GiB (34,46 GB) medidos en GPU (2.782 tensores empaquetados), frente a 104,34 GiB del BF16 completo; el PLE de 20,80 GB queda en RAM via `mmap` (0,0 GiB de VRAM).
- Presupuesto total con contexto: 34,80 GB con KV de 64K; 35,81 GB con KV de 262K; 39,83 GB con KV de 1M (GLC-KV, compresion 4x).
- GPU recomendadas: una unica GPU de 48 GB (RTX PRO 6000 Blackwell, clase A6000) o 64 GB; el modelo padre BF16 requiere 113,65 GB, por lo que la compresion habilita hardware de una sola tarjeta.
- Consumer GPU: no cabe en RTX 4090 de 24 GB segun los datos publicados; no hay informacion de una variante que quepa en 24 GB.
- Apple Silicon: compatible con MLX para Mac de 64 GB de RAM.
- Opciones de despliegue: transformers, vLLM, SGLang, MLX; kernels nativos CUDA y Metal para BW16-Pack6.
- Latencia y throughput: no se publican cifras de tokens por segundo; solo las aceleraciones de GEMV indicadas (1,30x-1,40x frente al kernel de referencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen4-35B-A3B-Facet | 35B totales / ~3B activos (no verificado) | hasta 1M (presupuesto KV) | ARC 95,5 / MMLU 75,5 / GSM8K 98,44 / HumanEval 90 | Apache 2.0 | Hugging Face, 117 descargas |
| Qwen/Qwen4-35B-A3B (modelo padre BF16) | 35B totales / ~3B activos (no verificado) | no disponible | ARC 95,5 / MMLU 77,0 / GSM8K 95,31 / HumanEval 85,0 | Apache 2.0 (segun el modelo base) | Hugging Face |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks y de VRAM son declaraciones del autor no verificadas de forma independiente; el campo `verified` es `false` en el model-index.
- La "certificacion sin perdida" se refiere a la fidelidad frente al modelo padre en las metricas reportadas, no a una ausencia absoluta de cambios: MMLU cae 1,50 puntos y el acuerdo top-1 es del 95,73 %, lo que implica divergencias en algunas generaciones.
- Las evaluaciones tienen muestras pequenas (N=200 en ARC y MMLU, N=64 en GSM8K, N=40 en HumanEval), por lo que la varianza estadistica es apreciable.
- El modelo requiere kernels personalizados (BW16-Pack6 en CUDA o Metal) y un archivo `ple.glcu` de 20,80 GB en disco y RAM; los motores genericos sin soporte de estos kernels no podran cargarlo.
- El repo ocupa 107,1 GB, lo que exige almacenamiento significativo ademas de los pesos en GPU.
- Sesgos conocidos: no se documentan sesgos especificos; al derivar de Qwen4-35B-A3B, hereda los del modelo base, no disponibles en esta informacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas: el soporte se declara para ingles, chino y multilingue, pero no se detallan niveles de calidad por idioma; el castellano no figura de forma explicita.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso.
- Para produccion: la madurez del formato BW16-Pack6 y la dependencia de kernels propios implican un riesgo de integracion; conviene validar el comportamiento en el dominio concreto antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen4-35B-A3B-Facet
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receipts de benchmarks citados en la model card: `bench_orig_bf16.json`, `bench_orig_facet_fixed.json` y `gpu_vram_and_kernel_bench.json` (en el repositorio del modelo)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
