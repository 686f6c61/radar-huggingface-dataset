# OctoReasoner/EXAONE-Deep-2.4B-Cascade-RL

## Resumen
EXAONE-Deep-2.4B-Cascade-RL es un ajuste fino del modelo LGAI-EXAONE/EXAONE-Deep-2.4B publicado por OctoReasoner el 25 de diciembre de 2026 en Hugging Face. El modelo está orientado a generación de código y razonamiento de código, según las etiquetadas de la model card (code, code-generation, code-reasoning), y se distribuye en formato transformers/safetensors con 2.405.327.360 parámetros según los metadatos del Hub. Su particularidad técnica es el entrenamiento con refuerzo mediante los algoritmos CISPO y Verl, documentados en las etiquetas del repositorio. El modelo está accesible bajo acceso restringido (gated) y licencia exaone, lo que condiciona su uso comercial.

La relevancia de este ajuste radica en que aplica técnicas de reinforcement learning sobre un modelo de 2.4B paramétricamente pequeño, un tamaño que típicamente cabe en GPUs de consumo y permite despliegues locales. No obstante, la información disponible en la model card es muy escasa: no se detallan los idiomas soportados, la longitud de contexto, la composición del dataset de entrenamiento (solo se referencia el dataset OctoReasoner/FinalMix3), ni resultados de benchmarks. El repo ocupa 4.8 GB, coherente con pesos en safetensors de 2.4B parámetros en precisión bf16/fp16 más archivos auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LGAI-EXAONE/EXAONE-Deep-2.4B); detalles internos no disponibles |
| Parametros totales | 2.405.327.360 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | exaone (licencia propia de LG AI Research) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de LGAI-EXAONE/EXAONE-Deep-2.4B, un transformer decoder-only de 2.4B parámetros de LG AI Research. Sobre esa base se ha aplicado un ajuste fino con reinforcement learning usando el framework Verl y el algoritmo CISPO (según las etiquetas reinforcement-learning, cispo, verl). El dataset de entrenamiento referenciado es OctoReasoner/FinalMix3. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo etapas de SFT, DPO o RLHF adicionales, ni sobre innovaciones concretas como decodificación especulativa o atención lineal. La model card menciona etiquetas de razonamiento tipo think propias de la familia EXAONE-Deep, pero no se detallan sus características específicas en este ajuste.

## Capacidades
- Generación de texto y razonamiento, con especial énfasis en código (code, code-generation, code-reasoning según las etiquetas del repositorio).
- Razonamiento multi-paso orientado a tareas de programación, mediante entrenamiento con refuerzo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- Capacidad especial: etiquetas think heredadas de la familia EXAONE-Deep para razonamiento explícito.

## Casos de uso
- Asistente de programación local: con 2.4B parámetros, el modelo puede ejecutarse en una GPU de consumo y servir como autocompletado o generación de fragmentos de código en entornos de desarrollo con requisitos de privacidad.
- Generación de código en pipelines de integración continua: el tamaño reducido permite desplegarlo en runners con GPU modesta para generar parches, tests unitarios o documentación técnica a partir de diffs.
- Razonamiento de código en tareas de depuración: la entrenamiento con refuerzo orientado a code-reasoning sugiere capacidad para analizar trazas de error y proponer correcciones, siempre que el contexto lo permita (no documentado).
- Experimentación en investigación de RL: el modelo es útil como banco de pruebas para reproducir o comparar técnicas CISPO/Verl frente a SFT o DPO en tareas de código, dado que el checkpoint está publicado.
- Evaluación de ajustes finos sobre EXAONE-Deep-2.4B: sirve como punto de comparación para investigadores que trabajan con la familia EXAONE-Deep.
- Prototipado de asistentes conversacionales locales: la arquitectura transformer decoder-only con soporte conversacional (etiqueta conversational) permite usarlo en prototipos de chat con requisitos de recursos limitados.
- Educación y demostraciones de RL aplicado a LLM: el repo documenta las técnicas empleadas y puede usarse en tutoriales sobre entrenamiento con CISPO/Verl.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. Con 2.405.327.360 parámetros, en bf16/fp16 serían necesarios en torno a 4,8 GB de VRAM para los pesos, más overhead de contexto y activaciones (estimación basada en el tamaño del repo de 4.8 GB, no en datos de la model card).
- GPU recomendadas: no disponible. Por tamaño, GPUs de consumo con 8-12 GB de VRAM podrían ser suficientes en precisión nativa, aunque no se confirma.
- Cabida en GPU de consumo: previsiblemente sí en tarjetas de 8 GB o más, condicionado a la cuantización y longitud de contexto (no documentadas).
- Opciones de despliegue: transformers (soportado); vLLM, llama.cpp, Ollama, TGI: no disponible (el formato distribido es safetensors, sin GGUF documentado).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OctoReasoner/EXAONE-Deep-2.4B-Cascade-RL | 2.405.327.360 | no disponible | exaone | Hugging Face, acceso restringido (gated) |
| LGAI-EXAONE/EXAONE-Deep-2.4B (base) | 2.4B | no disponible | exaone | Hugging Face |
| Alternativas de ~2-3B para código | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento ni para identificar alternativas concretas con datos verificables en la búsqueda realizada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgos.
- Riesgo de alucinación: no evaluado; no hay benchmarks publicados que permitan estimarlo.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados, lo que impide planificar usos multilingües o con ventanas largas.
- Restricciones de licencia: la licencia es "exaone" (propia de LG AI Research), con campos adicionales no detallados en la ficha; es imprescindible revisar el texto de la licencia antes de cualquier uso comercial o redistribución.
- Acceso restringido: el repositorio es gated, requiere aceptar condiciones en Hugging Face para su descarga.
- Madurez: el modelo se creó el 25-12-2026 y solo tiene 10 descargas y 0 likes en el momento de la consulta; no hay evidencia de madurez en producción.
- Ausencia de documentación técnica: no se documentan arquitectura interna, dataset de entrenamiento en detalle, hiperparámetros de RL ni evaluaciones, lo que limita la reproducibilidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/OctoReasoner/EXAONE-Deep-2.4B-Cascade-RL
- Modelo base: LGAI-EXAONE/EXAONE-Deep-2.4B (disponible en Hugging Face, URL no proporcionada en la búsqueda)
- Dataset de entrenamiento: OctoReasoner/FinalMix3 (disponible en Hugging Face, URL no proporcionada en la búsqueda)
- Repositorio de resultados de búsqueda web encontrados: https://www.zhihu.com/people/yang-lei-96-72 (perfil de usuario, no relacionado con el modelo)
- No se han encontrado otros enlaces relevantes (papers, blogs, repos, demos) en la información disponible.
