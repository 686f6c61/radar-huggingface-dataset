# WUrbane/vartrace-optimizer-arms-520m

## Resumen

vartrace-optimizer-arms-520m es un repositorio de investigación publicado por WUrbane que agrupa 42 modelos fine-tuned de 520M de parámetros (799,6M totales, 536,9M sin embeddings) entrenados para estudiar cómo distintos optimizadores (AdamW y Muon) afectan al razonamiento y al enlace de variables (variable binding). Cada subcarpeta corresponde a un "brazo" experimental: en los brazos de componente, Muon actualiza un subconjunto de matrices ocultas de atención y MLP mientras AdamW actualiza el resto; en los brazos espectrales, todas las matrices ocultas se actualizan con U Σ^p V^T, donde p = 0 equivale a Muon con ortogonalización exacta y p = 1 conserva los valores singulares del momento.

El modelo parte de dos checkpoints preentrenados con 42B tokens (`OptimizerStudy/adamw_520m_4` y `OptimizerStudy/muon_520m_4`) y se fine-tunea durante una época sobre el dataset sintético VarTrace, orientado a problemas de razonamiento generados por reglas. La evaluación RebindEval mide si el modelo ejecuta el cómputo aprendido o depende de la memoria, probándolo con números nuevos (Seen) y con nombres entrenados trasladados a roles que nunca ocuparon (Rebind).

Su relevancia es metodológica: no es un modelo de producción, sino un artefacto de investigación para comparar optimizadores a escala 520M con arquitectura Llama (32 capas, hidden size 1.024, MLP 4.096, 16 cabezas). El repo ocupa 134,4 GB y contiene 42 subcarpetas de modelos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer denso), 32 capas, hidden size 1.024, MLP 4.096, 16 cabezas |
| Parametros totales | 799,6M (536,9M sin embeddings) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | other / base-model-terms |
| Formato de pesos | safetensors |
| Pipeline | text-generation |
| Libreria | transformers |
| Dataset de fine-tuning | WUrbane/vartrace-v1 |
| Modelos base | OptimizerStudy/adamw_520m_4, OptimizerStudy/muon_520m_4 |
| Tamano del repo | 134,4 GB (42 subcarpetas) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso tipo Llama con 32 capas, dimensión oculta de 1.024, tamaño de MLP de 4.096 y 16 cabezas de atención. Los checkpoints base se preentrenaron con 42B tokens, uno con AdamW y otro con Muon, y después se fine-tunearon durante una época sobre VarTrace, un dataset sintético de problemas de razonamiento generados por reglas.

La innovación técnica está en el diseño experimental del optimizador. En los brazos de componente, Muon actualiza un subconjunto de las matrices ocultas (W_Q, W_K, W_V, W_O, gate, up, down o combinaciones) y AdamW el resto, cubriendo desde el 0 % (AdamW puro) hasta el 100 % (Muon puro) de los parámetros ocultos. En los brazos espectrales, todas las matrices ocultas se actualizan con U Σ^p V^T a partir de la SVD del momento, con p = 0 (ortogonalización exacta, equivalente a Muon) y p = 1 (conservando los valores singulares). Las tasas de aprendizaje varían según el brazo: 3e-5 o 3e-6 para el brazo `none`, 1e-3 para AdamW y 1e-4 para Muon en el resto de brazos.

## Capacidades

- Generación de texto en inglés con arquitectura Llama de 520M de parámetros.
- Razonamiento sobre problemas sintéticos generados por reglas (tarea VarTrace).
- Evaluación de enlace de variables (variable binding): el modelo se prueba con números nuevos (Seen) y con nombres entrenados reasignados a roles nuevos (Rebind).
- Capacidad de comparación de optimizadores: cada subcarpeta representa una configuración distinta de AdamW/Muon o de actualización espectral.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: solo inglés según la model card.

## Casos de uso

- Investigación sobre optimizadores: comparar cómo AdamW y Muon afectan al rendimiento en razonamiento y enlace de variables usando los 42 brazos como condiciones experimentales controladas.
- Estudio de generalización vs. memorización: usar la evaluación RebindEval (Seen vs. Rebind) para medir si el modelo ejecuta el cómputo aprendido o depende de la memoria de los datos de entrenamiento.
- Análisis de actualizaciones espectrales: evaluar el efecto de conservar o no los valores singulares del momento (p = 0 vs. p = 1) en la capacidad de rebinding.
- Reproducción de experimentos: los checkpoints base y el dataset VarTrace permiten reproducir el pipeline de fine-tuning con tasas de aprendizaje documentadas por brazo.
- Ablaciones por componente: aislar el efecto de Muon en matrices concretas (atención Q/K/V/O, MLP gate/up/down) para estudiar qué componentes concentran la diferencia entre optimizadores.
- Benchmarking metodológico: servir como referencia para diseñar nuevos benchmarks de razonamiento con problemas generados por reglas y evaluaciones de reasignación de variables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia la sección "Why the Deficit Arises" del paper y el apéndice "Update-Level Interventions", pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni de RebindEval en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 799,6M de parámetros en fp16 serían aproximadamente 1,6 GB de pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no disponible en la documentación; por tamaño, cabría en GPUs consumer como RTX 3090 o RTX 4090.
- Cabe en GPU consumer: sí, por el tamaño del modelo (520M), aunque no se documentan requisitos oficiales.
- Opciones de despliegue: transformers (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota: el repo completo ocupa 134,4 GB por contener 42 subcarpetas de modelos; el despliegue de un brazo concreto requiere solo los pesos de esa subcarpeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vartrace-optimizer-arms-520m | 799,6M totales (536,9M sin embeddings) | no disponible | no disponible | other / base-model-terms | Hugging Face (42 subcarpetas) |
| OptimizerStudy/adamw_520m_4 | 520M (checkpoint base) | no disponible | no disponible | no disponible | Hugging Face |
| OptimizerStudy/muon_520m_4 | 520M (checkpoint base) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para tareas generales de generación de texto.
- Idioma limitado al inglés según la model card.
- Licencia "other" con términos de modelo base (base-model-terms): es necesario revisar las condiciones del modelo base antes de cualquier uso comercial.
- Riesgo de alucinación no evaluado en la información disponible; el entrenamiento sobre datos sintéticos generados por reglas puede limitar la generalización fuera de la tarea VarTrace.
- Longitud de contexto no documentada, lo que impide planificar despliegues con ventanas largas.
- No se documentan sesgos conocidos, cuantizaciones soportadas ni opciones de despliegue optimizadas.
- El repo contiene 42 modelos en subcarpetas; es necesario seleccionar el brazo experimental concreto y no cargar el repositorio completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WUrbane/vartrace-optimizer-arms-520m
- Página del proyecto RebindEval: https://wenbinwang12.github.io/RebindEval/
- Repositorio de código: https://github.com/WenbinWang12/RebindEval
- Colección de modelos RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Dataset VarTrace: https://huggingface.co/datasets/WUrbane/vartrace-v1
- Registros de evaluación: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Modelo base AdamW: https://huggingface.co/OptimizerStudy/adamw_520m_4
- Modelo base Muon: https://huggingface.co/OptimizerStudy/muon_520m_4
