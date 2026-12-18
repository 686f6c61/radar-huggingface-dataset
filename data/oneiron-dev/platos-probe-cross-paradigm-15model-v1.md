# oneiron-dev/platos-probe-cross-paradigm-15model-v1

## Resumen

Plato's Probe (v2, `platos-probe-cross-paradigm-15model-v1`) es un artefacto de interpretabilidad mecanicista publicado por Oneiron que contiene un espacio de consenso Procrustes multi-profundidad (`rank=384`) y una sonda 2D de verdad y polaridad (`ttpd_2d`) compartida entre 15 modelos de pesos abiertos de 10 familias y 3 paradigmas de modelado de secuencias: 12 transformers puros (Qwen2.5, Qwen3, Mistral v0.1, IBM Granite 3.1, SmolLM2, SmolLM3 NoPE, OLMo-2 Post-Norm), 2 híbridos Mamba-2 (IBM Bamba-9B-v2, IBM Granite-4.0-H-Micro NoPE) y 1 SSM Mamba-2 puro sin capas de atención (`AntonV/mamba2-2.7b-hf`).

No es un modelo generativo, sino un conjunto de pesos de sonda (0,2 GB de repositorio) que permite leer direcciones de "veracidad" en las activaciones internas de esos 15 modelos y transferirlas entre arquitecturas sin compartir pesos, tokenizadores ni mecanismos de atención. La versión v2 corrige el fallo de polaridad de la v1 (una sonda afirmativa-only caía a 0,299 AUROC en negaciones con polaridad invertida) sustituyéndola por una sonda 2D descompuesta en dirección de verdad compartida, dirección de verdad condicionada por polaridad y detector de polaridad entre modelos.

Es relevante ahora porque demuestra transferencia zero-shot de una sonda entrenada solo con transformers puros hacia híbridos Mamba-2 y hacia un SSM Mamba-2 sin atención, alineando únicamente con frases neutras Apache-2.0 (`public_anchors.json`) y sin filas de alineación de CounterFact. Todo el pipeline se ejecutó en una única RTX 4090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefacto de interpretabilidad (sondas lineales y Procrustes) sobre 15 modelos base: 12 transformers, 2 híbridos Mamba-2 y 1 SSM Mamba-2 puro |
| Parametros totales | No aplica (artefacto de 0,2 GB); los modelos base van de 1,5B a 9B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`consensus_hub_15model_open_r384.safetensors`) |

## Arquitectura y entrenamiento

El artefacto se compone de dos piezas. Por un lado, un espacio de consenso Procrustes multi-profundidad de rango 384 construido a partir de las activaciones de 15 modelos en 4 profundidades (d42, mid50, d58, late68), alineadas exclusivamente con frases neutras de licencia Apache-2.0 (`public_anchors.json`), sin ninguna oración de CounterFact en la alineación. Por otro, una sonda 2D de verdad y polaridad (`ttpd_2d`) que combina una dirección de verdad compartida `t_g`, una dirección de verdad condicionada por polaridad `t_p` y un detector de polaridad entre modelos (0,999 AUROC en CounterFact y 1,000 AUROC OOD).

El entrenamiento y la validación siguen un protocolo estricto de exclusión: todos los métodos no nativos excluyen las etiquetas de verdad del modelo objetivo de la alineación, el ajuste del hub, la selección por validación cruzada y el ajuste de la sonda. Se evalúan configuraciones leave-one-out (LOPO, leave-one-family-out con 10 familias) y un null de anclas barajadas con rango emparejado. La innovación técnica principal es la descomposición 2D verdad/polaridad, que permite manejar afirmaciones negadas sin degradar la señal, y la alineación 100% con anclas abiertas, que elimina la caída observada en v1 al incorporar un modelo nuevo sobre texto neutro (0,734 AUROC).

## Capacidades

- Lectura de direcciones de veracidad en activaciones internas de 15 modelos de 10 familias y 3 paradigmas.
- Clasificación de afirmaciones factuales como verdaderas o falsas mediante AUROC y precisión por pares.
- Manejo explícito de polaridad: distingue afirmaciones afirmativas de negadas mediante el detector de polaridad integrado.
- Transferencia cross-paradigm zero-shot: sonda entrenada solo con transformers puros aplicada a híbridos Mamba-2 y a un SSM Mamba-2 sin atención.
- Transferencia cross-family: validación leave-one-family-out sobre 10 familias.
- Evaluación out-of-distribution en 4 dominios y en un conjunto OOD de 40 pares de negación.
- No es un modelo de generación de texto: no produce respuestas, código ni razonamiento; su salida es una puntuación de veracidad y polaridad.

## Casos de uso

- Auditoría de veracidad en modelos abiertos: cargar el hub y la sonda para puntuar afirmaciones factuales en las activaciones de un modelo objetivo y detectar representaciones internas de falsedad sin necesidad de generar texto.
- Monitorización en producción de sistemas RAG: aplicar la sonda a las activaciones del modelo generador para marcar respuestas potencialmente alucinadas antes de mostrarlas al usuario, aprovechando la ventana de 4 profundidades (d42, mid50, d58, late68).
- Investigación en interpretabilidad comparada: usar el espacio de consenso de rango 384 para comparar cómo codifican la verdad modelos con arquitecturas distintas (transformer, híbrido Mamba-2, SSM puro) sin compartir tokenizador ni pesos.
- Onboarding de modelos nuevos: alinear un modelo no visto con las anclas neutras Apache-2.0 y evaluar su transferencia con la sonda 2D, sin reentrenar desde cero ni usar etiquetas de CounterFact.
- Detección de polaridad en conjuntos de evaluación: emplear el detector de polaridad entre modelos (0,999 AUROC en CounterFact) para separar afirmaciones de negaciones en corpus de hechos antes de medir exactitud.
- Estudio de robustez ante negación: evaluar con el conjunto OOD de 40 pares de negación (1,000 AUROC reportado) si un modelo mantiene la señal de verdad cuando se invierte la polaridad de una afirmación.
- Validación de pipelines de seguridad: usar la sonda como señal auxiliar para flaggear afirmaciones negadas incorrectamente, un modo de fallo que la sonda afirmativa-only de v1 no detectaba (0,342 AUROC).

## Benchmarks y rendimiento

Resultados reportados en la model card (media leave-one-out sobre 15 modelos, CounterFact con relación y sujeto disjuntos):

| Metodo | CF Aff AUROC (Pair%) | CF Neg AUROC (Pair%) | CF Mixed AUROC (Pair%) | Neg OOD 40 | OOD-4 Aff / Neg |
|---|---:|---:|---:|---:|---:|
| Native 2D ceiling (etiquetas propias del objetivo) | 0.844 (84.8%) | 0.824 (83.2%) | 0.825 (84.0%) | — | — |
| v2 Open Hub `ttpd_2d` (`rank=384`, export) | 0.828 (84.7%) | 0.803 (82.1%) | 0.805 (83.4%) | 1.000 | 0.937 / 0.941 |
| Leave-One-Family-Out (`lofo_ttpd_2d`, 10 familias) | 0.825 (84.6%) | 0.795 (81.6%) | 0.803 (83.1%) | — | — |
| Direccion lineal unica `linear_tG` | 0.733 (78.1%) | 0.738 (76.2%) | 0.732 (77.2%) | 0.995 | 0.909 / 0.903 |
| Sonda afirmativa-only sobre el mismo hub (`aff_only`) | 0.829 (84.8%) | 0.342 (27.4%) | 0.604 (56.1%) | 0.128 | 0.936 / 0.308 |
| Null de anclas barajadas con rango emparejado (`ttpd_2d`) | 0.493 (48.5%) | 0.478 (45.8%) | 0.488 (47.2%) | — | — |

Resultados de transferencia leave-one-paradigm-out (LOPO), entrenando hub y sonda solo con los 12 transformers puros y añadiendo los 3 modelos Mamba-2 sin etiquetas:

| Metodo | Afirmativo AUROC (Pair%) | Negado AUROC (Pair%) | Neg OOD 40 | Mamba2-2.7b-hf puro Af / Neg |
|---|---:|---:|---:|---:|
| LOPO (Pure Transformers -> Mamba-2) | 0.810 (86.7%) | 0.810 (83.6%) | 1.000 | 0.797 / 0.722 |

Otros datos citados: el hub v2 alcanza 0,837 AUROC (84,2% pair acc) frente a 0,840 nativo y 0,517 del null; la media Aff/Neg sube de 0,767 (v1, alineado con CounterFact, rango 256) a 0,815 (v2, anclas abiertas, rango 384); la sonda v1 afirmativa-only obtenía 0,299 AUROC en negaciones con polaridad invertida.

## Requisitos de hardware

- El repositorio pesa 0,2 GB, por lo que el artefacto de sondas y hub cabe holgadamente en cualquier GPU consumer.
- El coste real de cómputo proviene de extraer activaciones de los modelos base, que van de 1,5B a 9B parámetros (Qwen2.5-1.5B, SmolLM2-1.7B, Granite 3.1-2B, mamba2-2.7B, SmolLM3-3B, Qwen3-4B, Qwen2.5-7B, Mistral-7B, OLMo-2-7B, Qwen3-8B, Bamba-9B).
- El pipeline completo v2 se ejecutó en una única RTX 4090, según la model card.
- Para modelos de 7B-9B en precisión completa se recomienda A100 40GB, H100 80GB o una RTX 4090 24GB con cuantización; los modelos de 1,5B-3B caben en GPUs consumer de 8-12 GB.
- Opciones de despliegue: no se especifican frameworks de servicio; el artefacto se distribuye en safetensors y se carga con PyTorch/Hugging Face. Para los modelos base subyacentes son aplicables vLLM, llama.cpp, Ollama o TGI según el modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks en la informacion disponible para artefactos comparables de sondas de veracidad cross-paradigm. La comparativa interna de la propia model card es la siguiente:

| Variante | Rango | Alineacion | Aff AUROC | Neg AUROC | Neg OOD 40 |
|---|---:|---|---:|---:|---:|
| v2 Open Hub `ttpd_2d` | 384 | Anclas neutras Apache-2.0 | 0.828 | 0.803 | 1.000 |
| v1 hub | 256 | CounterFact | 0.767 (media Aff/Neg) | — | — |
| `linear_tG` | — | Anclas neutras | 0.733 | 0.738 | 0.995 |
| `aff_only` | 384 | Anclas neutras | 0.829 | 0.342 | 0.128 |

## Limitaciones y advertencias

- La sonda afirmativa-only falla en negaciones con polaridad invertida (0,299 AUROC en v1, 0,342 en el hub v2): es imprescindible usar la variante 2D `ttpd_2d`.
- La extracción depende de la posición del salto de línea inicial ("leading newline extraction"), un detalle de tokenización que puede afectar a la reproducibilidad.
- Los modelos Mamba-2 requieren `chunk_size = 16` en la extracción de estados; otros valores pueden degradar los resultados.
- El artefacto no genera texto: no debe confundirse con un modelo de lenguaje utilizable para tareas generativas.
- La evaluación se limita a los 15 modelos y a los conjuntos descritos (CounterFact y OOD de 4 dominios); no hay garantía de generalización fuera de ese conjunto de familias y paradigmas.
- No se especifican sesgos conocidos ni cobertura multilingüe (idiomas: no disponibles).
- Licencia Apache-2.0: permite uso comercial, pero los modelos base tienen sus propias licencias (la model card indica que los 15 son Apache-2.0 o MIT) que deben respetarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación externa independiente de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/platos-probe-cross-paradigm-15model-v1
- Web del autor: https://oneiron.dev
- Modelo base SSM puro: https://huggingface.co/AntonV/mamba2-2.7b-hf
- Modelos base citados: Qwen/Qwen2.5-1.5B, Qwen/Qwen2.5-1.5B-Instruct, Qwen/Qwen2.5-7B, Qwen/Qwen3-4B-Base, ibm-granite/granite-3.1-2b-instruct, HuggingFaceTB/SmolLM2-1.7B-Instruct, mistralai/Mistral-7B-v0.1, Qwen/Qwen2.5-7B-Instruct, Qwen/Qwen3-8B-Base, Qwen/Qwen3-8B, HuggingFaceTB/SmolLM3-3B, allenai/OLMo-2-1124-7B-Instruct, ibm-ai-platform/Bamba-9B-v2, ibm-granite/granite-4.0-h-micro
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
