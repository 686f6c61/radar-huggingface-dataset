# Reconvene6465/pplx-decider-flash-v1.3-text-mlx-8bit

## Resumen

`pplx-decider-flash-v1.3-text-mlx-8bit` es una cuantizacion de 8 bits en formato MLX del modelo `perplexity-ai/pplx-decider-flash-v1.3`, publicada por el usuario Reconvene6465. No es un modelo generativo: es un modelo de clasificacion y puntuacion de texto que, dado un fragmento y una lista de preguntas o rubricas, ejecuta un unico forward pass y devuelve probabilidades calibradas directamente desde su cabeza de lectura (readout head), sin generar texto ni JSON de forma autoregresiva.

La relevancia practica esta en su eficiencia: reduce los pesos de 9,08 GB (BF16 con torre de vision) a 4,47 GB, elimina la torre de vision y permite ejecutar puntuacion de rubricas sobre Apple Silicon con unos 5,5 GiB de memoria unificada en pico y unos 0,6 segundos por inferencia. La arquitectura subyacente se etiqueta como `qwen3_5` y el modelo base usa atencion completa no causal sobre los tokens de contexto y pregunta.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion completa no causal (etiqueta `qwen3_5`); incluye cabeza de lectura para scoring |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); cabeza de lectura y normas sin cuantizar en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 4,5 GB |

## Arquitectura y entrenamiento

El modelo base `perplexity-ai/pplx-decider-flash-v1.3` es un modelo de decision y puntuacion de texto con atencion completa no causal sobre el contexto y las preguntas, lo que permite que cada token de pregunta atienda a todo el fragmento y a las demas preguntas del bloque. La conversion a MLX cuantiza 249 capas a 8 bits, con un error maximo de tensor RMSE de 0,00022 y error absoluto maximo de 0,0044, sin NaN ni Inf. La cabeza de lectura y las normas se mantienen en BF16 con error de cuantizacion nulo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que no se entrenaron ni ajustaron pesos sobre los conjuntos de evaluacion mostrados; el ajuste de rubricas y parametros se hizo sobre splits de desarrollo. Existe un script de conversion reproducible, CLI y tests en el repositorio `GoWithitRoger/pplx-decider-mlx`.

## Capacidades

- Puntuacion de texto con rubricas personalizadas: devuelve scores calibrados y distribuciones de probabilidad por categoria.
- Clasificacion binaria (si/no) mediante preguntas de tipo `noul`.
- Seleccion entre opciones mediante el modo `choice`.
- Aislamiento de preguntas (`decide_isolated`) para que el orden y el batching de rubricas no afecten a los resultados.
- Ejecucion en un unico forward pass, sin generacion autoregresiva.
- Soporte de multiples rubricas sobre el mismo texto en una sola llamada.
- Solo texto: la torre de vision del modelo base ha sido eliminada en esta version.
- No dispone de tool calling, capacidades de agente ni modo de razonamiento extendido segun la informacion disponible.

## Casos de uso

- Extraccion de decisiones en reuniones: dado un transcript, aplicar rubricas de tipo `score` 0-3 para detectar si se ha alcanzado una decision concreta; el modelo obtuvo AUROC 0,7359 en el benchmark AMI de reuniones no vistas.
- Deteccion de problemas y bloqueos en transcripciones: usar la rubrica `problems_blockers` para marcar ventanas de 30 segundos con tensiones o impedimentos; AUROC 0,7891 en el mismo benchmark.
- Identificacion de compromisos y action items: aplicar la rubrica `commitments` sobre segmentos de reunion para localizar promesas o tareas asignadas; AUROC 0,8792.
- Triaje de tickets de soporte: clasificar tickets con preguntas binarias (por ejemplo, si el usuario ha acordado una restriccion concreta) y obtener probabilidades calibradas para priorizar colas.
- Reranking de fragmentos recuperados: usar el modo `choice` para ordenar pasajes candidatos segun su relevancia a una pregunta, integrándolo en un pipeline RAG.
- Evaluacion de calidad de contenido: puntuar resumenes, respuestas o articulos contra rubricas definidas por el equipo, con scores numericos comparables entre lotes.
- Moderacion y control de calidad en anotacion: verificar automaticamente si un texto cumple criterios definidos antes de pasar a revision humana, aprovechando la baja latencia (0,6 s por inferencia en Apple Silicon).

## Benchmarks y rendimiento

Evaluacion sobre 12 reuniones AMI de test no vistas (754 ventanas de 30 segundos, 2.000 bootstraps agrupados por reunion, correccion de Holm a 3 vias). Las rubricas y parametros se seleccionaron en 12 reuniones de desarrollo (670 ventanas) antes de la evaluacion.

| Tarea (n positivos / 754) | Este modelo (MLX-8bit) | Baseline comparado | Lift (ΔAUROC, p_holm) | Baseline posicional/longitud (C0_meta) |
|---|---|---|---|---|
| Decisiones (83) | AUROC 0,7359 [0,6823; 0,7986], PR 0,2713 | Conteo de palabras clave (0,5687); rubrica `decisions_v1` (0,6733) | +0,1672 vs palabras clave (p=0,0015); +0,0626 vs v1 (p=0,0270) | 0,6647; Δ = +0,0712 [-0,0331; +0,1799] (p=0,221) |
| Problemas / bloqueos (71) | AUROC 0,7891 [0,7423; 0,8453], PR 0,3331 | Rubrica `tension_v1` (0,6761) | +0,1129 (p=0,0015) | No medido |
| Action items (19) | AUROC 0,8792 [0,8198; 0,9424], PR 0,3210 | Conteo de palabras clave (0,6986) | no disponible (datos truncados) | No medido |

## Requisitos de hardware

- Memoria unificada pico: aproximadamente 5,5 GiB en Apple Silicon (segun la model card).
- Pesos en disco: 4,47 GB (4,18 GiB), frente a 9,08 GB del modelo base en BF16.
- Hardware objetivo: Apple Silicon con MLX; no se soporta CUDA en esta version.
- GPU consumer: cabe en Macs con al menos 8 GB de memoria unificada; no hay datos para GPUs NVIDIA en esta cuantizacion.
- Despliegue: libreria MLX y `mlx-lm`; el repositorio incluye CLI (`uv run --with git+https://github.com/GoWithitRoger/pplx-decider-mlx pplx-decider-score`) y un script `demo.py`.
- Latencia: aproximadamente 0,59-0,6 s por inferencia en un Mac de la serie M; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pplx-decider-flash-v1.3-text-mlx-8bit` (este) | no disponible | no disponible | AUROC 0,7359 en decisiones, 0,8792 en commitments (AMI test) | Apache 2.0 | Hugging Face, MLX |
| `perplexity-ai/pplx-decider-flash-v1.3` (base BF16) | no disponible | no disponible | Referencia BF16; soporta texto, imagen y `locate` | Apache 2.0 | Hugging Face, CUDA |
| Clasificadores de reunion basados en palabras clave (baseline) | no aplica | no aplica | AUROC 0,5687 en decisiones, 0,6986 en action items | no aplica | Implementacion ad hoc |

No se dispone de datos de otros clasificadores o rerankers comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: no procesa imagenes ni la operacion `locate` del modelo base.
- Requiere Apple Silicon y MLX; no es ejecutable en GPUs CUDA con este formato.
- El recuento de parametros no esta verificado y no debe inferirse de los pesos para estimar VRAM.
- La ventana de contexto no esta documentada; los fragmentos largos pueden requerir troceado.
- Los idiomas soportados no estan documentados; el benchmark se ha realizado sobre transcripciones en ingles (AMI).
- Riesgo de alucinacion bajo en el sentido generativo (no genera texto), pero las probabilidades calibradas dependen de la redaccion de las rubricas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `perplexity-ai/pplx-decider-flash-v1.3` antes de desplegar en produccion.
- El repositorio tiene 56 descargas y 0 likes, por lo que la validacion comunitaria es escasa.
- El rendimiento en tareas fuera del dominio de reuniones (soporte, moderacion, reranking) no ha sido medido en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Reconvene6465/pplx-decider-flash-v1.3-text-mlx-8bit
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Repositorio de conversion, CLI y tests: https://github.com/GoWithitRoger/pplx-decider-mlx
- Documentacion de `uv`: https://docs.astral.sh/uv/
