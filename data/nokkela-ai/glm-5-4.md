# nokkela-ai/GLM-5.4

## Resumen

GLM-5.4 es un modelo de lenguaje de gran escala publicado por nokkela-ai en el repositorio de Hugging Face `nokkela-ai/GLM-5.4`, descrito por su model card como el primer modelo insignia construido sobre la arquitectura Loop Transformer, con un nivel de capacidad que el autor equipara al de modelos de 2T a 3T de parámetros. El objetivo declarado es el "Generalized Coding": llevar el código como base para resolver un rango más amplio de tareas y desbloquear nuevas capacidades, en la línea del trabajo previo GLM-5 orientado a agentes de ingeniería.

El modelo se distribuye únicamente en pesos transformers (`library_name: transformers`, arquitectura `glm_loop`) con etiquetas `mxfp8` y `region:eu`, lo que apunta a un despliegue en formato MXFP8 y a una distribución con restricciones geográficas europeas. El repositorio ocupa 676,4 GB, está etiquetado como `text-generation` y `conversational`, soporta inglés y chino, y se acompaña de informes técnicos en arXiv y recetas de despliegue para SGLang, vLLM, TokenSpeed y Transformers.

Su relevancia actual radica en la propuesta arquitectónica: un Loop Transformer frente al transformer estándar, presentado como una vía para alcanzar capacidad de modelos multi-billonarios con un coste de parámetros menor. No obstante, la información pública disponible es muy limitada en cuanto a número exacto de parámetros, ventana de contexto, datos de entrenamiento y benchmarks.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (familia `glm_loop`), transformer con bucle iterativo |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP8 (etiqueta `mxfp8`); no se detallan otros formatos |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Other (licencia personalizada, no estándar) |
| Formato de pesos | Transformers (safetensors presumiblemente, no confirmado); repo de 676,4 GB |

## Arquitectura y entrenamiento

La model card identifica a GLM-5.4 como el primer modelo insignia construido sobre la arquitectura Loop Transformer, una variante del transformer en la que el bloque de capas se aplica de forma iterativa (bucle) antes de producir la salida. El autor afirma que este diseño permite alcanzar niveles de inteligencia comparables a modelos de 2T-3T de parámetros sin especificar el tamaño real del modelo. La documentación técnica de referencia es el informe "GLM-5: from Vibe Coding to Agentic Engineering" (arXiv:2602.15763), del que esta ficha no ha podido extraer detalles concretos de configuración.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si se aplicaron etapas de RLHF, DPO o refuerzo con ejecución de código, ni sobre innovaciones adicionales como decodificación especulativa o atención lineal. La etiqueta `mxfp8` sugiere que existe una variante cuantizada en formato de 8 bits con escalado de micro-bloques, pero no se documenta el procedimiento de cuantización ni los formatos alternativos.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Orientación explícita al código dentro del marco "Generalized Coding", que el autor presenta como base para resolver tareas más amplias que la generación de código pura.
- Capacidad declarada de aproximarse a modelos de 2T-3T de parámetros en tareas de inteligencia general, según afirmación del autor sin datos de benchmark que la respalden.
- Compatibilidad con la librería `transformers` mediante la arquitectura `glm_loop`.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su exposición como servicio de inferencia.
- Capacidad de tool calling, agentes o razonamiento multi-paso: no disponible en la información pública.
- Modo de razonamiento (etiquetas think), visión o audio: no disponible en la información pública.

## Casos de uso

- Asistencia a la programación en IDE: dado su enfoque explícito en "Generalized Coding", el modelo puede integrarse como backend de autocompletado, generación de funciones y explicación de código, siempre que la ventana de contexto y los benchmarks de generación de código se confirmen fuera de la model card.
- Agentes de ingeniería de software: el informe técnico del que deriva (GLM-5) se titula "from Vibe Coding to Agentic Engineering", por lo que el uso previsto es la orquestación de tareas de desarrollo en varios pasos, aunque la model card no detalla capacidades concretas de tool calling.
- Atención al cliente multilingüe inglés-chino: el soporte bilingüe en y zh lo hace apto para flujos conversacionales en mercados donde se cruzan ambos idiomas.
- Generación de código para pipelines de CI/CD: puede integrarse como servicio vía vLLM o SGLang para tareas de revisión automatizada, generación de tests o documentación de código, aprovechando la compatibilidad con esos frameworks.
- Despliegue soberano en la UE: las etiquetas `region:eu` y `license:other` indican una distribución orientada a la región europea, lo que encaja en casos de uso con requisitos de localización de datos.
- Investigación sobre arquitecturas Loop Transformer: como primer modelo insignia de esta arquitectura, es un caso de estudio para equipos que quieran evaluar iteración de bloques frente a escalado de parámetros.
- Evaluación comparativa de capacidad: su tamaño de repositorio (676,4 GB) sugiere una instalación tipo cluster, adecuada para laboratorios que quieran medir su afirmada paridad con modelos 2T-3T.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo afirma que GLM-5.4 "reaches intelligence levels comparable to 2T-3T parameter models" sin ofrecer tablas de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware

- Tamaño del repositorio: 676,4 GB, lo que implica requisitos de almacenamiento y VRAM muy elevados, probablemente en el orden de cientos de GB en formato MXFP8.
- VRAM estimada para inferencia: no disponible de forma exacta; por el tamaño del repo, no es viable en GPU de consumo.
- GPU recomendadas: no disponible en la documentación; por la escala de pesos, solo GPU de centro de datos (A100 80 GB, H100, H200 o superiores, en configuraciones multi-GPU) son plausibles.
- No cabe en GPU de consumo (rol de RTX 4090, RTX 5090, etc.).
- Opciones de despliegue documentadas: SGLang, vLLM, TokenSpeed y Transformers, cada una con su receta correspondiente en los enlaces del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4 | No disponible (equivalente declarado a 2T-3T) | No disponible | Sin benchmarks públicos | Other | Hugging Face + API Z.ai |
| GLM-5 | No disponible en esta ficha | No disponible | Informe técnico arXiv:2602.15763 | No disponible | arXiv + repo zai-org |
| Alternativas de 2T-3T (p. ej. modelos insignia abiertos) | 2T-3T declarados | No disponible | No disponible | No disponible | No verificable con esta información |

La comparativa numérica no es posible con la información disponible: no se han publicado parámetros exactos ni resultados de benchmarks para GLM-5.4 ni para los modelos de referencia que el autor cita.

## Limitaciones y advertencias

- No hay benchmarks públicos que respalden la afirmación de paridad con modelos de 2T-3T de parámetros.
- Idiomas oficialmente soportados: solo inglés y chino; otros idiomas, incluido el español, pueden degradar el rendimiento y no están declarados.
- Licencia `other`: es una licencia personalizada, por lo que hay que revisar los términos exactos antes de cualquier uso comercial o redistribución.
- Etiqueta `region:eu`: la disponibilidad puede estar restringida geográficamente, lo que afecta a despliegues fuera de la UE.
- Ausencia de información sobre tool calling, agentes y modo de razonamiento: no conviene asumir estas capacidades en producción sin pruebas directas.
- Tamaño del repositorio (676,4 GB) y formato MXFP8: alta barrera de entrada para inferencia local y menor portabilidad frente a pesos BF16/INT8/INT4 estándar.
- Sesgos conocidos y riesgo de alucinación: no documentados en la model card; como en cualquier modelo de lenguaje, deben evaluarse en ámbito concreto antes de producción.
- Ventana de contexto no documentada: es un factor crítico para casos de uso sobre código o documentos largos; debe verificarse con la configuración de `transformers`/`vLLM` antes de dimensionar.
- Número de parámetros no publicado: complica la planificación de infraestructura y la comparativa justa frente a otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/nokkela-ai/GLM-5.4
- Informe técnico (arXiv): https://arxiv.org/abs/2602.15763
- Blog oficial GLM-5.4: https://z.ai/blog/glm-5.4
- Documentación API Z.ai: https://docs.z.ai/guides/llm/GLM-5.4
- Repositorio GitHub de la familia GLM-5: https://github.com/zai-org/GLM-5
- Receta SGLang: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- Receta vLLM: https://recipes.vllm.ai/zai-org/GLM-5.4
- Receta TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#glm-5-4
- Documentación Transformers (`glm_loop`): https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md
- Comunidad Discord: https://discord.gg/QR7SARHRxK
