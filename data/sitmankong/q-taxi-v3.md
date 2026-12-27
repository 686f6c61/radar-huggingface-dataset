# sitmankong/q-Taxi-v3

## Resumen
q-Taxi-v3 es un agente de aprendizaje por refuerzo tabular basado en Q-learning, desarrollado por el usuario sitmankong, entrenado sobre el entorno Taxi-v3 de Gymnasium. No se trata de un modelo de lenguaje ni de una red neuronal profunda: la "política" aprendida es una tabla Q tabular que asigna valores a pares estado-acción en un espacio de estados discreto y finito. El objetivo del entorno es que el taxi recoja a un pasajero y lo deje en la parada de destino con el menor coste de pasos posible, recibiendo recompensa de 20 por entrega y -1 por paso.

El modelo se entrenó durante 25.000 episodios (370.268 pasos) con Gymnasium 0.29.1 y semilla de entrenamiento 42, siguiendo la unidad 2 del curso de Deep Reinforcement Learning de Hugging Face. Es relevante como referencia didáctica de un agente que resuelve de forma fiable y reproducible una tarea de control discreta, con una política evaluada de forma greedy que entrega el 100% de los pasajeros en los 100 episodios de evaluación del curso.

Debido a su naturaleza tabular, el artefacto no incluye parámetros neuronales, contexto, tokenizador ni capacidades lingüísticas; las filas de especificaciones correspondientes al formato de un modelo generativo se indican como no disponibles o no aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla Q estado-acción, sin red neuronal) |
| Parametros totales | no disponible (tabla Q tabular; no se declara el número de entradas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entorno discreto Taxi-v3 de 500 estados y 6 acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoint en `q-learning.pkl` según la model card, formato del curso) |

## Arquitectura y entrenamiento
Se implementa un agente tabular de Q-learning, una técnica de diferencias temporales que actualiza de forma iterativa los valores Q mediante la regla de Bellman y una política epsilon-greedy durante la recolección de experiencia. El entrenamiento se realizó durante 25.000 episodios, equivalentes a 370.268 pasos, usando Gymnasium 0.29.1 y una semilla fija de 42. No se emplean redes neuronales, optimizadores de gradiente, decisiones de arquitectura tipo transformer, mezclas de expertos ni datos de texto; el único "conjunto de datos" es la interacción generada por el propio entorno.

La model card documenta además la protocolología de evaluación: tanto la tabla Q entrenada como una tabla Q inicializada a cero se evaluaron de forma greedy sobre las mismas 100 semillas de evaluación del curso, con un límite de 99 pasos por episodio. En la tabla todo en cero, el desempate mediante la primera acción del curso selecciona siempre "sur", lo que ofrece una línea base reproducible. No se documentan afinamiento con RLHF ni DPO, ni innovaciones como atención lineal o decodificación especulativa, que no aplican a este tipo de agente.

## Capacidades
- Control de política en el entorno discreto Taxi-v3: dado un estado, selecciona la acción greedy según la tabla Q aprendida.
- Recogida y entrega de pasajeros con éxito en los 100 episodios de evaluación del curso (100/100 entregas).
- Evaluación greedy determinista y reproducible con semillas fijas.
- No es un modelo de generación de texto, código o matemáticas; no tiene tokenizador, contexto lingüístico ni capacidades multilingües.
- No soporta tool calling ni function calling.
- No soporta agentes conversacionales ni razonamiento multi-paso en lenguaje natural; su "razonamiento" se limita a la selección de acciones sobre el espacio de estados de Taxi-v3.
- No dispone de modo de razonamiento explícito ni capacidades de visión o audio.

## Casos de uso
- Docencia de refuerzo por diferencias temporales: sirve como referencia ejecutable para explicar Q-learning tabular con una métrica de éxito clara (100/100 entregas) y línea base reproducida con tabla Q a cero.
- Validación de instalaciones de Gymnasium: permite comprobar de extremo a extremo la carga del entorno Taxi-v3, la semilla fija y la reproducción de métricas de evaluación.
- Reproducción de resultados del curso de Deep RL de Hugging Face: el checkpoint y las métricas permiten comparar implementaciones alternativas frente a los 7,52 de retorno medio declarados.
- Estudio de política greedy en espacios discretos: útil para analizar el efecto de sesgos de desempate, tal como se documenta con la tabla todo en cero y la acción "sur".
- Desarrollo de scripts de evaluación offline: el agente puede cargarse para generar replays y métricas (la model card referencia `replay.mp4` y `results.json`) en tareas de auditoría.
- Pruebas de estrés de límites de episodio: con un límite de 99 pasos, permite analizar el impacto del horizonte de truncamiento sobre el retorno medio y su desviación.
- Integración como componente de juguete en pipelines de investigación sobre métodos RL tabulares frente a enfoques con aproximadores de función.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (no verificados) sobre el entorno Taxi-v3 son:

| Política | Retorno medio | Desviación estándar | Entregas |
|---|---:|---:|---:|
| Tabla Q todo en cero | -99,00 | 0,00 | 0/100 |
| Tabla Q entrenada (q-Taxi-v3) | 7,52 | 2,77 | 100/100 |

Puntuación local del curso (retorno medio menos desviación estándar): 4,75. En la semilla de evaluación 16, el retorno pasó de -99 a 6, con entrega en 15 pasos. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica en sentido estricto; la tabla Q tabular de Taxi-v3 cabe holgadamente en memoria RAM y no requiere GPU.
- GPU recomendadas: no aplica; cualquier CPU es suficiente para cargar el checkpoint y ejecutar la política.
- Cabe en GPU de consumo: sí, pero no es necesario; el entrenamiento sigue siendo ligero en CPU.
- Opciones de despliegue: carga directa del checkpoint `q-learning.pkl` en scripts Python con Gymnasium 0.29.1; no aplican vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos neuronales.
- Latencia y throughput: no disponibles de forma explícita; con un entorno de 500 estados y 6 acciones por paso, la inferencia por paso es prácticamente instantánea en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Retorno medio | Entregas | Licencia |
|---|---|---:|---:|---:|---|
| q-Taxi-v3 | Q-learning tabular | Taxi-v3 | 7,52 ± 2,77 | 100/100 | no disponible |
| Tabla Q todo en cero (línea base) | Política trivial | Taxi-v3 | -99,00 ± 0,00 | 0/100 | no aplica |

No se dispone de otras alternativas comparables documentadas en la información proporcionada.

## Limitaciones y advertencias
- El modelo no es un LLM ni un agente conversacional; no debe evaluarse ni desplegarse como tal.
- La licencia no está disponible, por lo que no puede confirmarse su uso comercial.
- Los resultados declarados en la model card no están verificados (`verified: false`); conviene reproducirlos con la semilla 42 y las 100 semillas de evaluación del curso.
- La política es greedy y determinista; el retorno en semillas individuales puede variar (desviación de ±2,77 sobre 100 episodios).
- El límite de 99 pasos por episodio y el desempate por primera acción condicionan las métricas; una tabla Q en cero colapsa a la acción "sur", tal como señala el autor.
- La conversión de la métrica local del curso (4,75) no debe confundirse con el retorno medio bruto (7,52).
- Existen sesgos conocidos? no disponibles.
- Riesgo de alucinación: no aplica (no genera texto); riesgo de política deficiente fuera de la distribución de entrenamiento del entorno, no disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sitmankong/q-Taxi-v3
- Curso de Deep RL (unidad 2): https://huggingface.co/learn/deep-rl-course/unit2/hands-on
- Replay de entrenamiento (referenciado en la model card): replay.mp4
- Métricas de evaluación (referenciado en la model card): results.json
