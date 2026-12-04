# p-hoep/jevma-4-E2B-it-L25-MLX-mixed_2_6

## Resumen

Jevma-4-E2B-it-L25-MLX-mixed_2_6 es una variante experimental de cuantización mixta 2/6 bits del modelo Jevma-4-E2B-it-L25, un modelo de decisión probabilística ("Jev", System 1) construido por el autor p-hoep a partir de `google/gemma-4-E2B-it`. El modelo base se obtiene podando el decoder de Gemma 4 E2B a una variante solo texto (`Gemma4TextModel`) y acoplándole una cabeza MLP de decisión en float32 (`1536 → 512 → 10`) que permite elegir entre 2 y 10 opciones mediante enmascaramiento dinámico de logits. El resultado no es un modelo generativo general, sino un clasificador de decisión de un solo paso pensado para baja latencia.

Esta variante concreta aplica cuantización mixta de 2 y 6 bits con la librería MLX para Apple Silicon, reduciendo el peso en disco a 1,08 GB (repo de 1,2 GB). El autor la marca explícitamente como experimental y no recomendada para producción: la cuantización post-entrenamiento a 2 bits degrada los Per-Layer Embeddings de Gemma 4 E2B y baja la precisión de humo a 3/8. Para uso real recomienda la variante `L25-MLX-4bit` (1,76 GB).

La relevancia de esta ficha es acotada: sirve como referencia de una familia de modelos de decisión de bajo coste computacional, con resultados publicados en el benchmark JevBench sobre 231 tareas, y como ejemplo de hasta dónde se puede comprimir un modelo sin colapsar su utilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma4TextModel, solo texto) con cabeza MLP de decisión (1536 → 512 → 10) en float32 |
| Parametros totales | 3.303.875.865 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 2/6 bits (MLX); familia con 3, 4, 6 y 8 bits y ONNX Q4 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamaño en disco | 1,08 GB (repo 1,2 GB) |
| Tarea (pipeline) | text-classification |
| Modelo base | p-hoep/jevma-4-E2B-it-L25 |
| Dataset de entrenamiento | SargeDev/jev-distill-corpus-v3 |
| Benchmark | JevBench (231 tareas oficiales) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un decoder transformer de Gemma 4. El autor poda la torre a una variante solo texto (`Gemma4TextModel`) y la recorta a 25 capas (familia L25), frente a las 35 capas de la variante original. Sobre la salida del decoder se acopla una cabeza MLP de dos capas de 1536 a 512 a 10 dimensiones, mantenida en float32 sin cuantizar, que actúa como clasificador de decisión. El mecanismo de enmascaramiento dinámico de logits permite restringir la elección a entre 2 y 10 opciones por consulta, de modo que el modelo siempre devuelve una opción válida del conjunto dado.

El entrenamiento se realiza en un solo paso (single-pass) sobre el corpus `SargeDev/jev-distill-corpus-v3`, con calibración para producir distribuciones de probabilidad sobre las opciones. La metodología de cabeza de decisión MLP de un solo paso está inspirada en `AnkitNayak-dev/QJev-1.5B`. Esta variante concreta aplica además cuantización mixta post-entrenamiento de 2 y 6 bits con MLX; el autor advierte que el paso a 2 bits degrada los Per-Layer Embeddings del modelo base y reduce la precisión de humo a 3/8, por lo que la variante no se considera apta para producción.

## Capacidades

- Clasificación de decisión entre 2 y 10 opciones con distribución de probabilidad calibrada (ECE y Brier reportados en JevBench).
- Razonamiento probabilístico de un solo paso (System 1), sin cadena de pensamiento ni generación libre de texto.
- Salida con esquema estricto: 0 fallos de validación de esquema en las 231 tareas de JevBench.
- Baja latencia: 301,7 ms de mediana en Apple M2 para la variante MLX-4bit; la variante bf16 en RTX 5090 reporta 18,1 ms.
- Solo texto; sin capacidades de visión, audio ni tool calling.
- Solo inglés.
- No soporta agentes multi-paso ni razonamiento iterativo: es un clasificador de decisión puntual.

## Casos de uso

- Triaje de alertas en operaciones: dado un contexto de incidencia (por ejemplo, CPU al 100 % y pool de conexiones agotado) y un conjunto de acciones posibles, el modelo devuelve la opción más probable con una distribución calibrada, útil para enrutar alertas a runbooks.
- Enrutamiento de tickets de soporte: clasificar cada ticket en una de N colas (facturación, red, acceso, etc.) en un solo paso, con latencia de milisegundos en hardware Apple Silicon.
- Decisión de failover automatizado: elegir entre failover, reinicio o monitorización a partir de métricas textuales, usando la probabilidad como umbral de escalado a humano.
- Moderación de contenido por categorías: seleccionar entre un conjunto acotado de etiquetas de política con salida de probabilidad para priorizar revisión manual.
- Selección de respuesta en pipelines de QA: puntuar y elegir entre varias respuestas candidatas generadas por otro modelo, actuando como reranker de decisión.
- Control de calidad en clasificación de documentos: asignar una categoría entre opciones fijas con ECE bajo, para flujos donde la calibración importa más que la generación.
- Prototipado en navegador o en portátil: la familia incluye variantes ONNX Q4 ejecutables en WebGPU y variantes MLX para Mac, útiles para demos y pruebas sin GPU dedicada.

## Benchmarks y rendimiento

Resultados oficiales de JevBench (231 tareas: 48 easy, 72 original, 111 hard) para la familia L25. Esta variante mixed_2_6 no tiene fila propia en la tabla publicada; se incluyen las variantes de referencia.

| Variante / hardware | Disco (GB) | easy Acc | easy ECE | original Acc | original ECE | original Paraphrase | hard Acc | hard Brier | original p50 (ms) |
|---|---|---|---|---|---|---|---|---|---|
| L25 bf16 (RTX 5090) | 6,19 | 100,00 % | 0,0221 | 80,56 % | 0,0428 | — | 44,14 % | — | 18,1 |
| L25-MLX-4bit (Apple M2) | 1,76 | 100,00 % | 0,0423 | 80,56 % | 0,0723 | 88,9 % | 44,14 % | 0,6905 | 301,7 |
| L25-ONNX-Q4 (WebGPU/ORT) | 1,96 | 100,00 % | 0,0413 | 79,17 % | 0,0463 | 86,1 % | 42,34 % | 0,7108 | 209,0 (CUDA) |
| L25-MLX-6bit (Apple M2) | 2,53 | 100,00 % | 0,0220 | 80,56 % | 0,0596 | 83,3 % | 41,44 % | 0,7670 | 320,5 |
| L25-MLX-8bit (Apple M2) | 3,30 | 100,00 % | 0,0224 | 80,56 % | 0,0444 | 83,3 % | 41,44 % | 0,7861 | 453,1 |
| L25-MLX-3bit (Apple M2) | 1,38 | 97,92 % | 0,1598 | 72,22 % | 0,1888 | 77,8 % | 36,04 % | 0,6868 | 284,5 |
| mixed_2_6 (esta variante) | 1,08 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor solo reporta para esta variante una precisión de humo de 3/8, sin tabla completa de JevBench.

## Requisitos de hardware

- VRAM/RAM unificada: 1,08 GB de pesos en disco; inferencia en MLX sobre memoria unificada de Apple Silicon.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con MLX; la familia L25 bf16 corre en RTX 5090 con 6,19 GB.
- Cabe en GPU consumer: sí, en cualquier Mac con Apple Silicon; en GPU NVIDIA consumer mediante las variantes bf16/4bit/8bit de la familia (no esta variante MLX).
- Despliegue: librería `mlx` + `mlx-lm` con el wrapper `jevmma_mlx`; variantes alternativas en ONNX Runtime y WebGPU para navegador.
- Latencia: no reportada para esta variante; como referencia, la MLX-4bit da 301,7 ms p50 en M2 y la bf16 18,1 ms en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench original Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-MLX-mixed_2_6 (esta) | 3,30 B | no disponible | no disponible | Apache 2.0 | Hugging Face, MLX |
| jevma-4-E2B-it-L25-MLX-4bit | 3,30 B | no disponible | 80,56 % | Apache 2.0 | Hugging Face, MLX |
| jevma-4-E2B-it-L25 (bf16) | 3,30 B | no disponible | 80,56 % | Apache 2.0 | Hugging Face, CUDA |
| AnkitNayak-dev/QJev-1.5B | no disponible | no disponible | no disponible | no disponible | GitHub |

## Limitaciones y advertencias

- Marcada como experimental y no recomendada para producción por el propio autor: la cuantización a 2 bits degrada los Per-Layer Embeddings y baja la precisión de humo a 3/8.
- No es un modelo generativo: no produce texto libre, solo elige entre opciones dadas.
- Solo inglés; sin soporte multilingüe declarado.
- Solo texto; sin visión, audio ni tool calling.
- No apta para agentes multi-paso ni razonamiento iterativo.
- Riesgo de alucinación estructural limitado al conjunto de opciones, pero la calibración puede degradarse fuera de la distribución de entrenamiento (JevBench).
- Licencia Apache 2.0, compatible con uso comercial, pero el estado experimental desaconseja su despliegue sin validación propia.
- Sin datos publicados de contexto máximo ni de benchmarks completos para esta variante concreta.
- El repo tiene 5 descargas y 0 likes en el momento de la consulta: ecosistema muy reducido y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-mixed_2_6
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25
- Variante recomendada MLX-4bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-4bit
- Variante ONNX Q4: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-ONNX-Q4
- Modelo original Gemma 4 E2B: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Benchmark JevBench: https://github.com/fstandhartinger/jevbench
- Repositorio GitHub: https://github.com/P-Hoep/Jevmma-2b
- Demo en HF Space: https://huggingface.co/spaces/p-hoep/jevma-playground
- Demo en Cloudflare: https://jevma-playground.pages.dev
- Inspiración metodológica: https://github.com/AnkitNayak-dev/QJev-1.5B
- Todos los modelos Jevma: https://huggingface.co/p-hoep
