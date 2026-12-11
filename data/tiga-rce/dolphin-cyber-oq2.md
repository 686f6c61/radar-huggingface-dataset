# TiGa-RCE/dolphin-cyber-oQ2

## Resumen

dolphin-cyber-oQ2 es una cuantización de precisión mixta del modelo dolphin-cyber, publicada por el usuario TiGa-RCE en Hugging Face. El checkpoint contiene 8.030.277.632 parámetros lógicos y ha sido comprimido mediante la herramienta oQ (oMLX v0.8.6rc1) hasta un promedio efectivo de 3,000 bits por peso, lo que reduce el almacenamiento a 2,805 GiB dentro de un repositorio de 3,0 GB. El resultado es un artefacto orientado a inferencia local eficiente en hardware Apple Silicon, dado que la librería declarada es MLX.

El modelo base pertenece a la familia dolphin, conocida por ser un ajuste fino de modelos abiertos con datasets orientados a instrucciones sin restricciones, y el sufijo "cyber" sugiere una especialización en ciberseguridad o contenido técnico ofensivo/defensivo. La ficha del autor no documenta el modelo original sobre el que se construyó, ni el proceso de entrenamiento o ajuste, por lo que buena parte de las especificaciones no están disponibles.

La relevancia de esta publicación es fundamentalmente práctica: demuestra la viabilidad de comprimir un modelo de 8B a ~3 GB con una distribución de bits heterogénea (capas en 2, 3 y 5 bits según su sensibilidad), un enfoque que busca preservar la calidad de las capas críticas mientras reduce agresivamente el resto. Es un artefacto de nicho, sin descargas ni validación comunitaria en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (inferido del tag `llama`; no confirmado en la model card) |
| Parámetros totales | 8.030.277.632 (8,03B) |
| Parámetros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | oQ mixed-precision: affine 2-bit group 64 (55,16% de pesos), affine 3-bit group 128 (31,76%), affine 3-bit group 64 (6,54%), affine 5-bit group 64 (6,54%), BF16 (0,003%); promedio efectivo 3,000 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors cuantizados para MLX (librería `mlx`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna más allá de las etiquetas del repositorio, que apuntan a un transformer decoder-only de la familia Llama. El checkpoint no incluye datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. El nombre "dolphin" remite a la familia de ajustes finos sin censura publicados por Eric Hartford y colaboradores, y "cyber" indica una especialización temática, pero ninguno de estos extremos está documentado en la model card de esta cuantización.

La innovación técnica destacable es el esquema de cuantización oQ de oMLX: una asignación no uniforme de bits por tensor según la sensibilidad de cada capa, con grupos de 64 o 128 pesos para las escalas affine. Las capas presumiblemente más críticas (atención, proyecciones de salida) se mantienen en 5 bits, mientras que el grueso de los pesos se comprime a 2 bits con grupo 64. El autor indica que el checkpoint fue recuantizado con oMLX v0.8.6rc1 y recomienda volver a descargarlo si se tenía una copia anterior, lo que sugiere correcciones de calidad entre versiones.

## Capacidades

- Generación de texto autoregresiva en formato conversacional, heredada del modelo base dolphin-cyber.
- Razonamiento y respuesta a instrucciones, presumiblemente con el estilo de ajuste de la familia dolphin.
- Especialización temática en ciberseguridad (inferida del nombre, no documentada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el tamaño de 2,8 GiB permiten ejecutar el modelo en equipos con 8-16 GB de memoria unificada, útil para pruebas de concepto sin GPU dedicada.
- Asistente de seguridad ofensiva en laboratorio: dado el sufijo "cyber" y el ajuste sin restricciones de la familia dolphin, puede emplearse para generar explicaciones de técnicas de pentesting en entornos controlados, siempre con revisión humana.
- Prototipado rápido de chatbots: al ser un modelo de 8B cuantizado, permite iterar sobre prompts y flujos conversacionales en local antes de desplegar una versión mayor.
- Análisis de texto técnico: resumen y reescritura de documentación de seguridad, informes de vulnerabilidades o notas de CTF, aprovechando el ajuste temático.
- Educación y formación: generación de ejercicios y explicaciones sobre conceptos de ciberseguridad para materiales de aprendizaje, con verificación posterior.
- Evaluación de cuantizaciones: sirve como caso de estudio para medir la degradación de calidad de un modelo 8B a 3 bits efectivos frente al checkpoint original en BF16.
- Pruebas de pipelines MLX: integración en flujos de trabajo con `mlx-lm` para validar latencia y consumo de memoria en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~2,8 GiB solo para los pesos; con overhead de contexto y caché KV, entre 3,5 y 5 GiB según longitud de contexto.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con al menos 8 GB de memoria unificada, dado que el formato es MLX. En GPUs NVIDIA no es directamente ejecutable sin conversión.
- Cabe en GPU de consumo: sí, en cualquier Mac con 8 GB o más de memoria unificada; también en GPUs NVIDIA de 8 GB si se convierte el checkpoint a otro formato.
- Opciones de despliegue: `mlx-lm` (nativo), y tras conversión a GGUF, llama.cpp u Ollama. vLLM y TGI no soportan MLX de forma nativa.
- Latencia y throughput: no disponibles; dependerán del chip Apple concreto y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dolphin-cyber-oQ2 | 8,03B | no disponible | oQ 3,0 bits efectivos (MLX) | no disponible | Hugging Face, 0 descargas |
| Modelo base dolphin-cyber (BF16) | presumiblemente 8B | no disponible | BF16 | no disponible | no verificado en esta búsqueda |
| Llama 3.1 8B Instruct | 8,03B | 128K | múltiples (GGUF, MLX, AWQ) | Llama 3.1 Community License | ampliamente disponible |
| Mistral 7B Instruct | 7,24B | 32K | múltiples | Apache 2.0 | ampliamente disponible |

La comparativa con alternativas establecidas es limitada porque no se dispone de datos de rendimiento del modelo base ni de su licencia. Frente a Llama 3.1 8B o Mistral 7B, la ventaja de este checkpoint es el tamaño reducido (2,8 GiB) para hardware Apple, mientras que las alternativas ofrecen contextos documentados, licencias claras y ecosistema de herramientas mucho más amplio.

## Limitaciones y advertencias

- La model card no documenta el modelo base exacto, el proceso de entrenamiento ni la licencia, lo que impide evaluar el uso comercial con seguridad.
- La cuantización a 2 bits en más de la mitad de los pesos puede degradar de forma notable la coherencia, el razonamiento y la fidelidad factual respecto al checkpoint original.
- Riesgo elevado de alucinación, agravado por el ajuste sin restricciones de la familia dolphin y por la compresión agresiva.
- El sesgo del modelo base es desconocido; los ajustes dolphin suelen reducir los filtros de seguridad, lo que aumenta el riesgo de generar contenido dañino o inexacto.
- Longitud de contexto e idiomas soportados no están documentados.
- Formato MLX: no es portable directamente a ecosistemas CUDA sin conversión previa.
- Sin descargas ni likes en el momento de la consulta: no hay validación comunitaria de la calidad del checkpoint.
- El autor advierte de que versiones anteriores del checkpoint deben descargarse de nuevo, lo que indica posibles defectos corregidos en la recuantización.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/dolphin-cyber-oQ2
- Repositorio de la herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
