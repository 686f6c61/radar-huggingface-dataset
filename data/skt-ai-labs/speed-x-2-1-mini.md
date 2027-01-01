# sKT-Ai-Labs/Speed-X-2.1-Mini

## Resumen
Speed X 2.1 Mini es un modelo de decisión tipada (typed decisions) desarrollado por sKT-Ai-Labs, entrenado desde cero con arquitectura MoE propia. Su función no es la generación de texto libre, sino seleccionar una opción óptima entre un conjunto de candidatos `Options:` dado un estado o contexto, devolviendo además probabilidades calibradas sobre cada alternativa.

El modelo cuenta con aproximadamente 880,5 millones de parámetros totales y se distribuye en formato safetensors bajo licencia Apache 2.0, con código personalizado que requiere `trust_remote_code=True`. Por su diseño orientado a decisiones discretas con salida probabilística, resulta relevante para sistemas de enrutamiento, clasificación y agentes que necesitan decisiones auditables en lugar de texto generativo.

No se dispone de información sobre el número de parámetros activos, la longitud de contexto, los idiomas soportados ni el proceso de entrenamiento en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con arquitectura personalizada (custom architecture) |
| Parámetros totales | 880.507.392 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el ejemplo de la model card usa bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Speed X 2.1 Mini es un modelo MoE (mixture of experts) entrenado desde cero y etiquetado por el autor como modelo de decisión con decisiones tipadas. La model card indica que el modelo recibe un estado actual y un conjunto de opciones (`Options:`) y selecciona la elección óptima junto con probabilidades calibradas. La arquitectura es personalizada y requiere cargar el código remoto del repositorio (`trust_remote_code=True`), por lo que no es compatible con implementaciones estándar de transformers sin ese código.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal. Tampoco se especifica el número de expertos ni cuántos se activan por token.

## Capacidades
- Selección de decisiones tipadas: elige una opción entre candidatos etiquetados y devuelve la mejor alternativa.
- Estimación de probabilidades calibradas sobre el conjunto de opciones, normalizadas mediante el procedimiento de la función `decide` incluida en la model card.
- Generación de texto condicionada a un formato de prompt con secciones `### User:` y `### Assistant:`.
- Uso como clasificador de decisiones enrutadas (por ejemplo, asignar una consulta a un equipo o categoría).
- Soporte de conversación básica según la etiqueta `conversational` del Hub.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso
- Enrutamiento de tickets de atención al cliente: el modelo recibe el mensaje del usuario y una lista de equipos o categorías, y devuelve la opción más probable con su distribución de probabilidades, lo que permite derivar la consulta al equipo adecuado y registrar la confianza de la decisión.
- Clasificación binaria de decisiones de negocio: con opciones `true`/`false` como en el ejemplo de la model card (por ejemplo, autorizar un reembolso), el modelo ofrece una decisión y su probabilidad asociada para integrarla en flujos de aprobación.
- Sistemas de decisión auditables: al devolver probabilidades calibradas por opción, facilita el registro de decisiones y la aplicación de umbrales de confianza antes de ejecutar una acción automática.
- Enrutamiento en pipelines de agentes: puede actuar como componente de selección de siguiente acción entre un conjunto discreto de herramientas o rutas predefinidas, siempre que las opciones se presenten en el formato esperado.
- Moderación o triaje de contenido: clasificar un texto de entrada en categorías predefinidas (por ejemplo, tipos de incidencia) con probabilidades para escalar los casos de mayor riesgo.
- Evaluación de alternativas en sistemas de recomendación simple: dado un estado y un conjunto de opciones discretas, seleccionar la más adecuada y exponer la distribución de probabilidad para análisis posteriores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye la etiqueta `eval-results`, pero no se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni de otros conjuntos.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: en torno a 1,8 GB solo para pesos (880,5 millones de parámetros), más memoria adicional para activaciones y caché; el tamaño del repositorio es de 1,8 GB.
- GPU recomendadas: no disponible de forma explícita; por tamaño, el modelo cabe en GPUs de consumo con al menos 4 GB de VRAM en bfloat16, aunque no se han publicado requisitos oficiales.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más de VRAM, si bien no hay confirmación del autor.
- Opciones de despliegue: transformers con `trust_remote_code=True` (único método documentado en la model card); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables de decisión tipada con arquitectura MoE de tamaño similar en la documentación proporcionada.

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Speed X 2.1 Mini | 880.507.392 | no disponible | Apache 2.0 | Hugging Face (transformers, código remoto) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar dicho código antes de usarlo en producción.
- El modelo está diseñado para elegir entre opciones predefinidas; no se documenta su comportamiento en generación de texto libre ni en tareas fuera de ese formato.
- No se proporcionan datos sobre sesgos, idiomas soportados ni calidad multilingüe.
- No se documenta la longitud de contexto, por lo que no se puede garantizar el manejo de estados o prompts largos.
- Riesgo de alucinación no evaluado en la información disponible; al devolver probabilidades, conviene aplicar umbrales de confianza en producción.
- Las probabilidades del ejemplo de la model card (0,56 / 0,29 / 0,15) corresponden a una ejecución concreta y no constituyen una garantía de calibración general.
- No se documentan restricciones adicionales de la licencia Apache 2.0 más allá de las estándar (atribución y aviso de cambios).

## Enlaces
- Hugging Face: https://huggingface.co/sKT-Ai-Labs/Speed-X-2.1-Mini
- Web del autor: https://sktailabs.in
- Speed Chat: https://chat.sktailabs.in
- Documentación de Speed Decider: https://docs.sktailabs.in/docs?doc=Speed+Decider
- Colección speed-2-decider: https://hf.co/collections/sKT-Ai-Labs/speed-2-decider
- Licencia Apache 2.0 del proyecto: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Ensemble/blob/main/LICENSE
