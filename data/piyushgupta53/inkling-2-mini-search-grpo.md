# piyushgupta53/inkling-2-mini-search-grpo

## Resumen

Inkling 2 Mini Search GRPO es un adaptador LoRA de rango 32 sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario piyushgupta53 y entrenado con aprendizaje por refuerzo (GRPO, variante Dr. GRPO) para especializarlo como agente de búsqueda sobre documentos de la SEC. El adaptador enseña al modelo a localizar fragmentos relevantes en un corpus de filings y a guardarlos antes de que se agote el contexto, una habilidad que el modelo base no ejercita de forma fiable.

El entrenamiento se realizó en Tinker con 24 actualizaciones de GRPO, 64 consultas por actualización y 8 rollouts por consulta (12.288 rollouts en total), usando como recompensa el F1 sobre los fragmentos guardados (F4 según la model card) y una penalización de -0,2 si no se guarda nada. Sobre 32 consultas retenidas (128 intentos), el F1 sube de 0,338 en el modelo sin entrenar a 0,522 tras 24 actualizaciones, con un intervalo bootstrap del 95 % de +0,10 a +0,28.

Es relevante ahora porque demuestra que el ajuste por refuerzo de un agente de búsqueda con LoRA rinde incluso cuando la capacidad de buscar del modelo base apenas cambia: el hallazgo clave es que la mejora proviene de guardar los fragmentos correctos antes de que el contexto se desborde, no de encontrar mejores resultados. El repositorio contiene únicamente el adaptador (1,5 GB), no los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base, no detallada en la informacion disponible) con adaptador LoRA de rango 32 |
| Parametros totales | No disponible (el adaptador LoRA representa 1,5 GB en el repo; los parametros del modelo base no se indican) |
| Parametros activos | No disponible |
| Longitud de contexto | 30.720 tokens durante el entrenamiento (limite por intento configurado en el harness) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Mini, un modelo de la familia Inkling 2 de Thinking Machines. La arquitectura subyacente (número de capas, atención, tamaño de embedding) no se detalla en la información disponible; lo que sí se especifica es que la adaptación es un LoRA de rango 32 cargado mediante PEFT, exportado tal cual desde Tinker.

El entrenamiento sigue el método de Jasper Lu para agentes de búsqueda con GRPO: por cada consulta se generan 8 rollouts y se calcula la ventaja como recompensa menos la media del grupo (Dr. GRPO), con tasa de aprendizaje 1e-4. La recompensa es F4 sobre los fragmentos guardados, o -0,2 si no se guarda ninguno. Cada intento tiene un límite de 40 turnos, 2.048 tokens nuevos por turno, 30.720 tokens de contexto y 30 fragmentos guardados. El dataset combina rollouts propios (piyushgupta53/inkling-2-mini-search-grpo-rollouts) y datos de entrenamiento de Harness-1 (pat-jj/harness-1-train-data). El agente busca en un corpus de fragmentos de filings de la SEC y debe guardar los que respaldan cada hecho de la consulta.

## Capacidades

- Generación de texto orientada a tareas de agente de búsqueda sobre corpus documentales (filings de la SEC).
- Ejecución de búsqueda multi-turno: hasta 40 turnos por intento, con 2.048 tokens nuevos por turno.
- Selección y almacenamiento de fragmentos relevantes (hasta 30 fragmentos guardados) antes del agotamiento del contexto.
- Razonamiento multi-paso dentro del bucle de búsqueda y gestión de presupuesto de contexto.
- Procesamiento de consultas con múltiples hechos (mejor rendimiento en consultas de 3 y 5 hechos).
- Soporte de tool calling / function calling: no disponible explícitamente en la información; el harness implementa las herramientas de búsqueda y guardado, pero no se documenta un protocolo estándar de function calling.
- Capacidades multilingües: solo inglés (tag `en`).
- Modo de razonamiento especial o etiquetas think: no mencionado en la model card.

## Casos de uso

- Extracción de hechos de informes financieros: el adaptador guía al modelo a buscar en un corpus de fragmentos de filings de la SEC y guardar los que sustentan cada afirmación de la consulta, lo que permite construir resúmenes verificables de riesgos, cifras o cambios corporativos.
- Auditoría y due diligence documental: con 30 fragmentos guardados por intento y un contexto de 30.720 tokens, el agente puede recopilar evidencia trazable de varias empresas para revisión humana.
- Búsqueda sobre corpus legales o regulatorios: dado que el método es agnóstico a la fuente, el adaptador puede servir de punto de partida para localizar y citar cláusulas en grandes volúmenes de documentos.
- Pipelines de generación aumentada por recuperación (RAG) con memoria explícita: el modelo aprende a persistir los fragmentos clave antes de que el contexto se sature, reduciendo la pérdida de evidencia en consultas largas.
- Investigación sobre aprendizaje por refuerzo de agentes: el repositorio incluye rollouts y resultados intermedios (actualización 8 y 24) que sirven para reproducir y estudiar el efecto del RL sobre el comportamiento de guardado.
- Prototipado de agentes de búsqueda en entornos de bajo presupuesto: al ser un LoRA de rango 32 sobre un modelo Mini, el coste de almacenamiento e inferencia es reducido frente a un modelo completo.
- Evaluación de consultas con múltiples hechos: en consultas de 3 hechos el F1 sube de 0,58 a 0,78 y en las de 5 hechos de 0,12 a 0,29, lo que lo hace útil para tareas de agregación de evidencia aunque con fiabilidad limitada en las más complejas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 32 consultas retenidas (128 intentos):

| Metrica | Sin entrenar | Actualizacion 8 | Actualizacion 24 |
|---|---|---|---|
| F1 | 0,338 | 0,351 | 0,522 |
| Intentos que guardan algun fragmento | 38 % | 41 % | 66 % |
| F1 en consultas de 3 hechos | 0,58 | 0,59 | 0,78 |
| F1 en consultas de 5 hechos | 0,12 | 0,14 | 0,29 |

Mejora de F1: +0,18 (rango bootstrap del 95 % sobre consultas: +0,10 a +0,28). La búsqueda en sí apenas cambia: los fragmentos correctos para el 74 % de los hechos aparecen en las búsquedas del modelo sin entrenar y en el 76 % tras el entrenamiento; la mejora proviene de guardarlos antes de que se agote el contexto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador LoRA ocupa 1,5 GB en disco y se suma a la memoria del modelo base thinkingmachines/Inkling-2-Mini, cuyo tamaño no se detalla.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño del modelo base.
- Opciones de despliegue: PEFT (biblioteca declarada). La model card advierte de que la carga con PEFT fuera de Tinker no se ha probado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Durante el entrenamiento, cada intento admite hasta 40 turnos de 2.048 tokens nuevos.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA de agentes de búsqueda entrenados con GRPO sobre modelos Mini).

## Limitaciones y advertencias

- Un tercio aproximado de los intentos sigue sin guardar ningún fragmento, lo que limita la cobertura en producción.
- Los resultados provienen de un único entrenamiento y de 32 consultas de test; el autor recomienda tratar las cifras como un primer resultado.
- Entrenado para un único harness de búsqueda y exclusivamente sobre filings de la SEC; no se ha probado en otras tareas de búsqueda.
- La carga con PEFT fuera de Tinker no ha sido validada.
- Solo inglés; no hay soporte multilingüe declarado.
- Riesgo de alucinación en las respuestas finales: el adaptador mejora el guardado de evidencia, no la veracidad de los hechos sintetizados; el F1 en consultas de 5 hechos sigue siendo bajo (0,29).
- Sesgos específicos del dominio financiero y de la composición del corpus de la SEC no evaluados.
- Licencia Apache 2.0: permite uso comercial con atribución y las condiciones estándar de la licencia; el modelo base y los datos de Harness-1 tienen sus propias licencias (Apache 2.0) y el código del harness es MIT.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/piyushgupta53/inkling-2-mini-search-grpo
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de rollouts y tests: https://huggingface.co/datasets/piyushgupta53/inkling-2-mini-search-grpo-rollouts
- Dataset de entrenamiento Harness-1: https://huggingface.co/datasets/pat-jj/harness-1-train-data
- Blog del método (Jasper Lu): https://jasperlu.com/blog/training-search-agents-grpo/
- Código del harness de búsqueda (MIT): https://github.com/jasper-lu/sec-search-rl
- Paper de Harness-1: https://arxiv.org/abs/2606.02373
