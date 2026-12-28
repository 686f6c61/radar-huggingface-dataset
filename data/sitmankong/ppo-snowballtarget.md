# sitmankong/ppo-SnowballTarget

## Resumen

PPO SnowballTarget es una política de aprendizaje por refuerzo entrenada con el algoritmo PPO para el entorno SnowballTarget de Unity ML-Agents. Lo publica el usuario sitmankong en Hugging Face como artefacto de la unidad 5 del curso de Deep Reinforcement Learning de Hugging Face, no como un modelo de lenguaje.

El activo principal es un archivo ONNX exportado desde el entrenamiento original en Linux con ML-Agents 1.0.0, pensado para cargarse en la demo de Unity SnowballTarget. La política se seleccionó en el paso 600.384 y obtiene una recompensa media de 26,370 ± 3,544 en 100 episodios completados con semilla 2027 y acciones deterministas.

Su interés es formativo y de referencia: permite reproducir el entrenamiento y la evaluación de una política PPO sobre un entorno concreto de ML-Agents. No tiene capacidades de lenguaje, visión, razonamiento general ni tool calling; todas las secciones de esta ficha se interpretan en el ámbito del control de agentes en entornos Unity.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo entrenada con PPO para ML-Agents; arquitectura de red no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (observaciones por episodio del entorno, no texto) |
| Tipos de cuantizacion | no disponible; exportación a ONNX |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`SnowballTarget.onnx`); se mencionan checkpoints del entrenamiento PPO |

## Arquitectura y entrenamiento

La política se entrenó con Proximal Policy Optimization (PPO) usando recompensas extrínsecas en el entorno Unity SnowballTarget, ejecutado en Linux con ML-Agents 1.0.0. El entrenamiento utilizó la semilla 42 y el checkpoint seleccionado se alcanzó a los 600.384 pasos.

La evaluación reportada se hizo con el binario original de Unity, con semilla 2027 y acciones deterministas, y promedió 100 episodios completados usando las recompensas emitidas por el propio entorno. No se documentan el número de parámetros, la topología de la red, el tamaño del buffer de rollouts ni otros hiperparámetros de PPO en la información disponible.

## Capacidades

- Control de agente en el entorno SnowballTarget de Unity mediante observaciones y acciones del propio entorno.
- Exportación a ONNX lista para cargarse en la demo de Unity SnowballTarget.
- Inferencia determinista de acciones durante la evaluación.
- No dispone de generación de texto, código, matemáticas, visión, audio ni capacidad multilingüe.
- No dispone de tool calling, function calling ni razonamiento multi-paso.
- No dispone de etiquetas think ni modo de razonamiento explícito.

## Casos de uso

- Reproducción del curso de RL de Hugging Face: el repositorio incluye los ajustes de entrenamiento efectivos y los resultados de evaluación por episodio, lo que permite replicar la unidad 5 con semilla 42 y comprobar la recompensa media obtenida.
- Análisis de una política PPO entrenada en ML-Agents: sirve para estudiar la evolución del entrenamiento y los checkpoints hasta los 600.384 pasos en SnowballTarget.
- Integración en la demo de Unity SnowballTarget: el archivo `SnowballTarget.onnx` se carga directamente en el espacio de Hugging Face para ejecutar el agente sobre el entorno original.
- Evaluación reproducible en Unity: el protocolo declarado (semilla 2027, acciones deterministas, 100 episodios) permite comparar con nuevos experimentos en la misma compilación del entorno.
- Referencia para exportar políticas PPO a ONNX: el flujo de ML-Agents 1.0.0 a ONNX del repositorio puede usarse como plantilla para otros entornos de la misma versión.
- Material docente para el algoritmo PPO: el checkpoint y las métricas proporcionan un ejemplo concreto de recompensa media y desviación estándar sobre episodios completados en un entorno Unity.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card:

| Entorno | Metrica | Valor | Verificado |
|---|---|---|---|
| ML-Agents-SnowballTarget | Mean Reward (100 episodios, semilla 2027, acciones deterministas) | 26,370 ± 3,544 | No |

No se han publicado otros resultados de benchmarks en la información disponible, ni comparaciones con otras políticas sobre el mismo entorno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se declara el número de parámetros ni el tamaño de las capas de la política.
- GPU recomendadas: no disponible para GPU concretas; al ser una política de control para Unity/ML-Agents, la inferencia suele ser ligera y no se documenta una GPU mínima.
- Compatibilidad con GPU de consumo: no disponible; el formato ONNX puede ejecutarse en CPU o GPU con los runtimes correspondientes, aunque el autor no especifica cifras.
- Opciones de despliegue: runtime ONNX dentro de Unity/ML-Agents y carga en la demo de Hugging Face Spaces `unity/ML-Agents-SnowballTarget`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PPO SnowballTarget (sitmankong) | Política PPO para ML-Agents, ONNX | no disponible | no aplica | 26,370 ± 3,544 de recompensa media en 100 episodios | no disponible | Hugging Face, 0 descargas y 0 likes en la fecha de consulta |
| Otras políticas PPO de ML-Agents | Políticas PPO para entornos Unity | no disponible | no aplica | no disponible | no disponible | no disponible |
| Otros modelos del curso de RL de Hugging Face | Políticas para entornos de la unidad 5 | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos verificados de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que no puede confirmarse el uso comercial ni la redistribución de los pesos y del ONNX.
- El resultado de 26,370 ± 3,544 es una métrica del autor no verificada (`verified: false`) y corresponde a una evaluación sobre 100 episodios con semilla y acciones deterministas; otra semilla o acciones estocásticas pueden dar cifras distintas.
- La política está ligada a la build original de Unity y a ML-Agents 1.0.0; cambios en las observaciones, acciones o recompensas de SnowballTarget pueden invalidar su comportamiento.
- Solo existe evidencia de rendimiento en el entorno SnowballTarget; no se documenta generalización a otros entornos ni a variantes del juego.
- No es un modelo de lenguaje: no tiene aplicaciones de generación de texto, código ni diálogo, y no debe evaluarse con benchmarks como MMLU o HumanEval.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque no existen salidas en lenguaje natural.
- La ficha del repositorio no detalla el número de parámetros ni el consumo de recursos, lo que dificulta estimar requisitos de hardware antes de desplegarla.

## Enlaces

- Hugging Face: https://huggingface.co/sitmankong/ppo-SnowballTarget
- Demo de Unity SnowballTarget en Hugging Face Spaces: https://huggingface.co/spaces/unity/ML-Agents-SnowballTarget
- Curso de Deep Reinforcement Learning, unidad 5 (práctica): https://huggingface.co/learn/deep-rl-course/unit5/hands-on
