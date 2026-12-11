# sosiristseng/Qwen3.8-Flash-Next-GSQ-RCO-GGUF

## Resumen

Qwen3.8-Flash-Next-GSQ-RCO-GGUF es una familia de cuantizaciones GGUF no uniformes del modelo multimodal Qwen3.8-Flash-Next, publicada por el usuario sosiristseng a partir del trabajo de cuantización del Deep Algorithms and Systems Lab (DASLab) del Institute of Science and Technology Austria. El modelo base es un mixture-of-experts disperso de gran escala con 176.943.899.520 parámetros totales, 48 capas y 512 expertos enrutados por capa, de los cuales 10 se activan por token. El repositorio incluye además el proyector de visión (`mmproj`) en BF16, lo que habilita el uso image-text-to-text.

La relevancia de esta release reside en el método de cuantización: en lugar de aplicar un único tipo de cuantización a todos los tensores, cada tensor recibe un tipo distinto asignado mediante una búsqueda basada en gradientes que reparte precisión según la sensibilidad por tensor bajo una restricción de tamaño total. Los pesos resultantes son GGUF estándar y se ejecutan sin modificaciones en llama.cpp, Ollama y LM Studio.

El repositorio ofrece cuatro variantes (Q2_0, IQ2_XS, IQ3_XXS e IQ3_S) con anchos de bits medios entre 2,40 y 3,50 bpw, más el fichero de visión. La variante recomendada, IQ3_S, ocupa 83,6 GB en total e iguala o supera al modelo base en todas las tareas evaluadas según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts disperso (transformer) con 48 capas y 512 expertos enrutados por capa (10 activos por token); incluye proyector de vision para uso multimodal |
| Parametros totales | 176.943.899.520 |
| Parametros activos | 10 de 512 expertos enrutados por capa (numero absoluto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF no uniforme por tensor: Q2_0 (2,40 bpw), IQ2_XS (2,50 bpw), IQ3_XXS (3,00 bpw), IQ3_S (3,50 bpw); tabla de embeddings n-gram en IQ4_NL (4,5 bpw) en todas las variantes; mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards por variante) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un mixture-of-experts disperso con 512 expertos enrutados por capa a lo largo de 48 capas, de los que 10 se activan por token. Las matrices de los expertos dominan el recuento de parámetros y, por tanto, el presupuesto de tamaño: el 95 % de los pesos sujetos a búsqueda viven en los expertos. El modelo incorpora además una tabla de embeddings n-gram por capa (`per_layer_token_embd`) de 51,2 mil millones de parámetros, que es una tabla de búsqueda y no un peso de matmul, por lo que se mantiene fija a 4,5 bpw en todas las variantes y queda excluida de la búsqueda de cuantización. El repositorio incluye un proyector de visión en BF16 (0,91 GB) que sirve para todas las cuantizaciones.

La innovación técnica de esta release es el pipeline de cuantización, desarrollado en DASLab. GSQ (Gumbel-Softmax Quantization) es un método de cuantización escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación Gumbel-Softmax, cerrando buena parte de la brecha entre cuantización escalar y vectorial a 2-3 bits manteniéndose en formatos escalares desplegables como GGUF. RCO (Riemannian Constrained Optimization) asigna uno de K tipos de cuantización a cada uno de N tensores bajo un presupuesto de tamaño total, reformulando la restricción como una variedad riemanniana suave en espacio logit que permite optimizar directamente sobre la pérdida de la tarea con cumplimiento exacto del presupuesto. La asignación se hace por capa (no por experto, algo que GGUF no puede expresar). No se dispone de información sobre los datos de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (tag `conversational`).
- Procesamiento multimodal image-text-to-text mediante el proyector de visión incluido en el repositorio.
- Razonamiento y matemáticas: la variante IQ3_XXS iguala al modelo base en AIME25 según la model card.
- Capacidades de código: existe una variante especializada publicada por separado (Qwen3.8-Flash-Next-GSQ-RCO-Coder), lo que indica soporte para tareas de programación en el modelo base.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Despliegue en llama.cpp, Ollama y LM Studio sin modificaciones.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Despliegue multimodal en hardware de gama alta: cargando la variante IQ3_S (83,6 GB) junto con el `mmproj` en BF16, se puede ejecutar un modelo de 176,9 mil millones de parámetros con entrada de imagen y texto en estaciones de trabajo con suficiente VRAM o memoria unificada, usando llama.cpp u Ollama.
- Inferencia con latencia crítica en prompt: la variante Q2_0 ofrece 3,4 veces el throughput de prompt y 1,9 veces menor latencia extremo a extremo que IQ2_XS con un tamaño de fichero ligeramente menor, lo que la hace adecuada para aplicaciones interactivas donde el tiempo hasta el primer token es determinante.
- Servicio de chat conversacional de largo alcance: el modelo base es conversacional y el formato GGUF es compatible con endpoints, por lo que puede servirse detrás de una API compatible con OpenAI para asistentes multi-turno, siempre que el contexto disponible se confirme (no publicado).
- Procesamiento de documentos con imágenes: gracias al proyector de visión, se pueden enviar capturas, diagramas o páginas escaneadas junto con texto para tareas de extracción y resumen, en un pipeline image-text-to-text.
- Evaluación e investigación en cuantización: el repositorio permite reproducir y comparar los cuatro niveles de bpw (2,40 a 3,50) sobre el mismo modelo base, útil para estudiar el compromiso entre tamaño, velocidad y calidad en MoE de 512 expertos.
- Generación de código en producción: aunque la variante específica de código se publica por separado, el modelo base puede integrarse en pipelines de asistencia a la programación; la variante Coder retiene 256 de los 512 expertos por capa a 1,89 bpw efectivos y 58,4 GB totales, lo que reduce los requisitos de memoria.
- Despliegue en entornos con memoria limitada: la variante IQ2_XS (68,0 GB) es la más pequeña con calidad equivalente a su ancho de bits, adecuada para servidores con VRAM ajustada que necesiten el modelo completo con visión.

## Benchmarks y rendimiento

La model card no presenta una tabla numérica de benchmarks por tarea, sino referencias cualitativas al rendimiento relativo frente al modelo base:

| Variante | bpw | Tamaño total | Rendimiento relativo declarado |
|---|---|---|---|
| Q2_0 | 2,40 | 66,4 GB | La más rápida; 3,4x throughput de prompt y 1,9x menor latencia que IQ2_XS; tasa de decodificación estable entre cargas |
| IQ2_XS | 2,50 | 68,0 GB | La más pequeña a igual calidad |
| IQ3_XXS | 3,00 | 75,8 GB | Iguala al modelo base en AIME25 |
| IQ3_S | 3,50 | 83,6 GB | Recomendada; iguala o supera al modelo base en todas las tareas |

No se han publicado resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos el tamaño del fichero más el overhead de contexto y caché KV. Orientativamente, 66,4 GB (Q2_0), 68,0 GB (IQ2_XS), 75,8 GB (IQ3_XXS) y 83,6 GB (IQ3_S), más 0,91 GB del `mmproj` si se usa visión.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, se requieren configuraciones multi-GPU o GPUs de centro de datos con memoria agregada suficiente (A100 80 GB, H100 80 GB, etc.).
- Cabe en consumer GPU: no en una sola GPU de consumo; requiere múltiples GPU o memoria unificada de gran capacidad (por ejemplo, estaciones de trabajo Apple Silicon con memoria unificada amplia).
- Opciones de despliegue: llama.cpp, Ollama y LM Studio de forma nativa (GGUF estándar); otros runners compatibles con GGUF no especificados.
- Latencia y throughput: la model card indica que Q2_0 logra 3,4x el throughput de prompt y 1,9x menor latencia extremo a extremo que IQ2_XS, y que su tasa de decodificación se mantiene estable entre cargas de trabajo; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-GSQ-RCO (este) | 176,9 B totales, 10/512 expertos activos | no disponible | Apache 2.0 | GGUF (2,40-3,50 bpw) | Cuantización no uniforme por tensor con visión |
| Qwen3.8-Flash-Next-GSQ-RCO-Coder | no disponible (retiene 256/512 expertos, 1,89 bpw efectivos) | no disponible | Apache 2.0 | GGUF (58,4 GB) | Variante especializada en código |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre alternativas en la documentación proporcionada |

## Limitaciones y advertencias

- La cuantización a 2-3 bits introduce pérdida de calidad frente al modelo base; solo IQ3_S declara igualar o superar al base en todas las tareas, e IQ3_XXS solo en AIME25.
- La asignación de cuantización se hace por capa, no por experto, porque GGUF no puede expresar precisión por experto; esto limita la granularidad de la optimización.
- La tabla de embeddings n-gram (51,2 mil millones de parámetros) se mantiene fija a IQ4_NL y representa 28,8 GB en todas las variantes, lo que impone un suelo de tamaño difícil de reducir.
- La variante Q2_0 evita formatos con tablas de búsqueda grandes por coste de decodificación; otras variantes pueden ser más lentas en ese aspecto.
- Sesgos conocidos del modelo base: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; aplicable el riesgo habitual de los modelos generativos.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están publicados en esta ficha.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-Flash-Next por si imponen restricciones adicionales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.
- No se han publicado resultados numéricos de benchmarks en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sosiristseng/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante Coder: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- Organización DASLab: https://github.com/IST-DASLab
