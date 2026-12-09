# tatianamorenope/ppo-Pyramids

## Resumen

`tatianamorenope/ppo-Pyramids` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) para resolver el entorno Pyramids de Unity ML-Agents. Lo publica el usuario tatianamorenope en Hugging Face y su propósito es exclusivamente demostrativo: permite cargar el agente entrenado y visualizarlo jugando en el navegador mediante la integración de Hugging Face con Unity. No es un modelo de lenguaje ni un sistema multimodal; es una política neuronal serializada en formato ONNX que mapea observaciones del entorno a acciones.

El repositorio tiene un tamaño de 0.0 GB (prácticamente vacío o con pesos de muy pocos kilobytes), lo que es coherente con un agente pequeño de ML-Agents para un entorno de control sencillo. La model card no aporta información sobre arquitectura de red, hiperparámetros, número de pasos de entrenamiento ni recompensa alcanzada, por lo que la mayoría de especificaciones técnicas deben marcarse como no disponibles.

Su relevancia es limitada fuera del ámbito educativo: sirve como ejemplo reproducible de un pipeline completo de ML-Agents (entrenamiento con `mlagents-learn`, exportación a ONNX y publicación en el Hub) y como material de apoyo para los tutoriales de deep reinforcement learning de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor de ML-Agents (detalles no disponibles); política serializada en ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`.onnx`) y posiblemente `.nn` de ML-Agents; safetensors no disponible |

## Arquitectura y entrenamiento

El agente se entrena con PPO, el algoritmo de gradiente de política con recorte de la ratio de probabilidad que ML-Agents usa por defecto para entornos de observación vectorial y acciones discretas o continuas. La política y la red de valor suelen ser perceptrones multicapa configurados en el fichero YAML de entrenamiento, pero la model card no incluye ni el YAML, ni el número de capas, ni las unidades por capa, ni el número de pasos totales, ni la recompensa media acumulada. Tampoco se documenta la composición del dataset, ya que en RL no hay dataset en el sentido supervisado: los datos provienen de la interacción del agente con el entorno Pyramids.

La única información técnica fiable es la derivada de los tags y del flujo de trabajo estándar: entrenamiento con la librería `ml-agents`, registro con TensorBoard, exportación a ONNX y publicación en el Hub. No consta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, RLHF o DPO no aplican a este tipo de modelo).

## Capacidades

- Control de un agente en el entorno Pyramids de Unity ML-Agents mediante política PPO entrenada.
- Ejecución en el navegador a través del visor de agentes de Hugging Face (selección del fichero `.onnx` y botón de reproducción).
- Reanudación del entrenamiento con `mlagents-learn <config>.yaml --run-id=<run_id> --resume`.
- Exportación e integración en proyectos Unity que usen el paquete ML-Agents.
- Registro de métricas de entrenamiento con TensorBoard (según los tags del repositorio).
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Docencia de reinforcement learning: usar el agente como ejemplo funcional de un pipeline PPO completo en ML-Agents, desde el entrenamiento hasta la visualización en el navegador.
- Reproducción de experimentos: reanudar el entrenamiento con el comando de `--resume` para comparar curvas de recompensa frente a configuraciones propias.
- Integración en Unity: importar el `.onnx` en un proyecto Unity con ML-Agents para tener un agente preentrenado en el entorno Pyramids como baseline.
- Pruebas de infraestructura de despliegue: validar el visor web de Hugging Face y el flujo de publicación de agentes ML-Agents en el Hub.
- Material para tutoriales: acompañar los cuadernos y lecciones del curso de deep RL de Hugging Face que cubren ML-Agents.
- Comparación de algoritmos: servir como referencia PPO frente a otros agentes (SAC, POCA) entrenados en el mismo entorno, si se dispone de ellos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye recompensa media, tasa de éxito, número de pasos hasta convergencia ni comparaciones con otros agentes.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; al tratarse de una política pequeña en ONNX, cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada para inferencia; para reentrenamiento, una GPU consumer (GTX 1660, RTX 3060 o superior) es suficiente para el entorno Pyramids.
- Cabe en GPU consumer: sí, en cualquier modelo con soporte ONNX Runtime o Unity Barracuda.
- Opciones de despliegue: Unity ML-Agents (Barracuda/Inference Engine), ONNX Runtime, visor web de Hugging Face para agentes Unity.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tatianamorenope/ppo-Pyramids | Pyramids (ML-Agents) | PPO | no disponible | no disponible | Hugging Face |
| Agentes oficiales de unity/ML-Agents en el Hub | Varios entornos ML-Agents | PPO, SAC, etc. | variables | según el repo de Unity | Hugging Face (org. unity) |
| Agentes de la comunidad para Pyramids | Pyramids | PPO/SAC | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- No hay información sobre sesgos, pero al ser un agente de RL en un entorno sintético, los sesgos relevantes serían los del propio entorno de entrenamiento (distribución de recompensas, configuraciones iniciales).
- Riesgo de sobreajuste al entorno Pyramids concreto: la política no generaliza a otros entornos ni a variaciones del juego sin reentrenamiento.
- La model card no documenta hiperparámetros ni recompensa alcanzada, lo que dificulta evaluar la calidad del agente.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.
- No es un modelo de lenguaje: no debe usarse para generación de texto, código ni tareas de NLP.
- El visor web de Hugging Face solo funciona si el fichero `.onnx` está correctamente exportado y el entorno es compatible con el visor de Unity.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tatianamorenope/ppo-Pyramids
- Documentación de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Repositorio ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Tutorial corto (Huggy the Dog): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Organización Unity en Hugging Face: https://huggingface.co/unity
