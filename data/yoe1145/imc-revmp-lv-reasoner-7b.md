# Yoe1145/imc-revmp-lv-reasoner-7b

## Resumen

`Yoe1145/imc-revmp-lv-reasoner-7b` es un repositorio de investigación publicado en Hugging Face por el usuario Yoe1145 el 27 de diciembre de 2026, orientado al marco teórico **Iterative Markovian Compression (IMC)**. Su objetivo es comprimir trayectorias de búsqueda no markovianas (MCTS, DFS con backtracking y cadenas de razonamiento largas) en políticas markovianas de memoria constante O(1) mediante dos técnicas: **Reverse-Time Markovian Projection (RevMP)** y un objetivo de **Log-Variance (LV)** con replay buffer anclado. El marco incluye demostraciones formales (Proposiciones 1 a 3), una suite de benchmarks reproducible, un agente razonador con "blackboard" de contexto constante y borradores de artículo de taller en inglés y japonés.

A pesar del nombre del repositorio, la model card indica explícitamente que los pesos LoRA de 7B están *planeados para una subida posterior*: el repositorio contiene código Python, pruebas, figuras y borradores LaTeX, pero no pesos del modelo. El tamaño del repositorio es de 0,0 GB, con 0 descargas y 1 like en el momento de la consulta. La relevancia actual es teórica: propone un marco para reducir el coste de memoria O(T) del test-time compute a O(1) sin sacrificar la tasa de acierto del profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como pesos; el marco objetivo es un transformer de 7B con pesos LoRA (planificados, no publicados) |
| Parametros totales | 7B (según el nombre del repositorio; pesos no disponibles) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | Contexto constante O(1) por diseño del marco IMC; valor numérico no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 para el código (`*.py`); todos los derechos reservados para borradores de artículo, pruebas y figuras (`*.tex`, `*.png`, `README.md`) |
| Formato de pesos | No disponible (no hay pesos publicados); el repositorio contiene código Python y LaTeX |

## Arquitectura y entrenamiento

El marco propone destilar una medida de trayectorias de búsqueda no markoviana P^search(X_{0:T} | x_0) en una política markoviana ligera π_θ(a_t | x_t, x_0, t) que elige la siguiente transición usando solo el problema fijo x_0 y el estado actual x_t. La **Proposición 1** demuestra que condicionar el núcleo markoviano proyectado al problema inicial x_0 preserva todas las marginales condicionales y el emparejamiento exacto problema–solución; omitir x_0 rompe el emparejamiento cuando trayectorias de problemas distintos se cruzan en un estado intermedio.

El entrenamiento combina dos objetivos: L_joint = L_FwdMP + β · L_LV, donde el objetivo **Log-Variance** evita la constante de normalización intratable log Z_0 aprovechando la invarianza de la varianza frente a desplazamientos. La **Proposición 2** demuestra que el LV estático off-policy colapsa en ciclos de longitud 2 cuando el profesor es auto-evitante (DFS/MCTS con conjuntos de visitados), porque la masa fuera del soporte no queda restringida; la solución propuesta es mezclar rollouts on-policy en un replay buffer P^v_mix = (1-α)P^tree + α P_θ (la Proposición 3 aparece mencionada pero su enunciado no está incluido en el texto proporcionado). No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; la etiqueta de pipeline es `reinforcement-learning`.

## Capacidades

- Razonamiento de múltiples pasos con memoria constante O(1) mediante proyección markoviana inversa en el tiempo.
- Soporte teórico y práctico para comprimir trayectorias de MCTS, backtracking DFS y cadenas de razonamiento largas.
- Agente razonador con "blackboard" de contexto constante y agente de programación (código incluido en el repositorio).
- Objetivo de Log-Variance anclado con replay buffer para entrenamiento off-policy estable.
- Clientes HTTP sin dependencias para la API de Gemini y para APIs compatibles con OpenAI (OpenAI, vLLM, Ollama, LiteLLM).
- Capacidades multilingües limitadas a inglés y japonés según las etiquetas de la model card.
- Suite de benchmarks reproducible y constructor de datasets incluidos en el repositorio.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- **Investigación en test-time compute**: el código y las pruebas permiten reproducir la comparación entre Forward BC, Filtered BC, Loop-Erased BC y el método RevMP+LV sobre problemas de búsqueda; es adecuado porque la suite de benchmarks está incluida y es reproducible.
- **Compresión de agentes basados en MCTS**: un desarrollador puede sustituir un agente que mantiene árboles de búsqueda completos (memoria O(T)) por una política markoviana de memoria O(1) entrenada con RevMP+LV, reduciendo el uso de KV cache en inferencia prolongada.
- **Destilación de solucionadores con backtracking**: el marco está diseñado para profesores DFS/MCTS auto-evitantes; el replay buffer anclado evita el colapso en ciclos de 2 que sufren los métodos off-policy estáticos.
- **Agente de programación iterativo**: el repositorio incluye un agente de programación con blackboard que puede usarse como referencia para integrar edición iterativa de código con contexto acotado.
- **Integración con backends existentes**: los clientes HTTP sin dependencias permiten conectar el agente con vLLM, Ollama, LiteLLM, OpenAI o Gemini sin instalar bibliotecas adicionales, útil en entornos restringidos.
- **Generación de datasets de trayectorias**: el constructor de datasets incluido permite crear registros de búsqueda para entrenar o evaluar políticas markovianas en problemas nuevos.
- **Reproducción académica**: los borradores LaTeX con las demostraciones de las Proposiciones 1 y 2 y las figuras permiten citar y verificar el marco en trabajos de investigación (con obligación de citación según la licencia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una "suite de benchmarks reproducible" incluida en el repositorio, pero no se proporcionan cifras numéricas de MMLU, HumanEval, GSM8K ni de las tasas de acierto del método frente a las líneas base.

## Requisitos de hardware

- No hay pesos publicados, por lo que no es posible estimar VRAM de inferencia para el modelo de 7B.
- Para el modelo objetivo de 7B con pesos LoRA (cuando se publique), se esperaría un rango típico de 14–16 GB en FP16 y 4–6 GB en cuantización de 4 bits, pero esta estimación no procede de datos proporcionados y debe verificarse cuando estén disponibles los pesos.
- El código de clientes HTTP puede ejecutarse en CPU sin GPU, ya que las inferencias se delegan a APIs externas (Gemini, OpenAI) o a servidores locales (vLLM, Ollama, LiteLLM).
- No se documentan GPUs recomendadas ni latencia o throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Pesos publicados |
|---|---|---|---|---|---|
| `Yoe1145/imc-revmp-lv-reasoner-7b` | 7B (LoRA planificado) | O(1) por diseño | Compresión markoviana de búsqueda (MCTS/DFS/CoT) | Apache 2.0 (código); todos los derechos reservados (artículos y figuras) | No |
| Modelos de razonamiento de 7B tipo Qwen/DeepSeek | 7B | No disponible en esta información | Razonamiento con cadena larga | No disponible en esta información | No disponible en esta información |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría; los datos de modelos comparables no están en la información proporcionada.

## Limitaciones y advertencias

- **No hay pesos publicados**: el repositorio contiene código, pruebas y artículos, pero los pesos LoRA de 7B están planificados para una subida posterior; no es posible ejecutar el modelo como un checkpoint estándar.
- **Licencia mixta**: el código Python es Apache 2.0, pero los borradores de artículo, demostraciones, figuras y el README están bajo "todos los derechos reservados" con citación obligatoria y prohibición de plagio; debe revisarse antes de uso comercial o académico.
- **Idiomas limitados**: solo inglés y japonés según las etiquetas de la model card; el rendimiento en castellano no está documentado.
- **Riesgo teórico identificado por el propio autor**: el LV estático off-policy colapsa en ciclos de 2 en profesores auto-evitantes (Proposición 2), por lo que cualquier implementación sin replay buffer anclado puede degradarse a 0% de tasa de acierto.
- **Sin datos de benchmarks numéricos**: no hay cifras verificables de rendimiento frente a líneas base, lo que impide evaluar la mejora práctica.
- **Sesgos y alucinación**: no se documentan análisis de sesgos ni tasas de alucinación en la información disponible.
- **Madurez**: repositorio creado el 2026-12-27 con 0 descargas y 1 like; no hay evidencia de uso en producción ni de comunidad que lo valide.

## Enlaces

- Hugging Face: https://huggingface.co/Yoe1145/imc-revmp-lv-reasoner-7b
- Artículo de taller en inglés (PDF, referenciado en la model card): `searchtomarkovworkshoppaperen.pdf`
- Artículo de taller en japonés (PDF, referenciado en la model card): `search_to_markov_workshop_paper_ja.pdf`
- README en japonés (referenciado en la model card): `README_ja.md`
- Fuentes LaTeX de los artículos y figuras (incluidas en el repositorio)
