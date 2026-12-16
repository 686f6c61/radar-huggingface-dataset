# WUrbane/vartrace-optimizer-arms-1.2b

## Resumen

`WUrbane/vartrace-optimizer-arms-1.2b` es un repositorio de investigación publicado por WUrbane que agrupa 36 modelos de 1,2B parámetros fine-tuneados sobre la tarea sintética VarTrace, dentro del benchmark RebindEval. El objetivo del trabajo es estudiar cómo diverge el comportamiento de modelos entrenados con AdamW frente a Muon cuando se les evalúa en problemas de razonamiento generados por reglas: el modelo debe ejecutar el cómputo aprendido en lugar de memorizar, y se le prueba con números nuevos (Seen) y con nombres entrenados reubicados en roles que nunca ocuparon (Rebind).

Cada checkpoint parte de un modelo base de 1,2B preentrenado con AdamW (`OptimizerStudy/adamw_1.2b_4`) o con Muon (`OptimizerStudy/muon_1.2b_4`) sobre 96B tokens, y se fine-tunea durante una época en VarTrace. En las "component arms", Muon actualiza un subconjunto de las matrices ocultas de atención y MLP y AdamW el resto, desde ninguna matriz (AdamW puro) hasta todas (Muon puro), lo que permite aislar el efecto del optimizador por componente arquitectónico.

La relevancia es metodológica más que de producto: el repositorio es un artefacto de experimentación sobre optimizadores y vinculación de variables, no un modelo orientado a despliegue en producción. El tamaño del repo (230,7 GB) refleja los 36 checkpoints acumulados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), 32 capas, hidden size 1.536, MLP size 6.144, 24 cabezas |
| Parámetros totales | 1.602,1M (1.208,1M no-embedding) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | `other` / `base-model-terms` (términos heredados del modelo base) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer tipo Llama de 32 capas con hidden size de 1.536, tamaño de MLP de 6.144 y 24 cabezas de atención. Los modelos base se preentrenaron sobre 96B tokens, uno con AdamW y otro con Muon, y después se fine-tunearon durante una época sobre el dataset sintético `WUrbane/vartrace-v1`, generado por reglas.

La innovación metodológica está en el diseño factorial de las "component arms": cada checkpoint aplica Muon a un subconjunto concreto de matrices ocultas (W_Q, W_K, W_V, W_O, gate, up, down, combinaciones como qk, vo, attn, ffn_every3, etc.) y AdamW al resto, con tasas de aprendizaje específicas por brazo (por ejemplo 3e-4 para Muon y 3e-5 para AdamW en el brazo `none` desde la fuente AdamW). El paper analiza por qué aparece el déficit de rebinding en función de la proporción de parámetros bajo Muon, y cómo mantener los valores singulares afecta a la capacidad de reubicar variables. No se mencionan técnicas de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto en inglés con pipeline `text-generation`.
- Razonamiento sobre problemas sintéticos generados por reglas (tarea VarTrace), incluyendo ejecución de cómputo aprendido frente a memorización.
- Evaluación de vinculación de variables (variable binding) y rebinding de nombres a roles nuevos.
- Fine-tuning de un solo epoch sobre datos sintéticos, útil como banco de pruebas de optimizadores.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado como capacidad de producto.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre optimizadores: comparar AdamW frente a Muon en un mismo modelo base y tarea, usando los 36 brazos como condiciones experimentales controladas para medir el efecto del optimizador por componente (atención vs. MLP).
- Estudio de generalización composicional: evaluar si un modelo fine-tuneado ejecuta el algoritmo aprendido o memoriza, usando las particiones Seen y Rebind del benchmark RebindEval.
- Análisis de vinculación de variables: probar cómo distintas asignaciones de optimizador a W_Q, W_K, W_V, W_O o matrices MLP afectan a la capacidad de reasignar nombres a roles no vistos durante el entrenamiento.
- Reproducibilidad de experimentos de preentrenamiento: los checkpoints base de 1,2B preentrenados con AdamW y Muon sobre 96B tokens sirven como punto de partida para replicar estudios de optimizador a escala pequeña.
- Validación de metodologías de evaluación sintética: el dataset `vartrace-v1` y los registros de evaluación `rebindeval-results` permiten auditar cómo se construyen tareas de razonamiento por reglas.
- Docencia y formación en entrenamiento de LLM: modelos de 1,2B con arquitectura Llama estándar y checkpoints intermedios por brazo son adecuados para ilustrar el impacto de decisiones de optimización en un entorno de cómputo moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las secciones del paper *Why the Deficit Arises* y al apéndice *Update-Level Interventions*, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de las particiones Seen/Rebind en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo de 1,6B parámetros en fp16 el orden de magnitud habitual es de ~3-4 GB de pesos, pero no se confirma en la ficha.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado explícitamente; por tamaño (1,6B) es plausible en GPUs consumer con suficiente VRAM, pero no hay dato en la información.
- Opciones de despliegue: el repo usa `transformers` y safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota: el repositorio ocupa 230,7 GB por contener 36 checkpoints en subcarpetas; para inferencia solo se necesita descargar el subdirectorio del brazo concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WUrbane/vartrace-optimizer-arms-1.2b | 1.602,1M totales / 1.208,1M no-embedding | no disponible | other (base-model-terms) | Hugging Face, 36 brazos | Fine-tune de investigación sobre VarTrace |
| OptimizerStudy/adamw_1.2b_4 | 1,2B (base) | no disponible | no disponible | Hugging Face | Modelo base preentrenado con AdamW, 96B tokens |
| OptimizerStudy/muon_1.2b_4 | 1,2B (base) | no disponible | no disponible | Hugging Face | Modelo base preentrenado con Muon, 96B tokens |
| Llama 3.2 1B (referencia de la misma familia arquitectónica) | ~1,2B | hasta 128k en versiones instruct | Llama 3.2 Community License | Hugging Face | Modelo generalista; no comparable en tarea, solo en escala y arquitectura |

La comparación con modelos generalistas de 1-2B no es directa porque este repositorio está orientado a una tarea sintética de investigación y no a uso general. Los comparables naturales son los dos modelos base de OptimizerStudy y los otros brazos del propio repositorio.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para uso general; su dominio es la tarea sintética VarTrace.
- Idioma: solo inglés según la model card; no hay datos de rendimiento multilingüe.
- Licencia: `other` con `base-model-terms`; las condiciones comerciales dependen de los términos del modelo base y no están detalladas en la información disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada; en tareas sintéticas el fallo relevante es el rebinding, no la alucinación clásica.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar usos con ventanas largas.
- Sesgos: no se documentan sesgos conocidos; el entrenamiento sobre datos sintéticos no refleja la distribución de texto real.
- Tamaño del repo: 230,7 GB por los 36 checkpoints; hay que seleccionar el subdirectorio del brazo para no descargar el conjunto completo.
- Los resultados de evaluación del benchmark RebindEval no se incluyen en la información proporcionada; cualquier afirmación sobre superioridad de AdamW o Muon debe verificarse en el paper y en `rebindeval-results`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WUrbane/vartrace-optimizer-arms-1.2b
- Página del proyecto RebindEval: https://wenbinwang12.github.io/RebindEval/
- Código en GitHub: https://github.com/WenbinWang12/RebindEval
- Colección de modelos RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Dataset VarTrace v1: https://huggingface.co/datasets/WUrbane/vartrace-v1
- Registros de evaluación: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Modelo base AdamW: https://huggingface.co/OptimizerStudy/adamw_1.2b_4
- Modelo base Muon: https://huggingface.co/OptimizerStudy/muon_1.2b_4
