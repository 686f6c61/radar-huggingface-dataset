# ShamelesAbyss/DeepSeek-R1-Distill-Qwen-7B-QMF

## Resumen

DeepSeek-R1-Distill-Qwen-7B-QMF es una cuantizacion experimental del modelo DeepSeek-R1-Distill-Qwen-7B, publicada por el usuario ShamelesAbyss bajo el marco Quantum Morph Laboratory (QML) v0.12.0. El modelo base es un transformer Qwen2 de 7.615.616.512 parametros (28 capas, hidden 3584, 4 cabezas KV, vocabulario 152.064) destilado por DeepSeek a partir de su modelo de razonamiento R1, y esta orientado a tareas de razonamiento y generacion de texto en ingles.

La contribucion de esta ficha no es un modelo nuevo, sino un formato de compresion propietario (QMF v1) implementado en Rust puro que reduce los 14,19 GiB de pesos BF16 originales a entre 2,46 y 2,68 GiB de VRAM, permitiendo ejecucion 100% en GPU en tarjetas consumer de 8 GiB. Se publican dos variantes: `int3-general` (INT3 con Hadamard + GPTQ, 3,25 bpp) y `qmr-300-general` (QMR-300 con MAP-B + GPTQ, 3,00 bpp).

Es relevante porque demuestra una via de cuantizacion agresiva con metricas de fidelidad numerica publicadas y verificables (perplejidad, KL de logits, acuerdo Top-1), aunque los resultados de benchmarks de razonamiento son muy pobres y el proyecto es experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only, 28 capas, hidden 3584, 4 cabezas KV) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (las evaluaciones se realizaron con ctx=2048 y ctx=8192) |
| Tipos de cuantizacion | INT3 General (Hadamard + GPTQ, 3,25 bpp) y QMR-300 General (MAP-B + GPTQ, 3,00 bpp); KV cache INT8 |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | QMF v1 (contenedor propietario de Quantum Morph Laboratory); el modelo base usa safetensors |
| Tamano del repo | 6,0 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (revision 916b56a44061fd5cd7d6a8fb632557ed4f724f60) |
| Libreria | quantum-morph-laboratory (qml 0.12.0) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only Qwen2 de 7.615.616.512 parametros con 28 capas, dimension oculta 3584, 4 cabezas KV y vocabulario de 152.064 tokens, derivado por destilacion del modelo de razonamiento DeepSeek-R1. No se dispone de informacion sobre el dataset de destilacion, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion de esta publicacion es el pipeline de cuantizacion QMF v1, implementado en Rust puro con `#![forbid(unsafe_code)]` y sin dependencias de Python. La variante `int3-general` combina transformada de Hadamard con GPTQ para cuantizar a 3 bits por parametro; `qmr-300-general` aplica una tecnica propia denominada MAP-B junto con GPTQ. El calibrado se realizo con un corpus de 6 documentos y 197 tokens (identidad de cache `9c7a2b7731ce11736195efce575d4b5560fc47a59bb157f76b96ea855a2cceaf`), lo que constituye un conjunto extremadamente pequeno y debe tenerse en cuenta al interpretar la fidelidad. El contenedor QMF incluye cabecera, directorio de tensores, escalas por bloque, metadatos y checksums CRC-32 por blob y de archivo completo.

## Capacidades

- Generacion de texto y razonamiento en cadena (el modelo base es un destilado de DeepSeek-R1 con modo de razonamiento; la model card menciona etiquetas think).
- Generacion de codigo y matematicas, heredadas del modelo base, aunque los benchmarks publicados muestran un rendimiento muy degradado tras la cuantizacion.
- Conversacion multi-turno (pipeline_tag: text-generation, tags conversational).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; las evaluaciones de razonamiento muestran resultados muy bajos.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidad especial: ejecucion 100% en GPU con KV cache INT8 y backend `GpuFull` (197 operadores GPU, 0 fallbacks a CPU).

## Casos de uso

- Evaluacion de tecnicas de cuantizacion extrema: investigadores que quieran reproducir o comparar los metodos Hadamard+GPTQ y MAP-B+GPTQ frente a alternativas como AWQ o GPTQ estandar, usando las metricas de fidelidad publicadas (KL de logits, acuerdo Top-1, perplejidad).
- Despliegue en portatiles con GPU de 8 GiB: el modelo cabe en 2,46-2,68 GiB de VRAM con ejecucion completa en GPU, lo que permite probar modelos de razonamiento de 7B en hardware consumer como una RTX 4070 Laptop.
- Prototipado de pipelines de generacion de texto en local: con 23-32 tok/s de decodificacion en `GpuFull`, es viable para demos y pruebas de concepto de generacion de texto en ingles.
- Investigacion sobre formatos de contenedor y compresion: el formato QMF v1 con checksums CRC-32 y directorio de tensores sirve como caso de estudio de ingenieria de formatos de pesos en Rust.
- Pruebas de razonamiento con presupuesto de tokens largo: las evaluaciones se hicieron con ctx=8192 y max_tokens=4096, por lo que puede usarse para estudiar el comportamiento de modelos destilados de R1 bajo cuantizacion agresiva.
- Benchmarking de backends de inferencia: la comparativa `GpuFull` frente a `gpu-hybrid` (8,85x-9,00x de speedup) es util para evaluar estrategias de residencia en GPU.

## Benchmarks y rendimiento

Fidelidad numerica frente a logits de referencia BF16 en streaming (Ref PPL = 14,007603), medido en Windows 11 con Intel Core i9-14900HX, 32 GiB RAM y NVIDIA GeForce RTX 4070 Laptop GPU 8 GiB (Vulkan):

| Variante | Error Frobenius relativo medio | PPL candidato | Ratio PPL | KL medio de logits | Acuerdo Top-1 | Coseno capa final | Fidelidad compuesta |
|---|---:|---:|---:|---:|---:|---:|---:|
| int3-general | 0,2326 | 15,337372 | 1,0949x | 0,260639 | 82,39% | 0,9300 | 86,86% |
| qmr-300-general | 0,2321 | 18,942105 | 1,3523x | 0,465759 | 75,00% | 0,8549 | 74,47% |

Benchmarks de tareas estandar (74 tareas + 12 casos de razonamiento, backend GPU):

| Variante | TITAN /12 | CHIMERA /12 | SCRIBE /16 | CONVERGENCE /24 | MICRO /10 | Velocidad |
|---|---:|---:|---:|---:|---:|---:|
| int3-general | 6/12 | 5/12 | 2/16 | 8/24 | 0/10 | ~25,5 tok/s |
| qmr-300-general | 5/12 | 4/12 | 3/16 | 5/24 | 0/10 | ~23,3-25,4 tok/s |

Evaluacion suplementaria de razonamiento DeepSeek (ctx=8192, max_tokens=4096, greedy, KV INT8):

| Variante | Pass estricto final | Exact match en caja (diagnostico) | Cierre de etiqueta think | Limite 4096 alcanzado | Lineas repetidas |
|---|---:|---:|---:|---:|---:|
| int3-general | 1/12 | 4/12 | 12/12 | 1 | 1 |
| qmr-300-general | 1/12 | 4/12 | 11/12 | 1 | 1 |

Paridad de backends (ctx=8192, KV int8, max_tokens=128): `qmr-300-general` obtuvo 128/128 tokens identicos entre `GpuFull` (28,93 tok/s) y `gpu-hybrid` (3,27 tok/s), un speedup de 8,85x. `int3-general` alcanzo 32,14 tok/s en `GpuFull` frente a 3,57 tok/s en `gpu-hybrid` (9,00x), aunque ambos backends divergieron en la formulacion desde el token 0.

## Requisitos de hardware

- VRAM de pesos: 2,68 GiB (`int3-general`) y 2,46 GiB (`qmr-300-general`); KV cache INT8 de 60.555.264 bytes en ctx=2048.
- GPU recomendadas: cualquier GPU con 8 GiB o mas; el autor verifico en NVIDIA GeForce RTX 4070 Laptop GPU 8 GiB via Vulkan. No se han publicado pruebas en A100, H100 u otras GPUs de datacenter.
- Cabe en GPU consumer: si, en tarjetas de 8 GiB (por ejemplo RTX 4070, RTX 3060 Ti/3070, RTX 4060 Ti 8 GB).
- Opciones de despliegue: motor propietario `qml` 0.12.0 (Windows `qml.exe`, SHA-256 `2c852ed6c019ff8b11ce51184a3cd084f44be1964c9ce8d6fb6fb65ec51ac1f0`), con backends `--backend gpu` (`GpuFull`) y `gpu-hybrid`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 23-32 tok/s en decodificacion con `GpuFull`; 3,27-3,57 tok/s con `gpu-hybrid`. No se proporcionan latencias de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-7B-QMF (int3-general) | 7,62B | no disponible | QMF v1 | MIT | PPL ratio 1,095x; Top-1 82,39%; 25,5 tok/s |
| DeepSeek-R1-Distill-Qwen-7B-QMF (qmr-300-general) | 7,62B | no disponible | QMF v1 | MIT | PPL ratio 1,352x; Top-1 75,00%; 23,3-28,9 tok/s |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,62B | no disponible | safetensors BF16 | MIT | no disponible en la informacion proporcionada (14,19 GiB) |

No se dispone de datos de benchmarks de terceros ni de comparativas con otras cuantizaciones (GGUF, AWQ, GPTQ estandar) en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion severa en tareas de razonamiento: 1/12 en el pass estricto y 4/12 en exact match diagnostico, con 0/10 en MICRO y 2-3/16 en SCRIBE. No es recomendable para produccion en tareas de razonamiento o matematicas.
- El calibrado se realizo con solo 6 documentos y 197 tokens, lo que puede limitar la generalizacion de las escalas de cuantizacion.
- La variante `qmr-300-general` tiene peor fidelidad (ratio PPL 1,352x, Top-1 75%) que `int3-general` (1,095x, 82,39%); el autor recomienda `int3-general` por su mayor retencion.
- Riesgo de alucinacion y de lineas repetidas: se detecto 1 flag de linea repetida y 1 caso que alcanzo el limite de 4096 tokens en ambas variantes.
- Idioma: solo ingles; no hay soporte multilingue declarado.
- Dependencia de un motor propietario (`qml` 0.12.0) con binario solo para Windows; no hay integracion con ecosistemas estandar de inferencia.
- Proyecto experimental con 105 descargas y 0 likes; sin validacion independiente de las metricas publicadas.
- La licencia MIT del modelo base se mantiene, pero el formato QMF y el motor `qml` son desarrollos propios del autor; conviene revisar sus terminos antes de uso comercial.
- No se especifica la longitud de contexto maxima del modelo cuantizado; las pruebas se limitaron a 2048 y 8192 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShamelesAbyss/DeepSeek-R1-Distill-Qwen-7B-QMF
- Repositorio GitHub de Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Release v0.12.0 CONVERGENCE: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases/tag/v0.12.0
- Coleccion en Hugging Face: https://huggingface.co/collections/ShamelesAbyss/quantum-morph-laboratory-6b15f26335f8a6a66b63fa0c
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
