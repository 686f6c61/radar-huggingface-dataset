# philavery-b/poca-SoccerTwos

## Resumen

poca-SoccerTwos es un agente de aprendizaje por refuerzo entrenado con el algoritmo POCA (Policy Optimization with Clipped Advantages) sobre el entorno SoccerTwos de Unity ML-Agents. Lo publica el usuario philavery-b en Hugging Face y su propósito es jugar partidos de fútbol 2 contra 2 dentro de dicho entorno, coordinando dos agentes por equipo en un escenario competitivo multagente.

El modelo no es un modelo de lenguaje ni un transformer generativo: es una política neuronal exportada en formato ONNX para su uso con la librería ml-agents. El repositorio ocupa 0,2 GB y contiene los pesos y artefactos de entrenamiento (incluida información de TensorBoard), lo que sugiere que se trata de un checkpoint de un experimento de entrenamiento más que de un modelo de producción pulido.

Su relevancia es limitada y muy específica: sirve como ejemplo reproducible de entrenamiento multiagente con ML-Agents y como punto de partida para quienes investigan algoritmos de refuerzo cooperativo-competitivo en entornos de Unity. No hay información pública sobre el número de parámetros, la longitud de contexto (concepto no aplicable) ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para aprendizaje por refuerzo (ML-Agents, algoritmo POCA); topología exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (agente de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX (y presumiblemente .nn de ML-Agents) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | ONNX (ml-agents); posible .nn asociado |

## Arquitectura y entrenamiento

El agente se entrena con el algoritmo POCA, una variante de policy gradient con ventajas recortadas implementada en Unity ML-Agents, orientada a entornos multagente donde conviven cooperación y competición. El entorno SoccerTwos enfrenta a dos equipos de dos agentes cada uno en un campo de fútbol simplificado, con observaciones vectoriales y recompensas por gol y por posesión del balón.

No se dispone de información sobre el número de pasos de entrenamiento, la composición de las observaciones, hiperparámetros (learning rate, tamaño de batch, clipping), ni sobre si se aplicaron técnicas adicionales como self-play, curricula o recompensas intrínsecas. El repositorio incluye artefactos de TensorBoard, lo que permitiría inspeccionar curvas de entrenamiento, pero los valores concretos no están documentados en la model card.

## Capacidades

- Control de un agente jugador de fútbol 2v2 dentro del entorno SoccerTwos de Unity ML-Agents.
- Toma de decisiones en tiempo real a partir de observaciones vectoriales del entorno (posición de balón, compañeros y rivales).
- Comportamiento multiagente cooperativo con el compañero de equipo y competitivo frente al equipo rival.
- Inferencia mediante ONNX, ejecutable dentro del runtime de ML-Agents o en Unity con Barracuda/ONNX Runtime.
- No soporta tool calling, function calling, razonamiento multi-paso en lenguaje natural, visión, audio ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Investigación en aprendizaje por refuerzo multiagente: usar el checkpoint como línea base para comparar POCA con PPO, SAC u otros algoritmos en SoccerTwos, midiendo tasa de victoria y recompensa media por episodio.
- Reproducción de experimentos: reanudar el entrenamiento con `mlagents-learn <config>.yaml --run-id=<id> --resume` para extender el entrenamiento y estudiar la evolución de la política.
- Demostración educativa: visualizar al agente jugando directamente en el navegador a través de la integración de Hugging Face con Unity, útil en cursos de deep RL.
- Evaluación de robustez: enfrentar la política contra agentes entrenados con otros algoritmos o contra versiones self-play para medir generalización frente a oponentes no vistos.
- Generación de datos de comportamiento: recolectar trayectorias del agente para entrenar modelos de imitación o para análisis de estrategias emergentes (posicionamiento, presión, pases).
- Prototipado de entornos: integrar el agente como oponente o compañero scripted en variantes modificadas de SoccerTwos para testear nuevos diseños de recompensa o de observaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repositorio completo ocupa 0,2 GB y la política es una red pequeña típica de ML-Agents, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: no se requiere GPU dedicada para inferencia; una GTX 1650, RTX 3050 o superior es más que suficiente. Para reentrenamiento se recomienda RTX 3060/4070 o superior, o una A100/H100 si se paralelizan muchos entornos.
- Cabe en GPU consumer: sí, en prácticamente cualquier modelo con soporte CUDA; también puede ejecutarse en CPU con latencia aceptable para un solo agente.
- Opciones de despliegue: Unity con Barracuda/ONNX Runtime, `mlagents-learn` para reentrenamiento, y el visor web de Hugging Face Unity para reproducción en navegador. No aplica vLLM, llama.cpp ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del número de entornos paralelos en el entrenamiento.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| philavery-b/poca-SoccerTwos | SoccerTwos | POCA | ONNX | no disponible | Hugging Face |
| Agentes oficiales de Unity ML-Agents (p. ej. los publicados en huggingface.co/unity) | SoccerTwos y otros | PPO habitualmente | .nn / ONNX | generalmente permisiva, consultar cada repo | Hugging Face |
| Checkpoints comunitarios de SoccerTwos con PPO | SoccerTwos | PPO | .nn / ONNX | variable | Hugging Face |

La comparación cuantitativa de rendimiento (tasa de victoria, recompensa media) no está disponible porque el autor no publica métricas ni curvas de evaluación.

## Limitaciones y advertencias

- No hay información sobre la licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier uso en producción.
- El autor no documenta hiperparámetros, número de pasos ni métricas de evaluación, por lo que no es posible verificar la calidad del entrenamiento.
- El modelo está especializado exclusivamente en SoccerTwos; no generaliza a otros entornos ni tareas.
- No es un modelo de lenguaje: no procesa texto, no responde a prompts y no tiene capacidades de razonamiento simbólico.
- Riesgo de sobreajuste a las dinámicas concretas del entorno de entrenamiento y a los oponentes vistos durante el mismo.
- Sin datos sobre sesgos, alucinación o comportamiento fuera de distribución; en RL multagente, la política puede explotar fallos del entorno (reward hacking) si se reutiliza en variantes modificadas.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philavery-b/poca-SoccerTwos
- Repositorio de Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Documentación de ML-Agents Toolkit: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Tutorial corto de deep RL con ML-Agents: https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Organización de Unity en Hugging Face (visor de agentes): https://huggingface.co/unity
