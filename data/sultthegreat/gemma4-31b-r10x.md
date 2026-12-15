# sultthegreat/gemma4-31b-r10x

## Resumen

`gemma4-31b-r10x` es una cuantización R10X del modelo denso `google/gemma-4-31B-it` de Google, publicada por el usuario `sultthegreat`. El checkpoint reduce el peso original de BF16 (aproximadamente 62,5 GB) a unos 25 GB, es decir, una compresión de en torno a 2,5x, manteniendo una calidad medida sobre un conjunto de prompts de evaluación. La técnica empleada es R10X, una cuantización basada en retículas diádicas (dyadic-lattice) con receta específica para modelos densos (`use_r10x=true`, `use_r10x_full=true`, `ssm_mode=false`).

El modelo se distribuye en formato Candle, con un binario de motor propio incluido en el repositorio (`bin/r5x-gemma4-engine`) y una receta de cuantización (`recipe.json`). No es un modelo nuevo entrenado desde cero: es un artefacto de cuantización que requiere el snapshot original `google/gemma-4-31B-it` en BF16 para ejecutarse, ya que los pesos no se redistribuyen completos.

Su relevancia radica en que demuestra que es posible ejecutar un modelo denso de 31B parámetros en hardware modesto (dos GPUs de 8 GiB, RTX 2080 SUPER + RTX 3060, 31 GiB de RAM) con calidad verificada, aunque a velocidades de decodificación muy bajas (0,1153 tok/s en la medición publicada). Es, por tanto, un artefacto orientado a verificación de calidad y experimentación, no a chat interactivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (60 capas ocultas), según la model card |
| Parametros totales | 31B (heredados del modelo base `google/gemma-4-31B-it`) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | R10X (retícula diádica, `use_r10x_full=true`); checkpoint de ~25 GB frente a ~62,5 GB en BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (con enlace a la licencia de Gemma) |
| Formato de pesos | Candle (checkpoint propio con `recipe.json`); requiere snapshot BF16 del modelo base |
| Libreria | candle |
| Tamano del repo | 26,5 GB |
| Modelo base | google/gemma-4-31B-it |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-31B-it`, un transformer denso de 31B parámetros con 60 capas ocultas. La model card del checkpoint cuantizado no detalla la composición del dataset de entrenamiento del modelo base, el número de tokens, ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original de Google y no se reproducen en esta ficha.

La innovación técnica de este artefacto es la cuantización R10X, una técnica de retícula diádica (dyadic-lattice) aplicada en modo denso completo (`use_r10x_full=true`), sin modo SSM (`ssm_mode=false`) y sin capas de expertos de dos pasadas. La receta se registra en `recipe.json`. El proceso de verificación compara el estudiante cuantizado con el profesor BF16 sobre los mismos tokens, midiendo perplejidad de respuesta, Top1/Top5 y divergencia KL. La model card documenta además un fallo de memoria (OOM) al cargar el profesor de 4,6 GB de forma ansiosa, resuelto con carga mmap perezosa por tensor.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Gemma 4 31B.
- Razonamiento y matemáticas (capacidades del modelo base; no se documentan métricas específicas en esta ficha).
- Generación de código (capacidad del modelo base; no verificada en los benchmarks publicados).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma (`en`).
- Modo de razonamiento (thinking): no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.
- Ejecución mediante motor Candle propio con comandos `generate`, `serve` y `gates`.

## Casos de uso

- Verificación de calidad de cuantización: el checkpoint incluye artefactos reproducibles (`verify.json`, `verify14.json`, `verify_v2.json`, `RUN.md`) que permiten replicar la comparación estudiante/profesor sobre los mismos tokens. Es adecuado para investigar técnicas de compresión de modelos densos de 31B.
- Experimentación en hardware de gama media: con dos GPUs de 8 GiB y 31 GiB de RAM se puede cargar y ejecutar el modelo, lo que permite probar modelos de 31B en equipos que no soportarían el BF16 completo.
- Evaluación offline por lotes: dado el throughput medido (0,1153 tok/s), el modelo es apto para generar respuestas en procesos batch sin requisitos de latencia, como la creación de datasets sintéticos o la evaluación de prompts.
- Investigación sobre retículas diádicas: el repositorio incluye la receta y el binario del motor, útil para estudiar el impacto de R10X en perplejidad y divergencia KL.
- Reproducción de pipelines de cuantización: el flujo documentado (`hf download`, `chmod`, ejecución del motor con `--recipe`) sirve como referencia para construir pipelines similares con Candle.
- Benchmarking de motores de inferencia: los logs de carga, prefill y decode (`gen24a.log`, `gen-pool23.log`) permiten comparar el rendimiento del motor Candle frente a otras alternativas.

## Benchmarks y rendimiento

Calidad medida sobre tres conjuntos de prompts, con estudiante y profesor emparejados en los mismos tokens:

| Conjunto | Métrica | Estudiante R10X | Profesor BF16 |
|---|---|---:|---:|
| 60 prompts (held-out, 2.844 tokens de respuesta) | Response PPL | 23,46 | 27,01 |
| 60 prompts | Top1 / Top5 | 87,84% / 97,03% | — |
| 60 prompts | KL(GT) | 0,5325 | — |
| 6 secuencias (375 tokens de respuesta) | Response PPL | 99,26 | 110,28 |
| 6 secuencias | Top1 / Top5 | 82,77% / 94,93% | — |
| 6 secuencias | KL(GT) | 0,8140 | — |
| 6 secuencias | final_h_cos | 0,9499 | — |
| 14 secuencias (686 tokens de respuesta) | Response PPL | 53,14 | 58,64 |
| 14 secuencias | Top1 / Top5 | 84,27% / 96,11% | — |
| 14 secuencias | KL(GT) | 0,6789 | — |

Rendimiento de generación (48 tokens, pool de slabs por defecto, `QNEST_DENSE_LAZY=1`, 2 GPUs de 8 GiB):

| Fase | Tiempo |
|---|---:|
| Carga | 64,14 s |
| Prefill (40 tokens) | 10,31 s |
| Decode | 416,23 s |
| Throughput | 0,1153 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa ~25 GB; con el pool de slabs por defecto cabe en 2 GPUs de 8 GiB (16 GiB totales) más RAM del sistema. El presupuesto `QNEST_DENSE_BUDGET_MB=6144` provoca OOM en tarjetas de 8 GiB.
- RAM del sistema: 31 GiB en la máquina de medición; el profesor BF16 de 4,6 GB se carga por mmap perezoso.
- GPU recomendadas: en la medición se usaron RTX 2080 SUPER + RTX 3060 (8 GiB cada una). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: sí, en el escenario de dos GPUs de 8 GiB descrito, aunque con rendimiento muy bajo.
- Opciones de despliegue: motor Candle incluido en `bin/r5x-gemma4-engine` (compilado con `--features cuda`); comandos `generate`, `serve` y `gates`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,1153 tok/s en decode con 48 tokens; carga de 64,14 s y prefill de 10,31 s. La model card advierte que el checkpoint no debe tratarse como modelo de chat interactivo hasta que mejore la planificación del motor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma4-31b-r10x | 31B (denso) | no disponible | Apache-2.0 | Candle (R10X) | Cuantización de Gemma 4 31B; ~25 GB; requiere snapshot BF16 del base |
| google/gemma-4-31B-it | 31B (denso) | no disponible | Apache-2.0 | BF16 (safetensors, presumible) | Modelo base original; ~62,5 GB; mayor requisito de memoria |
| Alternativas de cuantización de Gemma 4 31B (GGUF, AWQ, GPTQ) | 31B | no disponible | Apache-2.0 | GGUF / otros | No disponibles en la información proporcionada |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; heredados del modelo base Gemma 4 31B.
- Riesgo de alucinación: no cuantificado en la información disponible; los benchmarks publicados miden perplejidad y coincidencia Top1/Top5, no veracidad factual.
- Limitaciones de idioma: solo inglés (`en`).
- Limitaciones de contexto: la longitud de contexto no está documentada en esta ficha.
- Restricciones de licencia: Apache-2.0 con enlace a la licencia de Gemma; el código de cuantización, documentación y datos de benchmark del paquete R10X son MIT.
- Caveats de calidad: las perplejidades no son comparables entre ejecuciones (distintos conjuntos de tokens); que la PPL del estudiante sea inferior a la del profesor es un efecto de regularización por muestra pequeña, no evidencia de superioridad sobre BF16. La lectura soportada es que la calidad se mantiene con ~2,5x de compresión.
- Artefacto de medición: `final_h_cos` en `verify14.json` (0,019) y `verify_v2.json` (0,020) es un artefacto conocido del denominador del wrapper; debe usarse el valor de 6 secuencias (0,9499).
- Rendimiento: 0,1153 tok/s en decode; la model card recomienda no usarlo como modelo de chat interactivo.
- Dependencia del modelo base: el snapshot `google/gemma-4-31B-it` no se redistribuye; debe descargarse por separado.
- Muestras pequeñas: los benchmarks se basan en N=6 a 60 prompts; se invita a replicación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/sultthegreat/gemma4-31b-r10x
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Instrucciones de ejecución: `RUN.md` en el repositorio de Hugging Face
