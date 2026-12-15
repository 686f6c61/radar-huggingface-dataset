# Phocinae/Pagophilus

## Resumen

Phocinae-Pagophilus-v1 es un modelo discriminativo de decisión en chino desarrollado por Phocinae. No es un modelo generativo: recibe un estado estructurado (`state`) junto con un menú de preguntas y candidatos (`questions`) y devuelve, para cada pregunta, una distribución de probabilidad sobre los candidatos y su argmax. Está pensado para tareas de clasificación y puntuación de decisiones en conversaciones y flujos de trabajo en chino.

El modelo combina un backbone Transformer bidireccional con enmascaramiento de lenguaje (MLM) de 140,4 M de parámetros (d=576, L=26, 9 cabezas, vocabulario de 64.000, contexto de 2.048 tokens) con una cabeza de decisión tipada de 2 capas Transformer (8,3 M de parámetros). El total es de 148.722.049 parámetros en fp32. Los pesos se entrenaron desde cero, sin destilación ni pesos de terceros, y se publican bajo licencia Apache-2.0.

Su relevancia es acotada pero concreta: en la cara objetivo en chino (face3q) alcanza un 0,8906 de media en 3 semillas (0,8977 en la mejor semilla, s44), con un rendimiento especialmente alto en compuertas de seguridad/valor (`sg_gate` 0,9761) y selección de siguiente acción (`sg_action` 0,9627). En cambio, en benchmarks de decisión en inglés (DecisionBench, JevBench-231) queda cerca del azar, por lo que su uso debe restringirse al dominio y al idioma para los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Transformer bidireccional MLM (d=576, L=26, H=9, head_dim=64, FFN 2.304, RoPE θ=160.000, embeddings atados) + cabeza de decisión Transformer de 2 capas tipada (3 tipos de pregunta: choice/score/noul) |
| Parametros totales | 148.722.049 (backbone 140.408.640 + cabeza 8.313.409, fp32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (`max_len=2048`; `head_max_len=192` para pregunta+candidatos) |
| Tipos de cuantizacion | Weight-only int8 (paquete de 151,8 MB, sin aceleración) |
| Idiomas soportados | Chino (zh); inglés solo como prueba de estrés fuera de dominio |
| Licencia | Apache-2.0 (código, pesos y tokenizer) |
| Formato de pesos | PyTorch (repo de 1,8 GB; `infer.py` depende de torch, tokenizers y numpy) |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer bidireccional con objetivo MLM, de 26 capas, dimensión 576, 9 cabezas de atención de 64 dimensiones y FFN de 2.304 (4x). Usa RoPE con θ=160.000, embeddings atados y un vocabulario de 64.000 tokens (`tokenizer/sds64k.json`). Sobre ese backbone se añade una cabeza de decisión de 2 capas Transformer encoder con embedding de tipo de pregunta (3 clases: choice, score y noul) y un puntuador LayerNorm → Linear → GELU → Linear que produce una probabilidad por candidato.

El entrenamiento se realizó desde cero, sin destilación ni pesos de terceros. El checkpoint entregado corresponde al seed 44 y se obtuvo descongelando las últimas 4 capas del backbone junto con la cabeza durante 10 épocas. El punto de lectura de 500 M de tokens se eligió entre 200 M, 500 M y 970 M evaluando sobre face3q, y la receta de descongelado de las últimas 4 capas también se seleccionó sobre face3q. El modelo no genera texto libre: la salida es siempre `pred` + `probabilities` por pregunta. Las torres de visión y audio no participaron en el entrenamiento.

## Capacidades

- Puntuación y clasificación de decisiones de un solo paso sobre estado estructurado en chino (JSON o cadena) y menú de candidatos.
- Tres tipos de pregunta: `choice` (selección entre candidatos), `score` (puntuación) y `noul` (sin opción).
- Salida de distribución de probabilidad por candidato y argmax, apta para umbralización y revisión humana.
- Compuertas de seguridad y valor en chino (`sg_gate` 0,9761).
- Selección de siguiente acción en diálogo orientado a tareas (`sg_action` 0,9627).
- Procesamiento de estados largos hasta 2.048 tokens (truncado desde la cola si se excede).
- No soporta generación de texto libre, tool calling, agentes, planificación multi-paso, visión ni audio.

## Casos de uso

- Compuerta de seguridad y moderación en chino: el modelo puntúa si una acción o contenido debe bloquearse o permitirse (`sg_gate` 0,9761 en face3q). Adecuado porque devuelve probabilidad por candidato, lo que permite fijar umbrales y derivar a revisión humana los casos dudosos.
- Selección de siguiente acción en diálogos orientados a tareas: dado el estado de la conversación y un menú de acciones, el modelo elige la más probable (`sg_action` 0,9627). Encaja en flujos con candidatos acotados (2–24) y contexto inferior a 2.048 tokens.
- Puntuación offline por lotes: clasificación y ordenación de grandes volúmenes de estados y candidatos sin generación de texto, con coste de inferencia bajo (p50/p95 de 164,7/433,9 ms en CPU de 4 hilos).
- Enrutado de tickets o solicitudes: asignar cada entrada a una categoría de un menú predefinido, siempre que el dominio coincida con el de entrenamiento y se valide con un conjunto local etiquetado antes de producción.
- Filtrado previo en pipelines de anotación: priorizar qué casos requieren revisión humana según la probabilidad asignada, reduciendo el volumen de revisión manual.
- Evaluación de políticas o reglas: comparar el argmax del modelo con la decisión de una regla de negocio para detectar discrepancias y auditar el sistema.
- Clasificación de preferencias o valores en encuestas y formularios en chino, con candidatos cerrados y sin necesidad de texto generado.

## Benchmarks y rendimiento

Datos declarados por el autor (face3q, n=17.317 salvo indicación):

| Metrica | Valor |
|---|---|
| face3q media 3 semillas | 0,8906 (s42 0,8838 / s43 0,8904 / s44 0,8977) |
| face3q mejor semilla (s44, entregada) | 0,8977 (IC 95% [0,8932, 0,9021]; CE 0,9306; ECE 0,0858) |
| sg_gate | 0,9761 |
| sg_action | 0,9627 |
| da_nextact | 0,5069 |
| longdoc_longstate (n=818) | 0,4768 (IC 95% [0,4425, 0,5098]; CE 4,1455; ECE 0,4284) |
| DecisionBench completo (n=23.900) | 0,2377 (5.682/23.900) |
| DecisionBench binary | 0,4934 |
| DecisionBench candidate_selection | 0,1387 (línea de azar 0,1384) |
| DecisionBench ordinal | 0,1979 (línea de azar 0,2437) |
| JevBench-231 (s44) | 32,03% (74/231; línea de azar 31,76%) |

Referencias del autor: 421M Laya-FT con el mismo presupuesto de ajuste obtiene 0,8955 en face3q (diferencia de −0,23 pp frente a s44, McNemar p=0,34, empate estadístico). Phocinae-Sibirica-v1 obtiene 0,8874 de media en 3 semillas (mejor semilla 0,8944) y 30,30% en JevBench-231.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB en fp32 para los 148,7 M de parámetros, más activaciones; el paquete weight-only int8 ocupa 151,8 MB.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM libre; el modelo cabe en GPUs de consumo (RTX 3060, RTX 4090, etc.).
- CPU: funciona en CPU; el autor reporta p50/p95 de 164,7/433,9 ms con 4 hilos en un proceso de simulación.
- Despliegue: `infer.py` del propio repositorio, que solo depende de torch, tokenizers y numpy; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Consistencia: el autor reporta reproducción bit a bit entre CPU de 4 hilos y CUDA en la misma máquina (max|Δp|=0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | face3q (media 3 semillas) | Mejor semilla | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Phocinae-Pagophilus-v1 | 148,7 M | 2.048 | 0,8906 | 0,8977 (s44) | Apache-2.0 | Repo privado, no publicado |
| Phocinae-Sibirica-v1 | 55,9 M | 512 | 0,8874 | 0,8944 (s44) | No disponible | Repo `Phocinae/Sibirica` |
| 421M Laya-FT | ~421 M | No disponible | 0,8955 | No disponible | No disponible | Referencia externa del autor |

El autor indica que Pagophilus no supera de forma significativa a la referencia 421M (empate estadístico, McNemar p=0,34); su ventaja frente a Sibirica es el contexto de 2.048 frente a 512 tokens y una precisión ligeramente superior.

## Limitaciones y advertencias

- En benchmarks de decisión en inglés queda cerca del azar: DecisionBench 0,2377 y JevBench-231 32,03% (línea de azar 31,76%). No constituye una afirmación de capacidad en esos benchmarks.
- Las probabilidades son muy bimodales y el modelo está sobreconfiado: en `sg_gate` (n=7.317) solo 86 filas caen entre 0,01 y 0,99. La curva de umbral es casi plana (de t=0,50 a t=0,99 la tasa de liberación pasa de 49,87% a 50,36% y la tasa de falsa liberación de 2,63% a 3,28%). No debe usarse un umbral fijo como compromiso de tasa de derivación a humano sin calibración de temperatura previa.
- La evaluación es de retención en la misma distribución, no de generalización entre generadores: entrenamiento y test provienen del mismo corpus (`rows_train_commercial_core`) y del mismo flujo de renderizado de tres tipos de pregunta. No debe extrapolarse a otros dominios ni a otros flujos sin revalidar con un conjunto local etiquetado.
- Sesgo de selección: el punto de lectura de 500 M de tokens, la receta de descongelado de las últimas 4 capas y el seed 44 se eligieron sobre face3q. El valor 0,8977 es el mejor de tres semillas (rango 1,39 pp) y debe considerarse una lectura optimista; la media de 3 semillas es 0,8906.
- No es un modelo generativo: no sirve para preguntas abiertas, resumen, traducción, código, planificación multi-paso, tool calling ni orquestación de agentes.
- No es adecuado para decisiones automáticas de alto riesgo (médico, legal, financiero, autorizaciones de seguridad) sin revisión humana.
- El repositorio está en estado privado y no se ha publicado de forma pública; la publicación externa requiere aprobación caso por caso.
- El paquete int8 es solo de pesos y no aporta aceleración.
- El archivo `threshold_curve.json` con las 50 bandas de umbral no se distribuye con el paquete.

## Enlaces

- Hugging Face: https://huggingface.co/Phocinae/Pagophilus
- Repositorio hermano (modelo ligero): https://huggingface.co/Phocinae/Sibirica (referenciado en la model card)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
