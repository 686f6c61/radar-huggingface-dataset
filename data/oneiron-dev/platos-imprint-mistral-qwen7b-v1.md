# oneiron-dev/platos-imprint-mistral-qwen7b-v1

## Resumen

Plato's Imprint es un artefacto de interpretabilidad mecanística publicado por Oneiron (oneiron-dev) que contiene puentes de trayectoria lineal entre las capas ocultas de dos modelos de 7B de familias distintas: Mistral-7B-v0.1 y Qwen2.5-7B. No es un modelo generativo entrenado de forma convencional, sino un conjunto de transformaciones (Procrustes blanqueado, en 18 capas intermedias) que permiten trasladar estados ocultos del espacio de representación de Mistral al de Qwen, y viceversa, sin entrenar un adaptador. El paquete incluye además una consolidación de pesos en forma cerrada (Woodbury) que escribe los hechos transferidos directamente en las proyecciones down de las MLP del modelo receptor.

El objetivo es doble: mover estados factuales entre familias de modelos con tokenizadores distintos y comprobar si esos estados mapeados pueden quedar impresos en los pesos del receptor, de modo que el modelo donante pueda descargarse de memoria y los hechos sigan recuperándose solo con el receptor. Según la model card, la transferencia en línea alcanza un 83,0 % de acierto en el conjunto retenido de CounterFact (frente a un 3,8 % del baseline de una sola capa), y la impresión en pesos con el donante apagado retiene un 41,2 %.

El repositorio ocupa 2,2 GB y se distribuye con licencia Apache 2.0. Está orientado a investigadores en interpretabilidad y edición de modelos, no a despliegues de inferencia convencionales: no hay pipeline declarado ni idiomas soportados, y el propio autor limita el alcance a respuestas de un solo token en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puentes lineales Procrustes blanqueados entre capas ocultas de dos transformers densos (Mistral-7B-v0.1 y Qwen2.5-7B) + consolidación de pesos Woodbury en proyecciones MLP down |
| Parametros totales | No aplica como modelo único; los modelos base son de 7B cada uno (artefacto de 2,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el artefacto; heredada de los modelos base (no especificada en la información) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (evaluación limitada a inglés según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`trajectory_bridges.safetensors`) |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo, sino que ajusta transformaciones lineales entre los espacios ocultos de Mistral-7B-v0.1 (4096 dimensiones) y Qwen2.5-7B (3584 dimensiones) en 18 capas intermedias. Cada puente se obtiene mediante Procrustes blanqueado, una solución lineal en forma cerrada que alinea las covarianzas de ambos espacios antes de rotar, de modo que el mapeo preserva la geometría local de las representaciones. La dirección es bidireccional: se reportan resultados tanto Mistral→Qwen como Qwen→Mistral.

La segunda pieza es la consolidación Woodbury: los estados mapeados se escriben en las proyecciones down de las MLP del receptor mediante una actualización de rango bajo en forma cerrada, sin gradientes. Esto permite apagar el donante y recuperar los hechos desde los pesos del receptor. El entrenamiento se realizó con 688 anclas sobre relaciones disjuntas del conjunto CounterFact (buckets 70..99 retenidos, sin solapamiento con test) en una única RTX 4090 (run `PK-032c-platos-imprint-panel`). No se especifican en la información disponible el número de tokens de entrenamiento ni si hubo RLHF/DPO, ya que no es un modelo de lenguaje entrenado desde cero.

## Capacidades

- Transferencia de estados ocultos entre familias de modelos con tokenizadores distintos (Mistral-7B-v0.1 ↔ Qwen2.5-7B) sin adaptador entrenado.
- Mapeo por capa individual (`map_layer_hidden`) con dirección seleccionable (`m2q` para Mistral→Qwen).
- Impresión de hechos en los pesos del receptor (Woodbury) con el donante descargado de memoria.
- Borrado ciego de la impresión (reverse-Woodbury) sin necesidad de guardar los deltas.
- Evaluación de preservación de hechos existentes del receptor (96,7 % `both_right`).
- No es un modelo de chat ni de generación: no ofrece tool calling, agentes, visión ni audio.
- No se documentan capacidades multilingües; la evaluación se limita a inglés y respuestas de un solo token.

## Casos de uso

- Investigación en interpretabilidad mecanística: alinear representaciones entre dos familias de modelos para estudiar qué información es linealmente transferible y en qué capas reside. El paquete permite mapear un estado de la capa 10 de Mistral al espacio de Qwen y analizar su contenido.
- Edición de modelos sin reentrenamiento: escribir hechos concretos en las MLP down de Qwen mediante Woodbury y verificar su recuperación con el donante apagado, útil para experimentos de conocimiento factual localizado.
- Auditoría de alineación entre tokenizadores: comparar cómo se codifica el mismo hecho en dos vocabularios distintos y qué distorsión introduce el mapeo Procrustes.
- Estudio de olvido y borrado: usar reverse-Woodbury para eliminar hechos impresos sin conservar los deltas originales, midiendo la tasa de borrado (85,7 % reportada) y el residuo de norma de pesos.
- Pruebas de control negativo: emplear el mapeo barajado (derangement estricto) como nulo para validar que los resultados no provienen de artefactos estadísticos.
- Reproducción de experimentos de transferencia cross-family: replicar el protocolo CounterFact con buckets retenidos y comparar contra el baseline de una sola capa (3,8 %) y el techo self-swap (91,5 %).
- Docencia en interpretabilidad: demostrar con código mínimo (`load_bridges`, `map_layer_hidden`) cómo se alinean espacios latentes de dimensión distinta (4096 → 3584).

## Benchmarks y rendimiento

Resultados reportados en la model card sobre CounterFact buckets 70..99 retenidos (688 anclas de entrenamiento en relaciones disjuntas, sin solapamiento con test):

| Condición | Precisión | Notas |
|---|---:|---|
| Baseline en línea de 1 capa (`no_bos`, Mistral → Qwen) | 3,8 % | Baseline cross-family previo de una sola capa |
| Trayectoria en línea de 18 capas blanqueada (`nl_bos`, Mistral → Qwen) | 83,0 % | Transferencia mapeada principal |
| Control de mapa barajado en línea (Mistral → Qwen) | 2,8 % | Nulo de derangement estricto |
| Techo self-swap del receptor (Qwen → Qwen) | 91,5 % | Cota superior mismo modelo |
| Trayectoria inversa de 18 capas (Qwen → Mistral) | 81,1 % | Comprobación bidireccional |
| Impresión de pesos Woodbury con donante apagado (Mistral → Qwen, n=102) | 41,2 % | Donante descargado; hechos recuperados solo desde pesos de Qwen |
| Control de impresión barajada con donante apagado | 12,7 % | Edición de pesos nula |
| Preservación de hechos existentes (`both_right`) | 96,7 % | Hechos no editados intactos |
| Recuerdo de paráfrasis retenidas (donante apagado) | 28,4 % | Formulación no canónica |
| Tasa de borrado ciego reverse-Woodbury | 85,7 % | Eliminación de aciertos impresos sin deltas guardados |

## Requisitos de hardware

- El artefacto en sí ocupa 2,2 GB y cabe en cualquier GPU consumer con al menos 4 GB de VRAM libre para cargar los puentes.
- Para ejecutar los modelos base implicados (Mistral-7B-v0.1 y Qwen2.5-7B) se necesita cargar ambos simultáneamente en la fase en línea: en fp16, aproximadamente 14 GB por modelo, es decir, unos 28 GB de VRAM, lo que excede una RTX 4090 de 24 GB. El autor reporta haber realizado el run en una única RTX 4090, lo que sugiere cuantización o carga secuencial no detallada en la información disponible.
- Para la fase de impresión con donante apagado basta con cargar Qwen2.5-7B (~14 GB en fp16, ~4-5 GB en cuantización de 4 bits) más los puentes.
- GPU recomendadas: RTX 4090 (24 GB) para el flujo con cuantización; A100 40/80 GB o H100 para cargar ambos modelos en fp16 sin cuantizar.
- Opciones de despliegue: no aplica como servidor de inferencia; el uso previsto es scripts de investigación con PyTorch y el módulo `platos_imprint_load`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se reportan métricas de inferencia.

## Comparativa con modelos similares

No se dispone de artefactos directamente comparables en la información proporcionada. Como referencia, se comparan los modelos base sobre los que opera:

| Aspecto | Plato's Imprint (artefacto) | Mistral-7B-v0.1 (base) | Qwen2.5-7B (base) |
|---|---|---|---|
| Tipo | Puentes Procrustes + edición Woodbury | LLM denso | LLM denso |
| Parámetros | No aplica (2,2 GB de puentes) | 7B | 7B |
| Contexto | No disponible | No especificado en la información | No especificado en la información |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 (según tags del repo) |
| Uso previsto | Investigación en interpretabilidad | Generación de texto | Generación de texto |

## Limitaciones y advertencias

- Evaluación restringida a respuestas de un solo token en inglés sobre CounterFact; hechos multi-token o de formato abierto no se han probado.
- Qwen2.5 requiere un prefijo de atención sink (`\n`) en prompts con sujeto inicial porque su tokenizador no antepone BOS automáticamente; sin él, los resultados pueden degradarse.
- La generalización a paráfrasis cae al 28,4 % con el donante apagado, muy por debajo del 83,0 % en formulación canónica.
- El borrado ciego deja residuo de norma de pesos tras muchos ciclos (medido en una suite de capacidad de 1.000 ciclos, no incluida en este repo).
- La impresión con donante apagado retiene solo el 41,2 % de los hechos, frente al 83,0 % en línea: no es un sustituto fiable del modelo donante en producción.
- No es un modelo de lenguaje desplegable: no hay pipeline, no genera texto por sí mismo y no soporta tool calling, agentes ni multimodalidad.
- Riesgo de alucinación no evaluado en este artefacto; los sesgos de los modelos base (Mistral-7B-v0.1 y Qwen2.5-7B) se heredan en cualquier uso derivado.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero conviene verificar las licencias y restricciones de los modelos base al redistribuir pesos derivados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/platos-imprint-mistral-qwen7b-v1
- Sitio del autor: https://oneiron.dev
- Modelo base Mistral: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen2.5-7B
