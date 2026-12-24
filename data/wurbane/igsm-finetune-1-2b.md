# WUrbane/igsm-finetune-1.2b

## Resumen

WUrbane/igsm-finetune-1.2b es un repositorio de investigación que agrupa cuatro modelos de 1,2B de parámetros afinados sobre la tarea sintética iGSM (Implicit Global Symbol Manipulation), creados como material experimental del benchmark RebindEval ("Same Fit, Different Bindings: Muon and AdamW Diverge on Variable Rebinding"). El objetivo del proyecto es medir si un modelo pequeño aprende de verdad la computación de reglas aritméticas o si depende de la memorización de nombres y números: se evalúa con números nuevos (Seen) y con entidades reasignadas a roles que nunca tuvieron durante el entrenamiento (Rebind).

Cada uno de los cuatro modelos parte de un checkpoint preentrenado de 1,2B con 96B tokens de entrenamiento —uno preentrenado con AdamW y otro con Muon— y se afina durante una época sobre 43.648 problemas de iGSM, una vez con AdamW y otra con Muon, formando el diseño factorial 2 × 2 del estudio. La arquitectura es Llama con 32 capas, dimensión oculta 1.536, MLP de 6.144 y 24 cabezas de atención.

Su relevancia es metodológica más que de producto: es un banco de pruebas controlado para comparar cómo dos optimizadores distintos (AdamW y Muon) afectan a la generalización composicional y al enlazado de variables en modelos del orden del billón de parámetros, con datos generados por reglas para eliminar la contaminación de corpus web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama: 32 capas, hidden size 1.536, MLP 6.144, 24 cabezas |
| Parametros totales | 1.602,1 M (1,2B); 1.208,1 M sin embeddings |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Máximo 2.048 tokens (prompt ≤ 1.024, objetivo ≤ 768, según configuración de entrenamiento) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors en precisión de entrenamiento; la model card usa float32) |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | `other`, con nombre `base-model-terms` (términos del modelo base; es necesario revisar condiciones para uso comercial) |
| Formato de pesos | Safetensors (subcarpetas completas con pesos, configuración, tokenizador, model card y `EXPORT.json`) |

## Arquitectura y entrenamiento

Arquitectura Llama densa de 32 capas, hidden size 1.536, tamaño de MLP 6.144 y 24 cabezas de atención, con 1.208,1 M de parámetros no-embedding y 1.602,1 M totales. Los checkpoints de partida (`OptimizerStudy/adamw_1.2b_4` y `OptimizerStudy/muon_1.2b_4`) se preentrenaron con 96B tokens, uno con AdamW y otro con Muon, lo que permite separar el efecto del optimizador en preentrenamiento del efecto en el ajuste fino.

El ajuste fino se realizó durante una época (682 pasos de optimizador, con 43.648 problemas) sobre el conjunto sintético iGSM del dataset `WUrbane/rebindeval-igsm-v1`. Se usaron lotes de 64 secuencias y hasta 2.048 tokens (prompt ≤ 1.024, respuesta ≤ 768). El optimizador bajo comparación actualiza las matrices ocultas de los bloques de atención y MLP, mientras que embeddings, capa de salida y normalizaciones se entrenan siempre con AdamW y η = 3e-5. Las tasas de aprendizaje evaluadas son 3e-5 y 1e-3 para el origen AdamW, y 1e-5 y 1e-4 para el origen Muon. No se indica uso de RLHF ni DPO; la tarea es de generación de trazas de razonamiento con formato "Define/so ... Answer: n", con evaluación por decodificación greedy y prefijo opcional de solución (análisis de oracle prefix).

## Capacidades

- Generación de texto y razonamiento simbólico paso a paso sobre problemas aritméticos modulares (módulo 23 en los ejemplos de la model card).
- Resolución de problemas iGSM con formato de traza explícito ("Define X as a; so a = ...") y línea final "Answer: n".
- Enlazado de variables (variable binding) bajo condiciones Seen (números nuevos) y Rebind (entidades reasignadas a roles no vistas).
- Capacidad para procesar enlaces entre entidades y atributos definidos implícitamente en el enunciado ("The number of each X's Y equals ...").
- No dispone de soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento interno.
- Capacidad multilingüe no disponible: la model card declara únicamente inglés.
- Robustez a cambios numéricos en la entrada: perfilada para mantener la traza cuando cambian los valores, aunque la propia evaluación de RebindEval es la que mide si esto se cumple.

## Casos de uso

- Investigación sobre optimizadores: comparar pares de checkpoints (AdamW vs. Muon, tanto en preentrenamiento como en ajuste fino) sobre el mismo conjunto de evaluación para aislar el efecto del optimizador en la generalización composicional.
- Validación de generalización de modelos pequeños: usar el benchmark RebindEval para comprobar si un modelo de 1,2B resuelve los problemas por regla o por memorización, comparando Seen con Rebind.
- Análisis de oracle prefix: introducir en el prompt prefijos parciales de la solución dorada y medir la tasa de éxito, para estudiar si el modelo "sabe" continuar la computación correcta cuando se le guía.
- Evaluación de formatos de solución: el modelo reproduce estrictamente el formato Define/so, útil para estudiar cómo pequeños cambios en el formato de la respuesta influyen en el enlazado de variables.
- Desarrollar pipelines de evaluación reproducible: cada subcarpeta incluye `EXPORT.json` y su propio tokenizador y configuración, lo que facilita la integración en suites de tests automatizadas con `transformers`.
- Prácticas de razonamiento aritmético modular: experimentación docente sobre problemas de aritmética módulo 23, con evaluación objetiva (el evaluador corta en la primera línea "Answer:").
- Estudio de artefactos de decodificación: la model card especifica decodificación greedy y ausencia explícita de token BOS, lo que permite reproducir y comparar variaciones de inferencia de forma controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card referencia el apéndice "Oracle Prefix on iGSM" del artículo de RebindEval y los registros de evaluación en el dataset `WUrbane/rebindeval-results`, pero no incluye cifras concretas de acierto, MMLU, HumanEval ni similares en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,2 GB en fp16/bf16 (1,6021B × 2 bytes) y ~6,4 GB en fp32, la precisión usada en el ejemplo de la model card. Con cuantización de 8 bits se sitúa en torno a 1,7 GB y en 4 bits en torno a 1 GB (estimaciones, no validadas por archivos GGUF publicados).
- GPU recomendadas: cualquier GPU con ≥ 8 GB VRAM para fp16 y ≥ 4 GB para cuantización; por ejemplo RTX 3060/4060/4090, A10, L4, A100 o H100.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060 (12 GB), RTX 4070/4080 y RTX 4090 con fp16 o fp32; las tarjetas de 8 GB permiten fp16 si el prompt y el contexto de 2.048 tokens se ajustan bien.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `AutoTokenizer`, `subfolder=` (ejemplo oficial de la model card); vLLM, llama.cpp, Ollama y TGI no tienen formato ni instrucciones específicos en el repositorio, aunque el modelo Llama en safetensors es convertible a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de tamaño: el repositorio completo pesa 25,7 GB porque contiene cuatro modelos con safetensors en fp32 (suma de todas las subcarpetas, que probablemente incluyan pesos no consolidados).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WUrbane/igsm-finetune-1.2b | 1,602,1 M totales (1.208,1 M sin embeddings) | 2.048 tokens (configuración de entrenamiento) | Llama densa afinada en iGSM; 4 variantes AdamW/Muon | `other` (base-model-terms) | Hugging Face, 4 subcarpetas |
| OptimizerStudy/adamw_1.2b_4 (modelo base) | 1,2B (mismo esqueleto) | No disponible | Checkpoint preentrenado 96B tokens con AdamW | No disponible | Hugging Face |
| OptimizerStudy/muon_1.2b_4 (modelo base) | 1,2B (mismo esqueleto) | No disponible | Checkpoint preentrenado 96B tokens con Muon | No disponible | Hugging Face |
| Otros modelos de la colección RebindEval (23 repositorios) | No detallado | No disponible | Variantes del mismo estudio de rebinding | No disponible | Colección en Hugging Face |

Las alternativas genéricas de 1B–2B (Llama, Qwen, Gemma, etc.) no son directamente comparables porque la tarea iGSM es sintética y requiere el formato Define/so: la comparación justa es dentro de la propia colección RebindEval o frente a los checkpoints preentrenados sin ajuste en iGSM.

## Limitaciones y advertencias

- El modelo está especializado únicamente en problemas iGSM con formato de solución "Define/so ... Answer: n"; no se ha validado en tareas de propósito general ni en diálogo.
- La evaluación oficial asume decodificación greedy y ausencia de token BOS; desviarse de esa configuración puede alterar los resultados y no está documentado.
- Riesgo de alucinación en operaciones intermedias de la traza: la model card depende de evaluadores que cortan en la primera línea "Answer:" porque puede generar líneas confusas adicionales.
- Idiomas: solo inglés, según la model card. No hay garantías de una buena respuesta en castellano.
- Contexto limitado a 2.048 tokens en la configuración de entrenamiento; no se documenta extensibilidad con RoPE scaling.
- Licencia `other` / `base-model-terms`: las condiciones comerciales no están detalladas en la model card y deben consultarse en el modelo base antes de cualquier uso en producción.
- Hay cuatro subcarpetas independientes por optimizador y learning rate; elegir mal la variante o mezclar tokenizadores/checkpoints provoca resultados incorrectos.
- El repositorio (25,7 GB) incluye todos los modelos; descargar el conjunto completo es innecesario si solo se quiere una variante.
- Cero descargas y cero "likes" en el momento de la consulta: es un artefacto de investigación reciente (creado el 22-11-2026, actualizado el 15-12-2026), sin validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WUrbane/igsm-finetune-1.2b
- Dataset iGSM de RebindEval: https://huggingface.co/datasets/WUrbane/rebindeval-igsm-v1
- Registros de evaluación: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Colección RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Modelo base AdamW source: https://huggingface.co/OptimizerStudy/adamw_1.2b_4
- Modelo base Muon source: https://huggingface.co/OptimizerStudy/muon_1.2b_4
- Página del proyecto: https://wenbinwang12.github.io/RebindEval/
- Repositorio de código: https://github.com/WenbinWang12/RebindEval
