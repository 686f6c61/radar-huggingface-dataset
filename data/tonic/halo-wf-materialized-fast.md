# Tonic/halo-wf-materialized-fast

## Resumen

`Tonic/halo-wf-materialized-fast` es un checkpoint de 4.022.468.096 parámetros derivado de `Qwen/Qwen3-4B-Instruct-2507` mediante una técnica experimental de "escritura en espacio de pesos" (weight-space) desarrollada en el contexto de la competición Halo y la colección EuskalQuant. El autor, Tonic, entrena dos adaptadores LoRA sobre el modelo base: un escritor W que genera kernels CUDA y un escritor F que emite los bits crudos de bloques de pesos a partir de coordenadas y estadísticas, que después se materializan en un checkpoint completo.

El resultado es un modelo de la familia Qwen3 con arquitectura de 36 capas y dimensión oculta 2560, pesos en formato safetensors y licencia Apache 2.0. Su relevancia es metodológica más que de rendimiento: demuestra que la materialización de pesos generados por un adaptador produce un checkpoint funcional con una ratio de perplejidad de 0,9998 frente al ancestro, es decir, prácticamente sin degradación. La variante "fast" empareja el escritor F con el brazo de kernel `w-sft-fast`, que reporta una aceleración de 3,21x en el kernel evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3, 36 capas x 2560 de dimensión oculta |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 8,1 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Instruct-2507` y conserva su arquitectura: 36 capas con dimensión oculta de 2560, sin cambios en la forma del checkpoint (el fichero de pesos mide 8,045 GB, idéntico al del modelo original). La innovación no está en la arquitectura sino en el procedimiento de generación de pesos.

Se entrenaron dos adaptadores LoRA con SFT de Halo sobre trayectorias generadas. El adaptador W (kernel-writer) recibe un prompt y emite un kernel CUDA para una primitiva de GPU, entrenado con pares (prompt, kernel de referencia + benchmark) y evaluado sobre un conjunto de kernels reservado. El adaptador F (weight-bit-writer) recibe coordenadas de bloque y estadísticas y emite los bits crudos de un bloque de pesos; el modo "stats-prompt" mantiene los bits bien formados con una tasa de parseo cercana al 100 %. Los bloques generados se parsean y se materializan en un checkpoint completo. Esta variante empareja el escritor F con los kernels `Tonic/halo-kernel-w-sft-fast`.

## Capacidades

- Generación de texto conversacional heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y matemáticas: capacidades propias de la familia Qwen3 Instruct, no verificadas en la información proporcionada para este checkpoint.
- Generación de código: el adaptador W produce kernels CUDA, pero esa capacidad reside en el adaptador, no necesariamente en el checkpoint materializado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en técnicas de weight-space: el checkpoint sirve como referencia reproducible para estudiar si la materialización de pesos generados por un adaptador LoRA preserva el comportamiento del modelo base, con una ratio de perplejidad de 0,9998 como métrica de control.
- Evaluación de kernels CUDA generados: el brazo `w-sft-fast` reporta una aceleración de 3,21x en el kernel evaluado, útil para experimentos de generación automática de kernels de GPU.
- Reproducción de la competición Halo: el repositorio de código incluye scripts de materialización y evaluación head-to-head (`daytona_materialize.py`, `daytona_eval_h2h.py`) que permiten replicar el pipeline completo.
- Generación de texto conversacional en entornos de desarrollo: al conservar la forma y el comportamiento del base Qwen3-4B-Instruct, puede usarse como sustituto en pruebas de integración con `transformers` y `device_map="auto"`.
- Punto de partida para crear variantes propias: el Space EuskalQuant permite materializar nuevas variantes con este escritor, por lo que el checkpoint actúa como ejemplo de referencia del flujo.
- Comparación de métodos de compresión y materialización: la tabla del autor frente al modelo original (mismo tamaño, misma forma, perplejidad casi idéntica) lo convierte en una línea base para comparar otras técnicas de espacio de pesos.

## Benchmarks y rendimiento

| Metrica | Materializado (este repo) | Modelo original | Delta |
|---|---|---|---|
| Tamano del fichero de pesos | 8,045 GB | 8,045 GB | identico |
| Arquitectura | 36 capas x 2560 | 36 capas x 2560 | misma forma |
| Perplejidad (ratio) | 0,9998 | 1,0 | -0,02 % |
| Velocidad de kernel | brazo W fast (3,21x) | base | ver wf-v2 |

Condiciones de evaluación: mismo harness, mismo conjunto de semillas, comparación head-to-head frente al ancestro de cada familia; los JSON están en el dataset `Tonic/halo-demo-v1`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 10-12 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 con margen amplio.
- GPU de consumo: cabe en RTX 4090 y en GPUs de 16 GB en fp16 con contexto moderado; en GPUs de 8-12 GB sería necesario cuantizar, aunque no se documentan cuantizaciones publicadas para este checkpoint.
- Opciones de despliegue: `transformers` con `device_map="auto"` (documentado en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), y en principio vLLM o llama.cpp si se generan conversiones GGUF, no documentadas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-wf-materialized-fast | 4,02 B | no disponible | ppl ratio 0,9998 vs base; kernel 3,21x | apache-2.0 | Hugging Face (727 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | no disponible | modelo base de referencia | apache-2.0 | Hugging Face |
| Variantes Halo del catalogo EuskalQuant | 4,02 B (derivadas) | no disponible | comparadas en `halo-demo-v1` | apache-2.0 | Coleccion EuskalQuant |

La comparativa directa más relevante es frente a `Qwen/Qwen3-4B-Instruct-2507`: mismo tamaño, misma arquitectura y perplejidad prácticamente idéntica, con la diferencia del brazo de kernel rápido. No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto experimental de competición: la model card no documenta evaluación estándar (MMLU, HumanEval, GSM8K), por lo que su calidad fuera del harness de evaluación no está verificada.
- La perplejidad se reporta como ratio frente al ancestro en un harness concreto y un conjunto de semillas; no es una medida absoluta de calidad.
- No se documentan idiomas soportados ni longitud de contexto; hereda presumiblemente los del base, pero no está confirmado en la información disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Sesgos: no documentados.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El procedimiento de materialización depende de adaptadores LoRA y de un Space concreto (EuskalQuant); la reproducibilidad fuera de ese entorno no está garantizada.
- El repositorio tiene 0 likes y 727 descargas, lo que sugiere un uso muy limitado y poca validación comunitaria.
- La fecha de creación indicada en el Hub (2026-12-12) debe tratarse con cautela como metadato.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-wf-materialized-fast
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de evaluación: https://huggingface.co/datasets/Tonic/halo-demo-v1
- Space EuskalQuant: https://huggingface.co/spaces/Tonic/euskalquant
- Colección EuskalQuant: https://huggingface.co/collections/Tonic/euskalquant-halo-weight-space-assets
- Código y explainer: https://github.com/Josephrp/halo-1/tree/submission
- Explicación detallada: https://github.com/Josephrp/halo-1/tree/submission/EXPLAINER.md
