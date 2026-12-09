# zhihguo/ppo-Huggy

## Resumen

`zhihguo/ppo-Huggy` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) para resolver el entorno Huggy, un escenario de ejemplo distribuido con la librería Unity ML-Agents. Lo publica el usuario zhihguo en Hugging Face y su propósito es servir como artefacto reproducible de un entrenamiento de RL: no es un modelo de lenguaje ni un modelo generativo, sino una política neuronal que controla un agente dentro de una simulación Unity.

El entorno Huggy forma parte de los escenarios didácticos oficiales de ML-Agents, donde un perro virtual aprende a perseguir y atrapar un palo. El modelo se distribuye con la librería `ml-agents` y contiene pesos en formato `.nn` y `.onnx`, lo que permite cargarlo tanto en el editor de Unity como en el visor web de Hugging Face para verlo jugar en el navegador. El repositorio ocupa aproximadamente 0,2 GB.

La relevancia de esta ficha es acotada: se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, y sin resultados de benchmarks publicados. Es útil como referencia para quien quiera inspeccionar una política PPO entrenada con ML-Agents o reanudar un entrenamiento similar, pero no debe confundirse con un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor (policy/value network) entrenada con PPO sobre el entorno Huggy de Unity ML-Agents; topología exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; el agente observa el estado del entorno por pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | `.nn` (formato nativo de ML-Agents) y `.onnx` (exportación a ONNX) |

## Arquitectura y entrenamiento

El agente se entrena con PPO, un algoritmo de gradiente de política con recorte de la ratio de probabilidad para limitar la magnitud de las actualizaciones. La política se implementa como una red neuronal que recibe las observaciones del entorno Huggy (estado del agente y del objetivo) y emite acciones continuas o discretas según la configuración del escenario. La model card no detalla el número de capas, las unidades por capa ni la función de activación empleada.

No se especifica en la información disponible el número de pasos de entrenamiento, la composición del dataset (en RL no hay dataset estático, sino experiencia recolectada por interacción con la simulación), ni si se aplicaron técnicas adicionales como recompensas intrínsecas, currículo o imitación. La model card únicamente indica que el entrenamiento puede reanudarse con `mlagents-learn <config>.yaml --run-id=<run_id> --resume`, lo que sugiere que se conserva la configuración original, aunque dicha configuración no se incluye en el repositorio.

## Capacidades

- Control de un agente virtual en el entorno Huggy de Unity ML-Agents: el agente aprende a localizar y atrapar el palo dentro de la simulación.
- Inferencia en el editor de Unity mediante el paquete ML-Agents (`Behavior Parameters` con el modelo `.nn`).
- Inferencia en el navegador a través del visor de Hugging Face, cargando el archivo `.onnx`.
- Reanudación de entrenamiento con PPO sobre el mismo entorno, siempre que se disponga del archivo de configuración YAML original.
- No soporta tool calling, function calling, agentes multi-paso fuera de la simulación, ni capacidades multilingües.
- No dispone de modo de razonamiento extendido, visión, audio ni generación de texto.

## Casos de uso

- Reproducción de experimentos de RL: sirve como punto de partida para comparar hiperparámetros de PPO en Huggy, cargando el modelo y reanudando el entrenamiento con `mlagents-learn --resume`.
- Docencia y tutoriales de ML-Agents: el modelo puede cargarse en el visor web de Hugging Face para mostrar en clase cómo un agente PPO resuelve un escenario sencillo sin instalar Unity.
- Validación de pipelines de exportación a ONNX: útil para comprobar que un modelo `.nn` de ML-Agents se exporta y ejecuta correctamente en un runtime ONNX antes de integrarlo en un producto.
- Pruebas de integración en Unity: se puede arrastrar el `.nn` al componente `Behavior Parameters` de un prefab Huggy para verificar que el entorno y las observaciones están bien configurados.
- Referencia para ajuste de recompensas: al observar el comportamiento aprendido, un desarrollador puede detectar si la función de recompensa del escenario induce comportamientos no deseados y rediseñarla.
- Base para experimentos de comparación de algoritmos: sirve como línea base PPO frente a otros algoritmos de ML-Agents (SAC, POCA) en el mismo entorno didáctico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repositorio completo ocupa 0,2 GB y la red de política de Huggy es de tamaño reducido, por lo que cabe holgadamente en cualquier GPU consumer con 2-4 GB.
- GPU recomendadas: no se requiere GPU para inferencia; una GTX 1050 o superior es suficiente. Para reentrenar, se recomienda una RTX 3060 o superior, aunque el entorno Huggy es lo bastante ligero para entrenar en CPU en tiempos razonables.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU.
- Opciones de despliegue: Unity Editor con el paquete ML-Agents, el visor web de Hugging Face (ONNX), y runtimes ONNX como ONNX Runtime u OpenVINO para integraciones fuera de Unity.
- Latencia y throughput estimados: no disponible; al tratarse de un agente de simulación, la latencia relevante es el tiempo por paso de simulación, que depende del motor Unity y no del modelo.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhihguo/ppo-Huggy | Huggy (ML-Agents) | PPO | `.nn`, `.onnx` | no disponible | Hugging Face, 0 descargas |
| unity/ML-Agents oficiales | Huggy y otros | PPO, SAC | `.nn`, `.onnx` | según repositorio oficial | Hugging Face (org. unity) |
| Modelos de la comunidad ML-Agents | diversos entornos | PPO, SAC, POCA | `.nn`, `.onnx` | variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible porque no se han publicado métricas de recompensa media ni de tasa de éxito para este modelo en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no debe evaluarse con métricas tipo MMLU o HumanEval.
- Sesgos conocidos: no disponibles; en RL, el comportamiento está condicionado por la función de recompensa y puede explotar atajos no deseados.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el agente puede exhibir comportamientos degenerados fuera de la distribución de estados vista durante el entrenamiento.
- Limitaciones de contexto o idioma: el agente solo opera en el entorno Huggy con la configuración de observaciones y acciones con la que fue entrenado; cambiar la resolución, el número de raycasts o el espacio de acciones puede invalidar la política.
- Restricciones de licencia para uso comercial: la licencia no está declarada, por lo que no se puede asumir permiso de uso comercial sin consultar al autor.
- Caveat para producción: con cero descargas y sin benchmarks, no hay evidencia de robustez; para un despliegue real conviene reentrenar y validar la política en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhihguo/ppo-Huggy
- Documentación de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Repositorio de ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Tutorial corto (Huggy en el navegador): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Visor de agentes de Hugging Face: https://huggingface.co/unity
