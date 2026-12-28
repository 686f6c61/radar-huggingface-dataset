# turkishai/Qwen3-4B

## Resumen

Qwen3-4B es la versión de 4.000 millones de parámetros de la tercera generación de modelos Qwen, desarrollada por el equipo Qwen de Alibaba. Es un modelo de lenguaje causal denso pensado para generación de texto conversacional, razonamiento, código y matemáticas, con la particularidad de soportar un modo de razonamiento ("thinking") activable y desactivable dentro del mismo modelo, algo que en generaciones anteriores requería modelos separados.

El repositorio analizado, `turkishai/Qwen3-4B`, es una réplica de los pesos originales de `Qwen/Qwen3-4B` publicada por la comunidad Turkish AI el 24 de diciembre de 2026, con una model card orientada a experimentos de instrucciones en turco (comparación de modos con y sin razonamiento sobre el conjunto `bezir/IFEval_tr`). Los pesos son idénticos a los del modelo original; el valor añadido del repositorio es la documentación en turco, no un fine-tuning.

Su relevancia práctica radica en que combina 32.769 tokens de contexto nativo (ampliable a 131.072 con YaRN), soporte de más de 100 idiomas, llamada a herramientas y licencia Apache 2.0, lo que lo convierte en una opción ligera y permisiva para despliegue en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (decoder-only), GQA, 36 capas |
| Parametros totales | 4.022.468.096 (4,0 B según model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (formato safetensors en precisión estándar; cuantizaciones GGUF/AWQ no listadas en la ficha) |
| Idiomas soportados | 100+ idiomas y dialectos según la model card del modelo base; campo `language` no informado en el repo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 8,1 GB) |

Otros datos técnicos: 32 cabezas de atención para Q y 8 para KV (GQA), 3,6 B de parámetros excluyendo embeddings, pipeline `text-generation`, compatible con `transformers` (requiere >= 4.51.0 para reconocer `qwen3`).

## Arquitectura y entrenamiento

Qwen3-4B es un transformer causal denso con 36 capas y atención con query/key-value agrupado (GQA, 32 cabezas Q y 8 KV), lo que reduce el coste de memoria de la caché KV frente a atención multi-cabeza completa. El modelo fue entrenado en dos fases según la model card: preentrenamiento y postentrenamiento, partiendo del checkpoint `Qwen/Qwen3-4B-Base`.

La innovación principal de la familia Qwen3 es el conmutado sin fisuras entre modo de razonamiento y modo directo dentro de un único conjunto de pesos: el modo razonamiento se activa o desactiva mediante texto de plantilla de chat (etiquetas think y palabras clave `/think` y `/no_think`), de modo que el mismo modelo genera cadenas de razonamiento extendidas para tareas lógicas, matemáticas y de código, o respuestas directas de baja latencia para diálogo general. El modo razonamiento se entrena con refuerzo sobre tareas con respuesta verificable. La model card no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO en concreto, por lo que esos datos figuran como no disponibles.

## Capacidades

- Generación de texto conversacional multi-turno y creativa.
- Modo de razonamiento conmutables (thinking no-thinking) en un mismo modelo mediante etiquetas think y marcas `/think` y `/no_think`.
- Razonamiento lógico y matemático (el modo thinking está diseñado para problemas complejos).
- Generación y razonamiento de código.
- Llamada a herramientas (tool calling / function calling) tanto con razonamiento activado como desactivado.
- Flujos de agente y razonamiento multi-paso.
- Seguimiento de instrucciones multilingüe y traducción en más de 100 idiomas y dialectos, según la model card.
- Manejo de documentos largos mediante contexto de 131.072 tokens con activación YaRN.
- Compatibilidad con TGI (`text-generation-inference`) y con endpoints/API compatibles.

## Casos de uso

- Atención al cliente multilingüe: conversaciones multi-turno con contexto de 32.768 tokens nativos permiten conservar el historial de varias interacciones y razonar sobre normativas internas sin truncar; el modo no-thinking reduce latencia en respuestas rutinarias.
- Generación de código en pipelines de CI/CD: soporta tool calling y puede invocarse para revisar, corregir o documentar código, con modo thinking para diagnósticos de errores complejos y modo directo para reescrituras rápidas.
- Agentes de automatización de tareas: el soporte de function calling y razonamiento multi-paso permite orquestar herramientas externas (APIs, consultas SQL, navegación) en bucles de agente; el bajo tamaño (4 B) hace viable desplegarlo junto al orquestador.
- Asistente de razonamiento matemático y lógica: con el modo thinking activado, el modelo compone cadenas de razonamiento largas adecuadas para problemas de competición, validación de demostraciones y resolución de puzzles; la model card de esta réplica lo demuestra con un rompecabezas de ordenación.
- Traducción y análisis de documentos largos: con YaRN a 131.072 tokens puede procesar informes extensos, extraer resúmenes estructurados y traducir entre más de 100 idiomas sin segmentar el documento.
- Prototipado en cuotas de bajo presupuesto o equipos de escritorio: 4,0 B de parámetros permiten inferencia en GPU de consumo, útil para demos, pruebas de evaluación con conjuntos como `bezir/IFEval_tr` y experimentos de ajuste de instrucciones.
- Enrutador o clasificador de consultas: con modo no-thinking puede actuar como primera capa que decide qué tarea requiere razonamiento y cuál no; su competitividad en seguimiento de instrucciones con contexto largo se puede medir con IFEval.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este repositorio. La model card de la réplica no presenta tablas numéricas propias y la ficha no incluye los resultados del modelo base; se remite a la documentación oficial de Qwen3 para evaluaciones (blog, GitHub). La model card de la réplica sí propone evaluar empíricamente el seguimiento de instrucciones en turco con el conjunto `bezir/IFEval_tr`, comparando el modo thinking y el modo directo, pero no ofrece métricas agregadas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB para pesos; más caché KV, que con GQA (8 cabezas KV por capa) crece según longitud de contexto: una ventana de 32 K consume varios GB adicionales según lote.
- Cuantizado a 8 bits: aproximadamente 4-5 GB de pesos; a 4 bits: aproximadamente 2,5-3 GB, lo que lo hace apto para GPUs de 6-8 GB con contexto moderado.
- GPU recomendadas de gama alta: A100 40/80 GB y H100 para lotes grandes y contexto de 131 K con YaRN.
- GPU de consumo: cabe en RTX 4090 (24 GB) sin problema en bf16 a contexto completo; cabe en tarjetas de 8-12 GB (RTX 3060 Ti, RTX 4070) en bf16 con contexto moderado o en cuantización de 4-8 bits.
- Opciones de despliegue: `transformers` (requiere >= 4.51.0), vLLM, llama.cpp y Ollama mediante conversión a GGUF, Text Generation Inference (TGI), y endpoints compatibles según los tags del Hub.
- Latencia y throughput: no disponibles en la información proporcionada; dependen de la GPU, la cuantización y si se activa el modo de razonamiento, que incrementa notablemente los tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modo razonamiento | Licencia | Comentario |
|---|---|---|---|---|---|
| Qwen3-4B (replica turbihai) | 4,0 B (denso) | 32.768 nativos / 131.072 con YaRN | Si, conmutable en un mismo modelo | Apache 2.0 | Pesos idénticos al original; documentación y ejemplos en turco |
| Qwen/Qwen3-4B (original) | 4,0 B (denso) | 32.768 / 131.072 | Si | Apache 2.0 | Fuente de los pesos; model card completa con benchmarks y guía de despliegue |
| Llama 3.2 3B Instruct | 3,2 B (denso) | 131.072 | No | Licencia comunitaria Llama (restringida) | Contexto largo nativo, pero sin modo thinking y licencia menos permisiva |
| Gemma 3 4B IT | 4,0 B (denso) | 131.072 | No | Licencia Gemma (condiciones de uso) | Multilingüe y contexto largo; licencia con restricciones frente a Apache 2.0 |

En términos de tamaño y categoría, Qwen3-4B es directamente comparable con Llama 3.2 3B y Gemma 3 4B; su diferenciador principal es el modo de razonamiento conmutable y la licencia Apache 2.0, sin las restricciones de licencias comunitarias. El repositorio `turkishai/Qwen3-4B` no añade capacidades sobre el original: para producción conviene referenciar el repositorio oficial `Qwen/Qwen3-4B`, ya que la réplica no incluye benchmarks propios ni un fine-tuning verificable (la model card no aporta evidencia de modificación de pesos).

## Limitaciones y advertencias

- La model card de este repositorio no presenta evaluaciones numéricas; no se puede cuantificar el rendimiento del modo thinking frente al directo sin ejecutar evaluaciones propias.
- La tarjeta advierte de repeticiones sin fin en algunos casos y recomienda ajustar los parámetros de muestreo y fijar `presence_penalty` a 1,5.
- El campo `language` del Hub está vacío; el soporte de 100+ idiomas proviene de la model card del modelo base y no está verificado en esta réplica.
- Riesgo de alucinación inherente a modelos de 4 B en tareas de conocimiento factual; el modo de razonamiento no elimina sesgos de datos.
- Para usar 131.072 tokens se debe activar YaRN; el contexto nativo es de 32.768 tokens y las ventanas largas aumentan el coste de memoria de la caché KV.
- Licencia Apache 2.0 permisiva, pero se recomienda mantener la atribución a Qwen/Alibaba y referenciar el repositorio oficial y el aviso de licencia que la propia réplica enlaza.
- El repositorio es una réplica con fines divulgativos en turco; para uso en producción, actualizaciones y parches de seguridad es preferible descargar los pesos de `Qwen/Qwen3-4B`, que incluyen el aviso de licencia y la documentación técnica oficial.

## Enlaces

- Repositorio de la réplica: https://huggingface.co/turkishai/Qwen3-4B
- Repositorio oficial del modelo: https://huggingface.co/Qwen/Qwen3-4B
- Revisión concreta citada de los pesos originales: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Licencia oficial del modelo original: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Página experimental de la réplica (turco): https://turkishai-blog.static.hf.space/kartlar/qwen3-4b.html
- Conjunto de evaluación IFEval en turco: https://huggingface.co/datasets/bezir/IFEval_tr
- Artículo relacionado de Turkish AI: https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Listado de modelos de Turkish AI: https://turkishai-blog.static.hf.space/modeller.html
- Paper referenciado en los tags (arXiv 2309.00071): https://arxiv.org/abs/2309.00071
- Paper referenciado en los tags (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
