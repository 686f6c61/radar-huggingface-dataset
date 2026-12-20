# ThisDevIsHuman/ppo-Huggy

## Resumen

`ThisDevIsHuman/ppo-Huggy` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) dentro del entorno Huggy de Unity ML-Agents. No es un modelo de lenguaje: se trata de una política neuronal que controla a un personaje (un perro llamado Huggy) para resolver una tarea de manipulación de objetos, concretamente recoger un palo y llevarlo a su destino. Lo publica el usuario ThisDevIsHuman en Hugging Face usando la librería `ml-agents`, con un repositorio de 0,2 GB que contiene los pesos exportados en formato ONNX junto con los ficheros de configuración y registro de entrenamiento.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de un pipeline completo de RL con ML-Agents (entrenamiento, exportación a ONNX y despliegue en el navegador mediante el visor de Unity en Hugging Face). Es útil para desarrolladores que quieran inspeccionar una política PPO ya entrenada, reanudar el entrenamiento o integrar el agente en una build de Unity. No aporta capacidades de generación de texto, visión ni razonamiento simbólico, y no debe evaluarse con los criterios habituales de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de aprendizaje por refuerzo (PPO) para ML-Agents; arquitectura interna de capas no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; el agente observa el estado del entorno en cada paso) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX; no se documenta cuantizacion) |
| Idiomas soportados | no aplica (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`.onnx`) y formato nativo de ML-Agents (`.nn`); el repositorio ocupa 0,2 GB |

## Arquitectura y entrenamiento

El agente se entrena con el algoritmo PPO implementado en Unity ML-Agents, un método de gradiente de política con recorte de la ratio de probabilidad (clipping) que estabiliza las actualizaciones. La política consume las observaciones vectoriales y visuales que expone el entorno Huggy (posición y velocidad del agente, del palo y del objetivo, además de posibles observaciones por raycast) y produce acciones continuas de movimiento y de interacción. El entrenamiento se realiza en simulación física dentro del motor Unity, con múltiples instancias del entorno ejecutándose en paralelo para recolectar experiencias.

No se documenta en la información disponible el número de pasos de entrenamiento, el tamaño de la red (capas y unidades), la composición de las observaciones ni si se aplicaron técnicas auxiliares como recompensas conformadas, currículo o imitación. El repositorio incluye ficheros de TensorBoard, lo que permite inspeccionar las curvas de recompensa acumulada y de pérdida si se dispone de los eventos de entrenamiento, pero esos valores no se publican en la model card. Tampoco se indica si el modelo se entrenó con la configuración por defecto de ML-Agents o con hiperparámetros personalizados.

## Capacidades

- Control de un agente físico en el entorno Huggy de Unity ML-Agents: locomoción, orientación hacia el palo y transporte del objeto.
- Toma de decisiones secuenciales a partir de observaciones del entorno, con política estocástica o determinista según el modo de inferencia.
- Exportación a ONNX para ejecución fuera del entrenador, lo que permite integrar la política en builds de Unity o en otros runtimes compatibles con ONNX.
- Reanudación del entrenamiento mediante `mlagents-learn` con la opción `--resume`, lo que facilita el ajuste fino sobre el checkpoint publicado.
- Visualización del agente jugando directamente en el navegador a través del visor de modelos de Unity en Hugging Face.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes multi-paso ni capacidades multilingües.

## Casos de uso

- Docencia y aprendizaje de RL: el agente sirve como ejemplo funcional de un pipeline PPO completo en ML-Agents, desde el entrenamiento hasta la publicación en el Hub y la reproducción en el navegador, lo que permite a estudiantes comparar curvas de TensorBoard con el comportamiento final.
- Reanudación y ajuste fino: un desarrollador puede cargar el checkpoint con `mlagents-learn <config>.yaml --run-id=<id> --resume` para continuar el entrenamiento con más pasos, cambiar la recompensa o probar hiperparámetros distintos y comparar frente a la política publicada.
- Integración en builds de Unity: al estar exportado en ONNX, la política puede embeberse en un proyecto de Unity para que un personaje controlado por IA resuelva tareas de recogida de objetos en demos interactivas o prototipos de juego.
- Evaluación de entornos de simulación: el agente actúa como línea base para medir si un cambio en la física, en las observaciones o en la función de recompensa del entorno Huggy degrada o mejora el rendimiento de una política ya entrenada.
- Investigación sobre generalización en RL: permite estudiar hasta qué punto una política entrenada en un entorno concreto transfiere a variaciones del mismo (posiciones iniciales distintas, masas del objeto, fricción) sin reentrenar.
- Benchmarking de herramientas de RL: útil para validar que una instalación de ML-Agents, ONNX Runtime o el visor web de Unity funciona correctamente de extremo a extremo antes de abordar proyectos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye recompensa media por episodio, tasa de éxito en la tarea de recogida del palo ni comparación con otras políticas entrenadas en el mismo entorno. Los ficheros de TensorBoard del repositorio podrían contener esas métricas, pero sus valores no se han hecho públicos en la documentación.

## Requisitos de hardware

- Inferencia en el navegador: el visor de Unity en Hugging Face ejecuta el modelo ONNX en el cliente, por lo que basta un navegador con WebGL y una GPU integrada o dedicada; el coste computacional de una política ML-Agents pequeña es bajo.
- Inferencia en Unity: cualquier GPU capaz de ejecutar una build de Unity en tiempo real (GTX 1050 o superior, o GPU integrada reciente) es suficiente; la política añade una carga mínima frente al renderizado.
- Entrenamiento: ML-Agents escala con el número de instancias del entorno en paralelo y con la CPU; se recomienda una GPU dedicada (RTX 3060 o superior) y al menos 8 núcleos de CPU para acelerar la recolección de experiencias, aunque el entrenamiento también es viable solo con CPU en entornos pequeños.
- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (0,2 GB, que incluye pesos y artefactos auxiliares) los pesos de la política ocupan previsiblemente pocos megabytes.
- Opciones de despliegue: visor web de Unity en Hugging Face, build de Unity con Barracuda/Sentis y ONNX, o cualquier runtime compatible con ONNX (ONNX Runtime). No aplica vLLM, llama.cpp, Ollama ni TGI, que son servidores para modelos de lenguaje.
- Latencia y throughput: no disponibles; en inferencia interactiva dentro de Unity la política se ejecuta en el bucle de física del motor, típicamente a 50 Hz o más, sin que se hayan publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Algoritmo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThisDevIsHuman/ppo-Huggy | Agente RL (política neuronal) | Huggy (ML-Agents) | PPO | no disponible | Hugging Face, formato ONNX y `.nn` |
| unity/ml-agents Huggy (referencia oficial) | Agente RL de ejemplo | Huggy (ML-Agents) | PPO | licencia del proyecto ML-Agents (Apache 2.0 en el código) | Repositorio de Unity y tutoriales del curso de Deep RL |
| Políticas PPO de otros entornos ML-Agents (p. ej. Walker, Crawler) | Agente RL | Entornos locales de ML-Agents | PPO o SAC | variable según autor | Hugging Face, bajo el espacio `unity` |

La comparación es cualitativa: no hay métricas públicas de recompensa para `ppo-Huggy` que permitan situarlo frente a la política de referencia de Unity ni frente a otras políticas del mismo entorno. La diferencia principal frente a los ejemplos oficiales es que este checkpoint lo publica un usuario individual, sin licencia declarada y sin documentación de hiperparámetros.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo fundacional: no procesa texto, imágenes arbitrarias ni audio, y no debe evaluarse con benchmarks como MMLU, HumanEval o GSM8K.
- La política está especializada en el entorno Huggy concreto; su comportamiento fuera de ese entorno (otras escenas, otras físicas, otras observaciones) no está garantizado.
- No se documenta la licencia, por lo que el uso comercial del checkpoint no está autorizado de forma explícita; conviene contactar con el autor antes de reutilizarlo en producción.
- No se publican métricas de rendimiento ni hiperparámetros de entrenamiento, lo que dificulta reproducir el resultado o compararlo con otras políticas.
- Riesgo de sobreajuste al entorno de entrenamiento: sin datos de evaluación en condiciones variadas no puede afirmarse que la política generalice a posiciones iniciales o propiedades físicas distintas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La fecha de creación indicada (2026-12-20) es posterior a la fecha habitual de consulta; conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThisDevIsHuman/ppo-Huggy
- Repositorio de Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Documentación de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Tutorial corto del curso de Deep RL (Huggy): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Visor de agentes de Unity en Hugging Face: https://huggingface.co/unity
