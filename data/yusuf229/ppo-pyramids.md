# yusuf229/ppo-Pyramids

## Resumen

`yusuf229/ppo-Pyramids` no es un modelo de lenguaje, sino un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno Pyramids de Unity ML-Agents. Lo publica el usuario yusuf229 en Hugging Face y su propósito es resolver la tarea de control del citado entorno: un agente que aprende a navegar y actuar dentro de una escena 3D de Unity siguiendo la recompensa definida por el entorno.

El artefacto distribuido es un fichero de pesos de política exportado en formato `.nn` (formato nativo de ML-Agents) y/o `.onnx`, pensado para cargarse directamente en el runtime de ML-Agents o en el visor web de Hugging Face para ver al agente jugar en el navegador. No contiene un transformer, no tiene parámetros de lenguaje, no procesa texto y no dispone de ventana de contexto en el sentido habitual.

Su relevancia es acotada: sirve como ejemplo reproducible de entrenamiento con ML-Agents y como demostración de despliegue de agentes RL en el Hub. No es un modelo apto para generación de texto, código ni tareas de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor para RL (PPO) sobre Unity ML-Agents; topología concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (los artefactos ML-Agents no se cuantizan habitualmente) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | `.nn` (ML-Agents) y/o `.onnx` según la model card; tamaño del repo 0.0 GB |

## Arquitectura y entrenamiento

El agente se entrena con PPO, un algoritmo de gradiente de política con recorte de la ratio de probabilidad para limitar la magnitud de las actualizaciones. En ML-Agents, la política suele implementarse como una red perceptrón multicapa (o una red con codificador visual si el entorno usa observaciones por cámara) que produce la distribución de acciones y una estimación de valor. La model card no detalla el número de capas, unidades, tipo de observaciones (vectoriales o visuales) ni hiperparámetros de entrenamiento.

Tampoco se especifican el número de pasos de entrenamiento, la configuración del fichero YAML, la composición de recompensas ni si se aplicaron técnicas auxiliares como curiosidad intrínseca, recompensas por escasez o entrenamiento con imitación. La model card únicamente indica cómo reanudar el entrenamiento con `mlagents-learn <config>.yaml --run-id=<run_id> --resume` y cómo visualizar al agente en el visor de Hugging Face seleccionando el fichero `.nn`/`.onnx`.

## Capacidades

- Control de política en el entorno Pyramids de Unity ML-Agents: selecciona acciones discretas o continuas según la definición del entorno.
- Inferencia en el runtime de ML-Agents (Unity) y exportación a ONNX para ejecución fuera de Unity.
- Visualización interactiva en el navegador mediante el visor de Hugging Face (`Watch the agent play`).
- Reanudación del entrenamiento desde el checkpoint publicado.
- No soporta tool calling, function calling, agentes multi-paso en el sentido de LLM, ni capacidades multilingües.
- No dispone de modo de razonamiento extendido, visión general ni audio más allá de las observaciones que defina el entorno de Unity.

## Casos de uso

- Reproducción de experimentos de RL: cargar el checkpoint con `mlagents-learn --resume` para continuar el entrenamiento desde el estado publicado y comparar curvas en TensorBoard.
- Docencia y tutoriales de ML-Agents: usar el agente como ejemplo práctico en cursos sobre PPO y entornos Unity, siguiendo los tutoriales oficiales enlazados en la model card.
- Demostración en navegador: publicar el `.onnx` en el visor de Hugging Face para que cualquier persona vea al agente jugar sin instalar Unity.
- Integración en pipelines de evaluación: exportar a ONNX y ejecutar la política con ONNX Runtime en un script Python para medir recompensa media por episodio.
- Punto de partida para fine-tuning: reanudar el entrenamiento con distintas semillas o hiperparámetros para estudiar la varianza de PPO en este entorno.
- Benchmark interno de ML-Agents: comparar el rendimiento de este checkpoint con otros agentes publicados en el Hub para el mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye recompensa media, tasa de éxito ni curvas de TensorBoard.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de una política de RL de tamaño reducido, es previsible que quepa en cualquier GPU consumer, pero no hay datos confirmados.
- GPU recomendadas: no disponible. Para entrenamiento con ML-Agents se suele usar GPU de gama media (RTX 3060 o superior) o CPU, pero no se especifica en la información proporcionada.
- Compatibilidad con GPU consumer: probable, sin confirmación oficial.
- Opciones de despliegue: runtime de ML-Agents dentro de Unity, ONNX Runtime para el `.onnx`, y el visor web de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|
| yusuf229/ppo-Pyramids | PPO (ML-Agents) | Pyramids | no disponible | Hugging Face |
| Otros agentes PPO de ML-Agents en el Hub | PPO (ML-Agents) | Variable (Pyramids, Walker, Huggy, etc.) | variable | Hugging Face (organización unity) |
| Agentes SAC / DQN de ML-Agents | Off-policy | Variable | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos agentes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas conversacionales.
- La licencia no está declarada, por lo que el uso comercial queda sin autorización explícita.
- No se especifican los idiomas soportados porque el modelo no procesa lenguaje.
- El rendimiento del agente está acoplado al entorno Pyramids concreto y a la configuración de observaciones y recompensas usada en el entrenamiento; no es transferible sin reentrenamiento.
- No hay métricas publicadas de recompensa media ni de robustez, lo que impide evaluar su calidad objetivamente.
- El tamaño del repo es 0.0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que el artefacto es muy pequeño; conviene verificar la integridad antes de usarlo.
- Al ser un checkpoint de RL, puede presentar comportamientos degenerados fuera de la distribución de estados vista durante el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/yusuf229/ppo-Pyramids
- Documentación de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Repositorio ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Tutorial corto (Huggy the Dog): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Visor de agentes de Unity en Hugging Face: https://huggingface.co/unity
