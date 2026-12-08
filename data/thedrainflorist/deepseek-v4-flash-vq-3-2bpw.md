# TheDrainFlorist/DeepSeek-V4-Flash-VQ-3.2bpw

## Resumen

DeepSeek-V4-Flash-VQ-3.2bpw es una cuantización vectorial del modelo DeepSeek-V4-Flash, publicada por el usuario independiente TheDrainFlorist. No se trata de un modelo entrenado desde cero, sino de una reconstrucción comprimida de los pesos oficiales de DeepSeek, pensada específicamente para ejecutarse en Apple Silicon mediante MLX. El objetivo es claro: reducir el peso del modelo oficial (unos 149 GiB con expertos en FP4 y atención en FP8) hasta unos 106,4 GiB de pesos de texto, de modo que quepa en un único Mac con 128 GB de memoria unificada.

La compresión se consigue con cuantización vectorial (VQ) sobre los expertos enrutados, con geometría d4/K2048 en la mayoría de capas y d4/K4096 en las capas 24-35, mientras que atención, experto compartido, router, embeddings y cabeza se mantienen en 8 bits afín. El resultado son 3,21 bits por peso. El modelo base declara 36.049.899.607 parámetros totales según los safetensors, y esta build conserva la arquitectura `deepseek_v4` del original.

La relevancia de esta ficha es doble: por un lado, muestra una técnica de compresión agresiva con evaluación rigurosa frente al profesor exacto (KL sobre logits cacheados); por otro, advierte de una dependencia crítica de runtime. Ni `mlx-lm` estándar ni `transformers` pueden cargar el modelo: hace falta Knurlogic 0.1.3 o superior, que implementa la arquitectura y la numerica de referencia de DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v4 (transformer con expertos enrutados y MTP), variante Flash |
| Parametros totales | 36.049.899.607 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion vectorial (VQ) d4/K2048 en expertos enrutados; d4/K4096 en capas 24-35; 8 bits afin en atencion, experto compartido, router, embeddings y cabeza; cabeza MTP con expertos en d4/K2048 (codigos de 11 bits) y proyecciones densas en 6 bits afin (grupo 64) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4-Flash, una arquitectura `deepseek_v4` con expertos enrutados (MoE) y una capa de prediccion multi-token (MTP). Esta build no entrena pesos nuevos: parte de la release oficial, convierte los expertos FP4 a layout MLX manteniendolos bit-identicos como mxfp4, desquantiza la atencion FP8 exactamente a bf16 y aplica cuantizacion vectorial sobre los expertos enrutados del tronco. La geometria elegida (d4/K2048, y d4/K4096 en las capas 24-35) se selecciono mediante un mapa leave-one-out por bandas de 12 capas que identifico las capas 24-35 como las mas sensibles.

Un detalle tecnico relevante es la numerica de referencia: el codigo de inferencia de DeepSeek aplica un clamp al SwiGLU tanto del experto compartido como de los enrutados, mientras que la implementacion `deepseek_v4` de `mlx-lm` deja el experto compartido sin clamp. El autor puntua todas las builds con el clamp activo, que se dispara en aproximadamente el 0,03% de las activaciones del experto compartido y mejora la prediccion del profesor en los tres corpus. Knurlogic aplica el clamp desde la version 0.1.3. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`).
- Razonamiento y generacion de codigo, inferidos de la evaluacion sobre corpus de prosa, codigo y literatura.
- Decodificacion especulativa mediante la cabeza MTP incluida (`mtp-head-q6.safetensors`), con tasa de aceptacion de 0,95 en un Mac y 0,885 en reparto entre dos Macs.
- Ejecucion en un unico equipo Apple Silicon con 128 GB de memoria unificada, o repartida entre dos Macs con tensor split (unos 54 GiB por equipo) sobre TCP o RDMA (Thunderbolt 5).
- Capacidades multilingues: solo ingles declarado; no hay evidencia de soporte de otros idiomas.
- Vision: no incluida. La build es solo texto, sin torre de vision.
- Tool calling, function calling y comportamiento agentico: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en un Mac de 128 GB: el modelo cabe entero en memoria unificada y permite ejecutar un modelo de 36.000 millones de parametros sin GPU dedicada, usando MLX y Knurlogic como runtime.
- Reparto entre dos estaciones Apple Silicon: con tensor split sobre Thunderbolt 5 o RDMA, dos Macs de 64 GB o mas pueden servir el modelo en paralelo, util para laboratorios con hardware Apple ya existente.
- Evaluacion de tecnicas de cuantizacion vectorial: la model card documenta KL frente al profesor, geometrias de codebook y seleccion de bandas por leave-one-out, lo que la convierte en referencia para investigar compresion de MoE.
- Generacion de codigo en local: el corpus de codigo muestra la menor degradacion relativa frente al profesor, adecuado para asistentes de programacion en entornos sin conectividad o con requisitos de privacidad.
- Prototipado de decodificacion especulativa: la cabeza MTP incluida permite medir aceleraciones (1,42x en M4 Max) y tasas de aceptacion en hardware Apple, como banco de pruebas de tecnicas de drafting.
- Experimentacion con arquitecturas no soportadas por `mlx-lm`: sirve para validar implementaciones de `deepseek_v4` en Knurlogic, incluyendo la numerica de referencia con clamp en el experto compartido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card indica explicitamente que no se han ejecutado benchmarks de tarea sobre esta build. Lo que si se publica es la divergencia KL frente al profesor exacto, en milinats por token, sobre tres corpus internos con 12.288 tokens por corpus y top-64 cacheado:

| Build | GiB (texto) | Prosa | Codigo | Literario | Media |
|---|---|---|---|---|---|
| mlx-community 8-bit-attention (mismos expertos FP4) | 144,4 | 7,2 | 3,3 | 1,2 | 3,9 |
| VQ uniforme d4/K256 (no publicada) | 79,9 | 622,3 | 140,6 | 400,5 | 387,8 |
| VQ uniforme d4/K2048 (no publicada) | 104,1 | 184,2 | 58,1 | 63,2 | 101,8 |
| VQ-3.2bpw (esta build) | 106,4 | 153,0 | 50,7 | 47,6 | 83,8 |

Perplejidad del profesor en estos corpus: prosa 2,329, codigo 1,560, literario 1,099. Deltas pareados frente a d4/K2048 uniforme en posiciones identicas: prosa t -8,0, codigo t -5,4, literario t -5,4, a cambio de +2,3 GiB. En velocidad, la decodificacion con drafting es aproximadamente 1,42x mas rapida que la decodificacion simple en un M4 Max (128 GB), greedy, 800 tokens y tres ejecuciones por brazo; no se reclama cifra absoluta de tokens por segundo.

## Requisitos de hardware

- VRAM o memoria unificada: 106,4 GiB de pesos de texto, residente aproximadamente igual; +2,38 GiB si se enlaza la cabeza MTP de drafting. Total de descarga 108,8 GiB.
- Equipo recomendado: un unico Apple Silicon con 128 GB de memoria unificada (validado en M4 Max de 128 GB).
- Reparto multi-equipo: tensor split de Knurlogic entre dos Macs, unos 54 GiB por equipo, sobre TCP o RDMA (Thunderbolt 5).
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por esta build, que depende de MLX y Apple Silicon.
- Opciones de despliegue: Knurlogic 0.1.3 o superior, que incluye la arquitectura `deepseek_v4`. `mlx-lm` estandar y `transformers` no pueden cargar el modelo.
- Latencia y throughput: no se declara cifra absoluta; solo la ratio de 1,42x con drafting frente a decodificacion simple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-VQ-3.2bpw (esta build) | 36.049.899.607 | no disponible | safetensors MLX, 106,4 GiB texto | MIT | Hugging Face, requiere Knurlogic |
| DeepSeek-V4-Flash oficial | no disponible | no disponible | FP4 expertos + FP8 atencion, unos 149 GiB | no disponible en la informacion | Hugging Face (deepseek-ai) |
| mlx-community 8-bit-attention conversion | mismos expertos FP4 | no disponible | MLX, 144,4 GiB | no disponible | Hugging Face (referenciada en la model card) |
| VQ uniforme d4/K2048 | misma base | no disponible | MLX, 104,1 GiB | no aplica (no publicada) | no disponible |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye alternativas de otros desarrolladores con las que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Runtime no estandar: la arquitectura `deepseek_v4` no esta en `mlx-lm` de serie ni registrada en `transformers`; sin Knurlogic 0.1.3 o superior el modelo no carga.
- Solo texto: no incluye torre de vision.
- Solo ingles declarado; el rendimiento en otros idiomas no esta documentado.
- Sin benchmarks de tarea: no hay datos de MMLU, HumanEval, GSM8K ni similares, por lo que el rendimiento en tareas reales no esta cuantificado.
- Divergencia frente al profesor: la media de KL es de 83,8 milinats por token, con peor comportamiento en prosa (153,0) que en codigo (50,7) y literatura (47,6); no es una copia exacta del modelo oficial.
- Dependencia de hardware Apple Silicon: no se puede desplegar en GPUs NVIDIA ni en servidores x86 convencionales con esta build.
- Licencia MIT declarada por el autor de la cuantizacion; conviene verificar las condiciones de la licencia del modelo base DeepSeek-V4-Flash antes de uso comercial, ya que la informacion disponible no detalla la licencia del original.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; son heredados del modelo base y no se han medido en esta build.
- Reproducibilidad parcial: dos builds intermedias del proceso de busqueda no se re-puntuan porque se ensamblaron con un runtime anterior y no se pueden reconstruir byte a byte.
- La evaluacion se basa en tres corpus internos del autor, no en suites publicas, lo que limita la comparabilidad externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheDrainFlorist/DeepSeek-V4-Flash-VQ-3.2bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Runtime Knurlogic: https://github.com/noahzelezny/Knurlogic
