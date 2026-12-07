# philavery-b/ppo-Pyramids

## Resumen

`philavery-b/ppo-Pyramids` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno Pyramids, un escenario de ejemplo de la libreria Unity ML-Agents. Lo publica el usuario philavery-b en Hugging Face y su proposito es servir como artefacto reproducible de un entrenamiento de RL, no como modelo de lenguaje. No es un LLM: no procesa texto ni genera lenguaje natural.

El agente se distribuye en formato ONNX (y potencialmente .nn, el formato nativo de ML-Agents) y se ejecuta dentro de una escena de Unity o mediante el visor web de Hugging Face. El repositorio ocupa aproximadamente 0,1 GB, lo que es coherente con una red neuronal pequena de politica y valor propia de un agente ML-Agents estandar.

Su relevancia es acotada: sirve como ejemplo practico de entrenamiento PPO en ML-Agents, como punto de partida para reanudar entrenamientos y como demostracion del flujo de publicacion de agentes en el Hub. No dispone de descargas ni interacciones registradas, y la model card no aporta datos sobre hiperparametros, recompensas o resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica y valor de ML-Agents (PPO), no disponible el detalle de capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX; sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (tag `onnx`); posible `.nn` de ML-Agents, no confirmado |
| Algoritmo | PPO (Proximal Policy Optimization) |
| Entorno | Pyramids (Unity ML-Agents) |
| Libreria | ml-agents |
| Tamano del repositorio | ~0,1 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El agente se entrena con PPO, el algoritmo de RL on-policy implementado en Unity ML-Agents. La arquitectura tipica en este framework es una red de politica (actor) y una red de valor (critico), habitualmente un perceptron multicapa con capas ocultas configurables, que recibe observaciones vectoriales (y opcionalmente visuales) del entorno Pyramids y produce acciones discretas o continuas. La model card no especifica el numero de capas, unidades, tasa de aprendizaje, numero de pasos de entrenamiento ni la configuracion YAML usada.

No se dispone de informacion sobre el dataset de entrenamiento (en RL no aplica en el sentido habitual; el agente aprende de la interaccion con el entorno simulado), ni sobre tecnicas adicionales como recompensas intrinsecas, curriculum learning o imitacion. Tampoco se documentan los hiperparametros de PPO (clip epsilon, epochs, batch size, gamma, lambda) ni la recompensa media alcanzada. El unico detalle operativo es que el entrenamiento puede reanudarse con `mlagents-learn <config>.yaml --run-id=<run_id> --resume`.

## Capacidades

- Control de un agente dentro del entorno Pyramids de Unity ML-Agents mediante politica aprendida por PPO.
- Toma de decisiones por pasos a partir de observaciones del entorno (vectoriales o visuales, no confirmado).
- Ejecucion en navegador a traves del visor de Hugging Face para entornos ML-Agents oficiales.
- Reanudacion del entrenamiento desde el checkpoint publicado.
- Exportacion a ONNX para inferencia fuera de Unity (Unity Barracuda/Sentis u otros runtimes ONNX).
- No soporta generacion de texto, razonamiento simbolico, codigo, matematicas ni vision en el sentido de un modelo multimodal.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de agentes LLM.
- No tiene capacidades multilingues.

## Casos de uso

- Reproduccion de experimentos de RL: cargar el agente con `mlagents-learn --resume` para continuar el entrenamiento y comparar curvas en TensorBoard frente a ejecuciones propias.
- Demostracion docente de PPO en ML-Agents: usar el entorno Pyramids como ejemplo minimo para explicar actor-critico, ventaja y clipping en un curso de aprendizaje por refuerzo.
- Evaluacion del visor web de Hugging Face: desplegar el agente en el visor de entornos ML-Agents para comprobar el flujo de publicacion y visualizacion sin instalar Unity.
- Integracion en Unity: importar el archivo ONNX en una escena con el componente Behavior Parameters para probar el agente en un build de escritorio o WebGL.
- Base para transferencia o fine-tuning: partir de estos pesos como inicializacion en variantes del entorno Pyramids con cambios de recompensa o de disposicion de obstaculos.
- Pruebas de pipeline de exportacion ONNX: validar que el grafo ONNX generado por ML-Agents se ejecuta correctamente en un runtime alternativo (por ejemplo, onnxruntime) para inferencia por lotes.
- Referencia de estructura de repositorio: usar el layout del repo como plantilla para publicar otros agentes ML-Agents en el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye recompensa media, tasa de exito, numero de pasos hasta convergencia ni curvas de TensorBoard.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; una red de politica de ML-Agents tipica ocupa del orden de megabytes, por lo que cabe holgadamente en cualquier GPU consumer (incluso integradas) y en CPU.
- GPU recomendadas: no se requiere GPU dedicada para inferencia; para reentrenamiento, una RTX 3060/4060 o superior acelera la simulacion si se usa entrenamiento con observaciones visuales.
- Cabe en GPU consumer: si, en cualquier modelo con soporte CUDA o incluso en CPU.
- Opciones de despliegue: Unity con Barracuda/Sentis, onnxruntime, el visor web de Hugging Face para entornos ML-Agents oficiales, y `mlagents-learn` para reanudar entrenamiento.
- Latencia y throughput: no disponibles; dependen del entorno Unity y del hardware, no del modelo en si.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| philavery-b/ppo-Pyramids | PPO | Pyramids | ONNX | no disponible | Hugging Face, 0 descargas |
| Agentes oficiales de Unity en `huggingface.co/unity` | PPO / SAC / otros | Varios entornos ML-Agents | .nn / ONNX | segun repositorio | Hugging Face |
| Agentes de la comunidad ML-Agents en el Hub | PPO, SAC, MA-POCA | Entornos diversos | .nn / ONNX | variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Especifico del entorno Pyramids: la politica aprendida no se generaliza a otras escenas sin reentrenamiento o ajuste.
- Sin licencia declarada: no se puede asumir permiso de uso comercial; conviene contactar con el autor antes de reutilizarlo en produccion.
- Sin metricas de rendimiento: se desconoce la calidad de la politica (recompensa media, tasa de exito) y si el entrenamiento convergio.
- Sin documentacion de hiperparametros ni configuracion YAML: dificulta la reproducibilidad exacta del entrenamiento.
- Riesgo de sobreajuste al entorno de entrenamiento y de comportamiento degenerado fuera de la distribucion de observaciones vista.
- Sin informacion sobre sesgos: en RL, los sesgos provienen de la funcion de recompensa y del diseno del entorno, no documentados aqui.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.
- Fecha de creacion futura en los metadatos (2026-12-07): posible inconsistencia en el registro del Hub, a verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philavery-b/ppo-Pyramids
- Repositorio ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Documentacion de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Tutorial corto (Huggy the Dog): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Visor de agentes ML-Agents en Hugging Face: https://huggingface.co/unity
