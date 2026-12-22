# zhangyubin/Qwen4-35B-A3B-LowVRAM-imatrix

## Resumen

Qwen4-35B-A3B-LowVRAM-imatrix es un repositorio de cuantizaciones GGUF de baja huella de memoria del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario zhangyubin. El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, acompanado de una tabla n-gram (engram) de 20.000 millones de parametros y un modulo MTP (multi-token prediction) de 2.000 millones. Su longitud de contexto nativa es de 1.048.576 tokens.

El proposito del repositorio es ofrecer versiones cuantizadas con calibracion imatrix bilingue (ingles y chino) que permitan ejecutar el modelo en GPU de consumo de 16 y 24 GB manteniendo una calidad cercana al modelo en BF16. Se publican tres niveles: Q4_K_M (33,60 GiB), IQ3_S (26,00 GiB) e IQ3_XXS (24,47 GiB), con evaluaciones de perplejidad, benchmarks funcionales y validacion de contexto largo hasta 512K tokens.

Es relevante porque documenta de forma exhaustiva el proceso de cuantizacion (cadena de custodia sha256, control en-only, preservacion de 19 tensores especiales en q8_0) y porque demuestra que un MoE de 35B puede ejecutarse en una RTX 4090 con contexto de 256K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp) con tabla n-gram/engram y modulo MTP |
| Parametros totales | 35B (modelo base); 56.376.690.560 parametros en los pesos del Hub |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens nativos; validado hasta 512K en Q4_K_M |
| Tipos de cuantizacion | Q4_K_M, IQ3_S, IQ3_XXS (k-quants e i-quants con imatrix) |
| Idiomas soportados | No disponible (calibracion bilingue EN+ZH, sin lista oficial de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. Ademas incorpora una tabla n-gram/engram de 20.000 millones de parametros que se mapea desde la RAM de la CPU en tiempo de ejecucion (aproximadamente 10-13 GB) y un modulo MTP de 2.000 millones de parametros. La arquitectura se identifica en llama.cpp como `qwen4exp` y requiere el commit `d26407674` o posterior.

La cuantizacion se realizo con llama.cpp (commit `d2640767401fd480bd939b18209b460b57a648a4`) sobre un corpus de calibracion publico bilingue: 19 libros de Gutenberg en ingles con resumenes modernos y 1867 articulos de Wikimedia en chino, intercalados (14,3 % de caracteres CJK), con 633 entradas de imatrix y 60 chunks. Se preservaron 19 tensores especiales de la arquitectura (output_hc_*, blk.40.*, nextn/MTP) en q8_0 mediante typefile para IQ3_S e IQ3_XXS. Se documento un control con calibracion solo en ingles: la perplejidad en held-out fue 10,3148 (bilingue) frente a 10,4219 (solo ingles), una mejora del 0,10 %; en chino la diferencia (12,4216 frente a 12,5302) no resulto estadisticamente significativa. El tipo Q3_K_M se excluyo por una anomalia de perplejidad del +35 %.

## Capacidades

- Generacion de texto conversacional y continuacion de texto en modo base.
- Razonamiento en modo thinking, con parametros de muestreo recomendados distintos para thinking (temperature=1.0, top_p=0.95, top_k=20) y no-thinking (temperature=0.7, top_p=0.80).
- Contexto largo validado con needle-in-a-haystack hasta 512K tokens en Q4_K_M sobre 4xA100, y hasta 256K en una GPU de 24 GB con cache KV q4_0.
- Capacidades multilingues parciales: calibracion y evaluacion en ingles y chino.
- Soporte de prediccion multi-token (MTP) integrado en la arquitectura.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el servidor `llama-server` con interfaz web de chat integrada.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Asistente conversacional local en GPU de 24 GB: con Q4_K_M (33,60 GiB en disco, 23,05 GiB medidos en VRAM con cache KV q4_0) se puede servir un chat multi-turno con contexto de 256K tokens en una RTX 4090 o RTX 3090, sin depender de la nube.
- Analisis de documentos extensos: la ventana de 256K-512K tokens permite cargar contratos, informes o bases de codigo completas y hacer preguntas sobre ellas con needle-in-a-haystack validado hasta 512K.
- Despliegue en estaciones de trabajo con 16 GB de VRAM: IQ3_XXS (24,47 GiB, validado a 128K con 14,67 GiB medidos) permite ejecutar el modelo en GPUs de 16 GB con una perdida de perplejidad del +6,8 % frente a BF16.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica sha256, corpus de calibracion, control en-only y resultados de perplejidad, lo que lo hace util como referencia reproducible para investigacion sobre imatrix y cuantizacion de MoE.
- Servidor local de generacion de texto compatible con API: `llama-server` expone un endpoint HTTP en el puerto 8080 con interfaz web, util para integrar el modelo en prototipos internos.
- Procesamiento bilingue ingles-chino: la calibracion bilingue y la evaluacion en ambos idiomas lo hacen adecuado para tareas mixtas EN/ZH, aunque la ganancia medida frente a calibracion solo en ingles es pequena.
- Experimentacion con contexto extremo en hardware limitado: la escalera de contexto validada por tarjeta (64K, 128K, 256K, 512K) sirve para planificar despliegues segun el presupuesto de VRAM.

## Benchmarks y rendimiento

| Metrica | Q4_K_M | IQ3_S | IQ3_XXS |
|---|---|---|---|
| Tamano del archivo | 36.078.191.904 B (33,60 GiB) | 27.906.443.296 B (26,00 GiB) | 26.274.740.256 B (24,47 GiB) |
| Perplejidad held-out | 10,3148 (+0,08 % vs BF16) | 10,6615 (+3,4 %) | 11,0034 (+6,8 %) |
| Suite funcional | 3/3 | no disponible | no disponible |
| Benchmark duro (44 preguntas) | 44/44 (x2 ejecuciones) | 43/44 (un fallo divulgado) | 44/44 |
| Contexto validado | 256K en 24 GB (512K extrapolado, ~25,8 GiB) | 64K | 128K en 16 GB (14,67 GiB) |

Control de calibracion: perplejidad held-out 10,3148 con imatrix bilingue frente a 10,4219 con imatrix solo en ingles (mejora del 0,10 %). En chino, 12,4216 ±0,1123 frente a 12,5302 ±0,1139 (mejora del 0,087 %, no significativa).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 23,05 GiB para Q4_K_M a 256K con cache KV q4_0; 14,67 GiB para IQ3_XXS a 128K; ~25,8 GiB extrapolados para Q4_K_M a 512K.
- GPU recomendadas: 24 GB (RTX 3090, RTX 4090) para Q4_K_M a 256K; 16 GB para IQ3_XXS o IQ3_S; 32 GB o mas para Q4_K_M a 512K. La validacion de contexto largo se realizo sobre 4xA100.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con Q4_K_M y en GPUs de 16 GB con IQ3_XXS.
- RAM del sistema: la tabla n-gram/engram de 20B se mapea desde RAM de CPU (~10-13 GB), por lo que se recomienda al menos esa cantidad de RAM libre.
- Opciones de despliegue: `llama-server` (recomendado, con interfaz web), llama.cpp, LM Studio, Ollama y koboldcpp, siempre que incluyan una version de llama.cpp con soporte `qwen4exp` (commit `d26407674` o posterior).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | safetensors (modelo base) | Referencia de calidad; no cabe en GPU de consumo |
| Qwen4-35B-A3B-LowVRAM-imatrix (este) | 35B totales / 3B activos | 1.048.576 (validado 64K-512K segun nivel) | Apache-2.0 | GGUF | Cuantizaciones Q4_K_M, IQ3_S, IQ3_XXS con imatrix bilingue |
| Alternativas de otros modelos MoE cuantizados | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion IQ3_XXS introduce una perdida de perplejidad del +6,8 % frente a BF16; IQ3_S, del +3,4 %. Solo Q4_K_M es practicamente sin perdida (+0,08 %).
- El tipo Q3_K_M se excluyo por una anomalia de perplejidad del +35 % en esta arquitectura; no debe usarse.
- Requiere una version reciente de llama.cpp (commit `d26407674` o posterior); versiones antiguas no cargan la arquitectura `qwen4exp`. LM Studio, Ollama y koboldcpp solo funcionan si empaquetan esa version.
- La tabla n-gram/engram de 20B se mapea desde RAM de CPU, lo que exige ~10-13 GB de RAM libre adicional.
- La ganancia de la calibracion bilingue frente a solo ingles no es estadisticamente significativa en los datos publicados.
- La lista oficial de idiomas soportados no esta disponible; la evaluacion se limita a ingles y chino.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan evaluaciones de sesgo ni de seguridad.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y las condiciones del autor deben verificarse antes de produccion.
- El repositorio tiene muy poca traccion (13 descargas, 2 likes) y fue creado en diciembre de 2026; la validacion por terceros es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zhangyubin/Qwen4-35B-A3B-LowVRAM-imatrix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentacion de recetas de bajo consumo de RAM: carpeta `docs/` del repositorio (no se proporciona URL directa)
- Archivo de asignacion de tensores especiales: `special-tensors-q8.txt` en el repositorio (no se proporciona URL directa)
