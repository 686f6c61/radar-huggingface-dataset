# wilkertyl/hyperdime-qwen3-selectors

## Resumen

`wilkertyl/hyperdime-qwen3-selectors` es un conjunto de checkpoints de investigación del proyecto hyper-mask-net (antes HyperDIME-Qwen) que implementa selectores de dimensiones sensibles a la consulta sobre los embeddings congelados de `Qwen/Qwen3-Embedding-0.6B` (D = 1024, revisión `97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3`). El autor del repositorio en Hugging Face es `wilkertyl`, mientras que la model card referencia el espacio de la organización DIME-Researchs para código, benchmarks y colección.

El problema que resuelve es la compresión de embeddings en recuperación densa: un selector lee el embedding de la consulta `q`, puntúa las 1024 dimensiones y la recuperación conserva las top-k dimensiones de la consulta, puntuando los documentos con la consulta enmascarada sin modificar nunca los embeddings de los documentos. Se evalúa con scoring exhaustivo sobre el corpus completo en presupuestos k = 102, 204, …, 921 (10 %–90 % de D).

Los checkpoints se publican como artefactos de investigación, no como producto: la propia model card advierte de que la mayoría de resultados son exploratorios y varias decisiones están marcadas como propuestas. El repositorio pesa 1,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector lineal 1024×1024 seguido de log-softmax sobre dimensiones; algunos checkpoints añaden un prior geométrico fijo `log(q_d² · Var(x_d) + ε)` |
| Parametros totales | No disponible (el selector es una proyección lineal de 1024×1024 más sesgo; el modelo base Qwen3-Embedding-0.6B tiene 0,6B parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | `safetensors` (carpetas `selectors/`) y `state_dict.pt` (carpetas `p3-bench-selectors/` y `p3-objective/`) |

## Arquitectura y entrenamiento

Todos los selectores comparten la misma forma: un mapa lineal de 1024×1024 seguido de un log-softmax sobre las dimensiones. Algunas variantes añaden un prior geométrico fijo calculado como `log(q_d² · Var(x_d) + ε)`, donde `Var` es la varianza por dimensión de los embeddings de documentos del entorno. Las variantes S3 aprenden un peso `a` sobre el prior y las S4 aprenden un peso de prior por presupuesto (`prior_weights`, `budgets`).

El entrenamiento cubre varias familias de experimentos: Learning-to-Select (L2S) por entorno, un selector global entrenado en todos los entornos (ancla ADR-0003), candidatos regularizados seleccionados sobre consultas de validación, selectores L2S con 3 semillas × 3 entornos para la matriz de transferencia (E1, gate G2), selectores lineales entrenados directamente sobre recuperación enmascarada (S1), inicializados desde el prior geométrico (S2), con peso aprendido sobre el prior (S3) y con peso por presupuesto (S4). Además, la carpeta `p3-bench-selectors/` incluye el código L2S de los autores reentrenado sobre el split disjunto por consulta `p3-query-split-v1` (SciFact, NFCorpus, MS MARCO), brazos estilo S1, selectores destilados de profesores de máscara positiva, contrastiva y guiada por ranking, y estudios de codificación de objetivos E0–E4. La carpeta `p3-objective/` contiene los 82 runs finales nombrados en `reports/P3-objective/freeze/final*.json`, con brazos KG, KS, MS, MG, KBk, KBa, R0, RI, KGI y REF, semillas 42, 0 y 1, sobre SciFact y NFCorpus.

Los conjuntos de datos citados en las etiquetas son `BeIR/scifact`, `BeIR/nfcorpus` y `BeIR/msmarco`. Cada run incluye `manifest.json` con el SHA-256 de `state_dict.pt` y `summary.json`, además de `selection.json` con la celda elegida y su nDCG@10 de validación por presupuesto, y `history.json` con la curva de entrenamiento. La rama `archive` conserva la rejilla completa de búsqueda de hiperparámetros (S1–S4), el spike temprano F0 de BEIR que la tesis no utiliza y los targets de entrenamiento L2S.

## Capacidades

- Selección de dimensiones sensible a la consulta sobre embeddings de Qwen3-Embedding-0.6B (D = 1024).
- Puntuación de dimensiones mediante log-softmax y recuperación con consulta enmascarada conservando las top-k dimensiones.
- Presupuestos de evaluación explícitos: k = 102, 204, …, 921 (10 %–90 % de D) con scoring exhaustivo sobre el corpus completo.
- Soporte de prior geométrico opcional basado en la varianza por dimensión de los embeddings de documentos del entorno.
- Variantes con peso único sobre el prior (S3) y con un peso por presupuesto (S4).
- Matriz de transferencia entre entornos y semillas (E1, gate G2).
- Destilación de profesores de máscara en tres variantes: positiva, contrastiva y guiada por ranking.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio: el pipeline es `feature-extraction` y el artefacto es un selector lineal de dimensiones.

## Casos de uso

- Recuperación densa con almacenamiento reducido: usar el selector para conservar solo las top-k dimensiones de la consulta (por ejemplo k = 512, un 50 % de D) y reducir el coste del índice sin reentrenar los embeddings de documentos, ya que el diseño no modifica los vectores de documento.
- Evaluación de métodos de compresión de embeddings: reproducir los presupuestos k = 102 a 921 con scoring exhaustivo de corpus completo usando los manifiestos y `selection.json` publicados para comparar celdas de hiperparámetros.
- Búsqueda científica y biomédica: los checkpoints entrenados sobre SciFact y NFCorpus permiten estudiar el impacto de la selección de dimensiones en dominios especializados donde los corpus son pequeños y la recuperación tiene que ser precisa.
- Búsqueda web a gran escala: los brazos entrenados sobre MS MARCO cubren el escenario de recuperación con corpus grande, donde la compresión de dimensiones tiene un efecto directo en memoria y latencia del índice.
- Estudio de transferencia entre dominios: usar las semillas 0–2 y los tres entornos de la matriz E1 para medir si un selector entrenado en un dominio mantiene nDCG@10 en otro.
- Destilación de selectores: reutilizar los profesores de máscara positiva, contrastiva y guiada por ranking para entrenar selectores más ligeros con `state_dict.pt` y los manifiestos asociados.
- Investigación sobre objetivos de codificación: los brazos E0–E4 de `p3-target` sobre SciFact y NFCorpus permiten comparar formulaciones de objetivo con 82 runs congelados y trazabilidad SHA-256.
- Integración en pipelines de análisis offline: cargar `selector.safetensors` con `safetensors.torch.load_file` y aplicar la proyección sobre embeddings normalizados L2 de Qwen3-Embedding-0.6B en scripts de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que los benchmarks, resultados por consulta, informes y registros de decisión están en el dataset complementario `DIME-Researchs/hyper-mask-net-benchmarks`, pero no se incluyen cifras de MMLU, HumanEval, GSM8K ni de nDCG@10 en el material proporcionado.

## Requisitos de hardware

- El selector es una proyección lineal de 1024×1024 (aproximadamente 1 millón de parámetros más sesgo); cabe en CPU y en cualquier GPU consumer, incluida una RTX 3060 o superior.
- El modelo base Qwen3-Embedding-0.6B requiere inferencia separada para generar los embeddings: con 0,6B parámetros en fp16 ocupa aproximadamente 1,2 GB de VRAM, holgado en una RTX 4090, RTX 3090 o incluso en GPU de 8 GB.
- El repositorio completo pesa 1,9 GB, por lo que la descarga y el almacenamiento son el requisito dominante, no la VRAM.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El uso previsto es PyTorch con `safetensors.torch.load_file` y `huggingface_hub.hf_hub_download`, tal como muestra el ejemplo de la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wilkertyl/hyperdime-qwen3-selectors` | Selector 1024×1024 sobre Qwen3-Embedding-0.6B | No disponible | Selección de dimensiones por consulta (learning-to-select) | CC BY-NC 4.0 | Hugging Face, 0 descargas, 0 likes |
| `Qwen/Qwen3-Embedding-0.6B` | 0,6B | No disponible | Embeddings densos sin selección de dimensiones | No disponible en la información proporcionada | Hugging Face (modelo base) |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros selectores de dimensiones comparables en el material proporcionado.

## Limitaciones y advertencias

- Estado de investigación: la model card declara explícitamente que son artefactos de investigación y no un producto, con resultados mayoritariamente exploratorios y decisiones marcadas como propuestas.
- Licencia CC BY-NC 4.0: prohíbe el uso comercial. Cualquier despliegue en producción con fines comerciales requiere permisos adicionales del titular.
- Idiomas: no disponibles; no se documenta cobertura multilingüe.
- Longitud de contexto: no disponible; el selector opera sobre embeddings ya generados, por lo que la ventana depende del modelo base.
- Dependencia del modelo base: los selectores están entrenados específicamente sobre la revisión `97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3` de Qwen3-Embedding-0.6B; usar otra revisión o modelo invalida las proyecciones.
- El prior geométrico depende de la varianza por dimensión de los embeddings de documentos del entorno, por lo que no es directamente transferible entre corpus sin recalcularla.
- Los checkpoints van acompañados de informes y registros de decisión; la propia model card recomienda leerlos antes de reutilizar cualquier número.
- No se documentan sesgos conocidos ni tasas de alucinación, pero al ser un artefacto de investigación sin validación externa publicada no hay garantías de robustez en producción.
- La rama `archive` contiene artefactos obsoletos (como el spike F0 de BEIR) que la tesis no utiliza; no deben confundirse con los resultados finales.

## Enlaces

- Hugging Face: https://huggingface.co/wilkertyl/hyperdime-qwen3-selectors
- Rama archive: https://huggingface.co/DIME-Researchs/hyper-mask-net-selectors/tree/archive
- Colección hyper-mask-net: https://huggingface.co/collections/DIME-Researchs/hyper-mask-net-6b283109346cb4011320320e
- Dataset de benchmarks: https://huggingface.co/datasets/DIME-Researchs/hyper-mask-net-benchmarks
- Código (archivo) hyper-mask-net: https://github.com/DIME-Researchs/hyper-mask-net (commit `c9042a9`: https://github.com/DIME-Researchs/hyper-mask-net/tree/c9042a9)
- Proyecto sucesor dime-geometry-selection: https://github.com/DIME-Researchs/dime-geometry-selection
- Modelo base Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
