# rohitkalyan619/ppo-Pyramids

## Resumen

`rohitkalyan619/ppo-Pyramids` es una copia atribuida del modelo de refuerzo `poplolioi11/deep-rl-unit5-pyramids-20261105`, entrenado originalmente por Chen-Yu Chu. No se trata de un modelo de lenguaje, sino de una política de inferencia (policy) para el entorno Unity ML-Agents denominado Pyramids, resuelto mediante PPO (Proximal Policy Optimization) combinado con RND (Random Network Distillation) para fomentar la exploración. El autor de este repositorio no ha entrenado los pesos: únicamente los redistribuye bajo licencia MIT manteniendo la trazabilidad del origen.

El interés de esta ficha es limitado para el público habitual de un blog de IA generativa: no hay parámetros de lenguaje, ni contexto, ni capacidades de generación de texto. Es un artefacto de aprendizaje por refuerzo profundo, empaquetado como `Pyramids.onnx` para su uso con el entorno oficial de Unity. Resulta relevante como ejemplo de reproducibilidad y atribución en el ecosistema de Hugging Face, y como referencia práctica para quien quiera ejecutar una política PPO+RND preentrenada en Pyramids sin reentrenar.

El modelo reporta un retorno medio por episodio de 1,7518500171 con desviación estándar poblacional de 0,0869417648 sobre 100 episodios en semillas 50000–50009, métricas declaradas por el autor original y no reproducidas de forma independiente por el autor de esta copia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para RL (PPO con módulo auxiliar RND), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en ONNX, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (`Pyramids.onnx`), con firmas de entrada/salida en `config.json` |

## Arquitectura y entrenamiento

La política se entrena con PPO sobre el entorno Pyramids de Unity ML-Agents, con un módulo de RND que aporta recompensa intrínseca para incentivar la exploración en un entorno con recompensa dispersa. El entrenamiento declarado acumuló 1.000.121 pasos de agente frente a un presupuesto de 1.000.000, partiendo desde cero y sin pesos preentrenados de terceros. La ejecución medida utilizó la API de comunicador Python/Unity 1.5.0 con el paquete Unity ML-Agents 2.2.1-exp.1.

La evaluación se realizó sobre un checkpoint congelado antes de medir, con semillas 50000–50009 y 100 episodios completados (diez por semilla). Los retornos son recompensas nativas de Unity sin escalar y excluyen los bonus intrínsecos de RND. Antes del holdout se registró una enmienda de ejecución que elevó el límite de 10.000 a 100.000 ticks de Unity por semilla para acomodar episodios largos, sin cambiar semillas, recuento mínimo de terminales, recompensa ni selección de checkpoint. El paquete incluye `evaluation.json`, `episodes.csv` y `provenance.json` con hashes del ONNX original y público, que coinciden, y con la estructura de operaciones y los inicializadores numéricos verificados sin cambios.

## Capacidades

- Control de política en el entorno Pyramids de Unity ML-Agents: produce acciones a partir de observaciones según el layout original del entorno.
- Inferencia ONNX autocontenida: el archivo `Pyramids.onnx` es ejecutable con runtimes compatibles sin necesidad de PyTorch.
- Exploración entrenada con RND: la política incorpora el comportamiento aprendido bajo recompensa intrínseca, aunque los bonus no forman parte de la inferencia.
- Integración con el comunicador Python/Unity 1.5.0 y el paquete ML-Agents 2.2.1-exp.1.
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, visión, audio ni capacidades multilingües.

## Casos de uso

- Evaluación de referencia en Pyramids: ejecutar la política contra el entorno oficial para obtener una línea base de retorno medio (~1,75) con la que comparar entrenamientos propios.
- Reproducción de experimentos de RL: usar el ONNX como punto de partida congelado para estudiar la variabilidad entre semillas y la estabilidad del entrenamiento PPO+RND.
- Docencia y tutoriales: ilustrar el flujo completo de entrenamiento, congelación de checkpoint, evaluación en holdout y empaquetado de una política en el curso Deep RL de Hugging Face.
- Integración en demos web: cargar el ONNX en el Space oficial `unity/ML-Agents-Pyramids` o en un frontend propio basado en ONNX Runtime para mostrar el agente jugando.
- Auditoría de procedencia: emplear `provenance.json` y los hashes para verificar la cadena de custodia entre el checkpoint original y esta copia redistribuida.
- Comparación de algoritmos: contrastar PPO+RND frente a otras variantes (PPO puro, SAC, etc.) en el mismo entorno usando la misma metodología de evaluación en semillas fijas.

## Benchmarks y rendimiento

Datos declarados por el autor original del modelo (no verificados de forma independiente para esta copia):

| Metrica | Valor |
|---|---|
| Tarea | Reinforcement Learning |
| Dataset/entorno | ML-Agents-Pyramids |
| Retorno medio por episodio | 1,7518500171 |
| Desviación estándar poblacional (ddof=0) | 0,0869417648 |
| Media menos desviación estándar | 1,6649082523 |
| Episodios evaluados | 100 (10 semillas × 10 episodios) |
| Semillas | 50000–50009 |
| Pasos de entrenamiento | 1.000.121 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del ONNX es reducido (repo de 0,0 GB) y la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (CUDA o DirectML); también funciona en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, sin restricciones prácticas conocidas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), Unity Barracuda/Sentis, el Space oficial de Hugging Face y el comunicador Python/Unity de ML-Agents.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Retorno medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rohitkalyan619/ppo-Pyramids (copia) | Pyramids | PPO + RND | 1,7519 ± 0,0869 | MIT | Hugging Face |
| poplolioi11/deep-rl-unit5-pyramids-20261105 (original) | Pyramids | PPO + RND | 1,7519 ± 0,0869 | MIT | Hugging Face |
| Otras políticas del curso Deep RL Unit 5 | Pyramids | PPO (sin RND) u otras variantes | no disponible | variable | Hugging Face |

No se dispone de datos públicos de benchmarks para establecer una comparación cuantitativa con alternativas de la misma categoría más allá del modelo original del que deriva esta copia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no admite prompts.
- Específico de un único entorno: solo funciona con el layout de observación/acción de Pyramids; no es transferible a otras tareas sin reentrenamiento.
- Métricas no reproducidas: las cifras de retorno provienen del autor original y no han sido verificadas de forma independiente para esta copia.
- Selección de checkpoint: el autor original declara que la selección no usó los resultados del holdout, pero la evaluación se realizó sobre un único checkpoint congelado y 100 episodios, sin intervalos de confianza formales.
- Enmienda de ejecución: el límite de ticks por semilla se amplió de 10.000 a 100.000 antes del holdout, lo que conviene tener en cuenta al comparar con otras evaluaciones.
- Autoría asistida por IA: la implementación, orquestación, evaluación y empaquetado contaron con asistencia de IA bajo autorización de Chen-Yu Chu; no se evaluó el dominio humano independiente de los algoritmos.
- Licencia: los pesos y datos de evaluación se liberan bajo MIT, pero Unity, ML-Agents, PyTorch y los assets del entorno no se relicencian ni se incluyen.
- Sin garantías de rendimiento en producción más allá del entorno y la versión de ML-Agents indicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rohitkalyan619/ppo-Pyramids
- Modelo original: https://huggingface.co/poplolioi11/deep-rl-unit5-pyramids-20261105
- Ejercicio oficial Unit 5 del curso Deep RL: https://huggingface.co/learn/deep-rl-course/unit5/hands-on
- Entorno oficial Pyramids (Space): https://huggingface.co/spaces/unity/ML-Agents-Pyramids
- Unity ML-Agents (GitHub): https://github.com/Unity-Technologies/ml-agents
