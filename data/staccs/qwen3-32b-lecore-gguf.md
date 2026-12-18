# staccs/Qwen3-32B-lecore-GGUF

## Resumen

`staccs/Qwen3-32B-lecore-GGUF` es una cuantizacion GGUF experimental publicada por el usuario staccs a partir del modelo base `Qwen/Qwen3-32B` de Alibaba Qwen. El repositorio se presenta explicitamente como un "open bake" en estado abierto: la model card indica que la construccion de la "circuit" (un conjunto de tensores propietarios que el autor afirma incorporar) no ha superado ninguna de las pruebas de verificacion definidas por el propio autor, y que la revision actual es una revision de tarjeta sin cambios en los pesos. Se distribuye bajo licencia Apache 2.0 y esta etiquetado unicamente para ingles.

El modelo hereda la arquitectura de Qwen3-32B, un transformer denso de 32.762.123.264 parametros (unos 32,8 mil millones) con familia `Qwen3ForCausalLM` y `model_type: qwen3`. El repositorio ocupa 35,9 GB e incluye dos variantes cuantizadas: `lecore-mix` (12,22 GiB de pesos, 14,22 GiB totales) y `Q4_K_M` (18,40 GiB de pesos, 20,40 GiB totales). Su relevancia practica es limitada: las mediciones publicadas por el autor muestran un deterioro severo en GSM8K respecto a una cuantizacion de 3 bits simulada, y las afirmaciones sobre circuitos SHA-256/QWork/Leanify estan retiradas para este commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia `Qwen3ForCausalLM` (`model_type: qwen3`) |
| Parametros totales | 32.762.123.264 (32,8 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `lecore-mix` (12,22 GiB), `Q4_K_M` (18,40 GiB) |
| Idiomas soportados | Ingles (`en`) segun metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`); el repo incluye ademas un archivo `model-qwencoin-circuits.safetensors` sin manifiesto asociado |

## Arquitectura y entrenamiento

El modelo base es Qwen3-32B, un transformer causal denso de 32,8 mil millones de parametros. El autor no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; toda esa informacion corresponde al modelo upstream `Qwen/Qwen3-32B` y no se reproduce en el repositorio. La model card indica que el modelo no esta "abliterated" (es el base sin modificaciones de ese tipo) y que la plantilla de chat no existe upstream.

La innovacion declarada por el autor es la incorporacion de una "circuit" con componentes SHA-256, QWork/1 y Leanify/1, supuestamente ejecutada por el forward pass mediante un slot de tool calling nativo de la familia (`<tool_call>{"name":...,"arguments":...}</tool_call>`). Sin embargo, la propia tabla de estado ("Gate") del repositorio marca `forward-reads-circuit` como **fail**, `stock-loader` como pendiente, `base-identity` como pendiente y las pruebas `sha256-trace`, `leanify-trace` y `node-invariant` como pendientes. El autor indica que la construccion no produjo tensores verificables y que las afirmaciones previas sobre circuitos en los pesos quedan retiradas para este commit. No hay evidencia publicada de que la circuit funcione.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3-32B.
- Razonamiento y matematicas: el modelo base soporta razonamiento; la cuantizacion `lecore-mix` muestra un rendimiento muy degradado en GSM8K segun las mediciones del autor (25,0% strict, 44,0% flexible).
- Codigo: capacidad heredada del base Qwen3-32B, no verificada en este repositorio.
- Tool calling / function calling: la model card describe un slot de tool nativo con sintaxis `qwen_hermes` / `qwen_hermes_json`, pero el item `tool-slot` de la work list esta abierto y no hay evidencia de que el modelo emita llamadas correctas.
- Agentes y razonamiento multi-paso: no verificado en este repositorio.
- Multilingue: los metadatos declaran unicamente ingles.
- Capacidades especiales declaradas (SHA-256, QWork/1, Leanify/1): no verificadas; el gate las marca como fallidas o pendientes.

## Casos de uso

- Evaluacion de cuantizaciones GGUF: el repositorio sirve como caso de estudio de una cuantizacion experimental (`lecore-mix`) frente a `Q4_K_M`, util para investigadores que comparan esquemas de cuantizacion en modelos de 32B.
- Despliegue local en GPUs de 24 GB: la variante `lecore-mix` (14,22 GiB totales) cabe en una RTX 3090/4090 de 24 GB y permite ejecutar un modelo de 32B en hardware de consumo mediante llama.cpp.
- Despliegue en Apple Silicon de 36 GB: la model card indica que en un Mac de 36 GB la variante `lecore-mix` es la que cabe, util para inferencia local en equipos con memoria unificada.
- Pruebas de tool calling en llama.cpp: el autor describe un slot de tool con sintaxis `qwen_hermes`, aunque no hay evidencia de que funcione; solo seria adecuado para experimentacion, no para produccion.
- Integracion via Ollama o LM Studio: el repositorio proporciona instrucciones de `Modelfile` para Ollama y busqueda directa en LM Studio, lo que facilita pruebas rapidas de la cuantizacion.
- Referencia negativa en benchmarks: los resultados publicados (MMLU 80,0%, GSM8K 25,0% strict) documentan el coste de la cuantizacion `lecore-mix` frente a una cuantizacion de 3 bits simulada (83,0% strict), util para calibrar expectativas sobre cuantizaciones agresivas.

## Benchmarks y rendimiento

Datos publicados por el autor con `lm-eval-harness 0.4.9`, sobre los pesos enviados dequantizados a bf16 en GPU. MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). El autor advierte de un ruido de muestreo de ±2-4 puntos por usar subconjuntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| `leCore mix` (este repo) | 80,0% | 25,0% | 44,0% |
| 3-bit affine stock, grupo 64 (simulado) | 80,9% | 83,0% | 78,0% |

La caida en GSM8K (de 83,0% a 25,0% strict) es el dato mas relevante: la cuantizacion `lecore-mix` degrada gravemente el razonamiento matematico respecto a una cuantizacion de 3 bits convencional simulada.

## Requisitos de hardware

- VRAM estimada: `lecore-mix` requiere 14,22 GiB totales; `Q4_K_M` requiere 20,40 GiB totales (segun la tabla del autor).
- GPU recomendadas: cualquier GPU con 24 GB o mas (RTX 3090, RTX 4090, A5000) para `lecore-mix`; 36 GB o mas (A6000, A100 40GB) para `Q4_K_M` con margen.
- Consumer GPU: si, `lecore-mix` cabe en una RTX 4090 de 24 GB; `Q4_K_M` cabe ajustado en 24 GB y con holgura en 36 GB.
- Apple Silicon: la model card indica que en un Mac de 36 GB cabe `lecore-mix`; el autor menciona soporte para Metal y Vulkan.
- Opciones de despliegue: llama.cpp (builds HIP, Vulkan y Metal), Ollama (`ollama run hf.co/staccs/Qwen3-32B-lecore-GGUF:Q4_K_M`), LM Studio. El autor menciona TensorFold (ROCm, MLX, MPS) como "coming", con PRs abiertos y sin tokens generados aun desde ningun checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `staccs/Qwen3-32B-lecore-GGUF` | 32,8 B (denso) | No disponible | 80,0% (subconjunto) | 25,0% strict | Apache 2.0 | GGUF en Hub |
| `Qwen/Qwen3-32B` (base upstream) | 32,8 B (denso) | No disponible en la informacion | No disponible | No disponible | Apache 2.0 | Safetensors en Hub |
| Cuantizacion 3-bit affine stock, grupo 64 (simulada) | 32,8 B | No disponible | 80,9% (subconjunto) | 83,0% strict | No aplica (simulacion) | No distribuida |

No se dispone de datos de benchmarks del modelo base Qwen3-32B en la informacion proporcionada, por lo que no es posible comparar directamente la degradacion introducida por la cuantizacion frente al original.

## Limitaciones y advertencias

- Estado de verificacion: la tabla "Gate" del propio autor marca `forward-reads-circuit` como fail y cinco pruebas como pendientes; las afirmaciones sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos estan retiradas para este commit.
- Degradacion en razonamiento matematico: GSM8K strict cae al 25,0% frente al 83,0% de una cuantizacion de 3 bits simulada, lo que desaconseja su uso en tareas de matematicas o razonamiento numerico.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el estado experimental de la cuantizacion aumenta la incertidumbre.
- Idioma: los metadatos declaran solo ingles; no hay evidencia de capacidades multilingues.
- Tool calling: el slot de tool descrito por el autor no esta verificado; no debe asumirse que el modelo emita llamadas validas.
- Licencia: Apache 2.0 permite uso comercial, pero el estado experimental y las afirmaciones no verificadas hacen desaconsejable su uso en produccion.
- Archivo huerfano: el repositorio incluye `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, lo que anade incertidumbre sobre el contenido real de los pesos.
- Ruido de benchmarks: los resultados se obtuvieron sobre subconjuntos (10 preguntas por materia en MMLU, 100 problemas en GSM8K), con ±2-4 puntos de ruido de muestreo segun el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3-32B-lecore-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- TensorFold PR #4: https://github.com/staccDOTsol/TensorFold/pull/4
- TensorFold PR #5: https://github.com/staccDOTsol/TensorFold/pull/5
- TensorFold PR #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Radio del autor (enlace promocional de la model card): https://fullstacc.fun
