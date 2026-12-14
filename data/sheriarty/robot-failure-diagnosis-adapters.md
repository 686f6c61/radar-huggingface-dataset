# sheriarty/robot-failure-diagnosis-adapters

## Resumen

Los adaptadores `robot-failure-diagnosis-adapters` son un conjunto de adaptadores LoRA entrenados mediante aprendizaje por refuerzo (GRPO offline) sobre el modelo SFT `sheriarty/inkling2-mini-robot-failure-diagnosis-sft`, del mismo autor. El repositorio contiene cinco rondas de entrenamiento (rl_round1 a rl_round5), cada una como adaptador independiente que se aplica sobre el modelo SFT; no deben apilarse entre sí. La ronda enviada a evaluación es rl_round5.

El modelo está especializado en el diagnóstico de fallos en robots: dado un episodio de operación, el sistema debe identificar y describir el fallo ocurrido. Se desarrolló para la competición White Circle Halo y se entrenó con la herramienta Halo. El tamaño del repositorio es de 0,2 GB, coherente con pesos LoRA de baja dimensión y no con un modelo completo.

La relevancia de esta ficha es acotada: se trata de un artefacto de competición con cero descargas, sin model card detallada, sin especificaciones de arquitectura y sin benchmarks publicados más allá de la mención del conjunto de evaluación ViFailback-Bench. Es útil como referencia de un flujo de trabajo RL sobre un SFT especializado en robótica, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre el modelo base `sheriarty/inkling2-mini-robot-failure-diagnosis-sft`; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (el repositorio pesa 0,2 GB y contiene adaptadores, no pesos completos) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que se trata de adaptadores LoRA obtenidos en cinco rondas de GRPO offline (optimización de política con gradientes relativos a nivel de grupo, sin interacción en línea durante el entrenamiento). Cada adaptador se aplica de forma independiente sobre el modelo SFT base y las rondas no deben combinarse. No se especifican el rango, el alpha, los módulos objetivo ni los hiperparámetros del entrenamiento.

En cuanto a los datos, el autor indica que el entrenamiento usó el split de entrenamiento de ViFailback junto con datos de Guardian, mientras que la evaluación se realizó sobre 500 episodios del split de benchmark separado de ViFailback (ViFailback-Bench). No se detalla la composición del dataset, el número de tokens ni si hubo etapas adicionales de preferencia o verificación más allá del propio GRPO.

## Capacidades

- Diagnóstico de fallos en robots: identificación y descripción de fallos a partir de episodios de operación, que es la tarea para la que se entrenó el adaptador.
- Razonamiento guiado por recompensa: el entrenamiento GRPO busca mejorar la calidad de las respuestas de diagnóstico respecto al modelo SFT.
- Aplicación modular: cada adaptador de ronda puede cargarse por separado sobre el modelo SFT para comparar el efecto de cada iteración.
- Capacidades del modelo base (generación de texto, tool calling, multilingüismo, etc.): no disponibles en la información proporcionada.

## Casos de uso

- Evaluación comparativa de rondas de RL: cargar rl_round1 a rl_round5 sobre el mismo modelo SFT y medir la evolución del diagnóstico en ViFailback-Bench para validar la estrategia de entrenamiento.
- Diagnóstico de fallos en flotas de robots industriales: integrar el adaptador en un pipeline que reciba registros de telemetría y episodios de operación y devuelva una descripción del fallo para priorizar el mantenimiento.
- Asistencia a operadores de robots: generar explicaciones del fallo en lenguaje natural a partir de un episodio concreto, como apoyo a la toma de decisiones en planta.
- Investigación en RL para robótica: reutilizar los adaptadores como punto de partida o como línea base en experimentos de GRPO aplicados a dominios de diagnóstico.
- Análisis post-mortem automatizado: procesar lotes de episodios fallidos y clasificar los tipos de fallo para alimentar informes de fiabilidad.
- Reproducción de experimentos de competición: replicar el flujo White Circle Halo con Halo y ViFailback para comparar metodologías de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo menciona que la evaluación se realizó sobre 500 episodios de ViFailback-Bench, sin cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador por sí solo; depende del modelo base `inkling2-mini-robot-failure-diagnosis-sft`, cuyas especificaciones no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamaño del modelo base.
- Opciones de despliegue: los adaptadores LoRA en safetensors pueden cargarse con las bibliotecas habituales (PEFT, Transformers) y servirse con vLLM o TGI si el modelo base es compatible; no confirmado en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robot-failure-diagnosis-adapters (rl_round5) | no disponible (adaptador LoRA) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| inkling2-mini-robot-failure-diagnosis-sft (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de diagnóstico de fallos en robótica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Artefacto de competición: el autor lo publica como envío para White Circle Halo, sin documentación de uso en producción ni garantías de robustez fuera del dominio de ViFailback.
- Adaptadores no apilables: cada ronda debe aplicarse por separado sobre el modelo SFT; combinarlas no está soportado y puede degradar el comportamiento.
- Dependencia del modelo base: el rendimiento y los requisitos de hardware quedan determinados por `inkling2-mini-robot-failure-diagnosis-sft`, cuyas especificaciones no están documentadas en la información disponible.
- Sesgos: no disponibles; no se documentan sesgos conocidos.
- Riesgo de alucinación: no cuantificado; en tareas de diagnóstico, una descripción de fallo incorrecta puede llevar a acciones de mantenimiento erróneas.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base antes de desplegar.
- Sin métricas publicadas: no hay evidencia numérica de mejora respecto al SFT ni de rendimiento absoluto en ViFailback-Bench.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sheriarty/robot-failure-diagnosis-adapters
- Modelo base: https://huggingface.co/sheriarty/inkling2-mini-robot-failure-diagnosis-sft
- Competición White Circle Halo: no disponible
- Herramienta Halo: no disponible
- Dataset ViFailback / ViFailback-Bench: no disponible
- Paper o blog del autor: no disponible
