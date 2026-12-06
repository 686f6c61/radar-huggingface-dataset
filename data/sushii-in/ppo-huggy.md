# Sushii-in/ppo-Huggy

## Resumen

ppo-Huggy es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno Huggy, un escenario de ejemplo incluido en la libreria Unity ML-Agents. Lo desarrolla el usuario Sushii-in y lo publica en Hugging Face como artefacto de entrenamiento, no como un modelo de lenguaje. El objetivo del entorno Huggy es ensenar a un perro virtual a recoger un palo, una tarea de control motor con observaciones y acciones continuas.

El modelo no es un transformer ni un LLM: es una politica neuronal serializada en formato ONNX (y potencialmente .nn) que se ejecuta dentro del motor Unity o mediante el runtime de ML-Agents. Por tanto, no tiene parametros de lenguaje, contexto textual ni capacidades de generacion. Su relevancia es didactica y de investigacion en RL: sirve como referencia reproducible de un entrenamiento PPO completo y como ejemplo de publicacion de agentes en el Hub.

El repositorio ocupa 0,2 GB, no registra descargas ni likes en el momento de la consulta y no declara licencia ni idiomas. La model card remite a los tutoriales oficiales de ML-Agents y del curso de deep RL de Hugging Face para reproducir el entrenamiento o visualizar al agente jugando en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica y valor para PPO (ML-Agents), no transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX; sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | ONNX (.onnx) y posiblemente .nn de ML-Agents |
| Algoritmo | PPO (Proximal Policy Optimization) |
| Entorno | Huggy (Unity ML-Agents) |
| Libreria | ml-agents |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El agente sigue el esquema estandar de ML-Agents para PPO: una red de politica que mapea observaciones del entorno a acciones continuas y una red de valor que estima la funcion de estado, entrenadas de forma conjunta con el objetivo clipped de PPO y ventaja generalizada (GAE). El entorno Huggy proporciona observaciones vectoriales (posicion y velocidad del agente, del palo y de la zona objetivo) y acciones continuas de movimiento. No se dispone de informacion sobre el numero exacto de capas, unidades ocultas ni hiperparametros concretos del entrenamiento.

No hay datos publicados sobre numero de pasos de entrenamiento, composicion del dataset (inexistente en RL) ni uso de RLHF. La model card unicamente indica que se puede reanudar el entrenamiento con `mlagents-learn <config>.yaml --run-id=<run_id> --resume`, lo que sugiere que el autor partio de la configuracion por defecto del entorno Huggy. No se documentan innovaciones tecnicas adicionales.

## Capacidades

- Control motor continuo en el entorno Huggy: el agente aprende a desplazarse y empujar el palo hacia la zona objetivo.
- Ejecucion de inferencia en Unity mediante el componente Behavior Parameters y el modelo ONNX.
- Visualizacion en el navegador a traves del visor de agentes de Hugging Face (seleccionando el archivo .onnx).
- Reanudacion del entrenamiento con ML-Agents para ajuste fino o continuacion del aprendizaje.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbolico.
- No tiene capacidades multilingues ni procesamiento de texto.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Docencia de reinforcement learning: usar el agente como ejemplo resuelto de un pipeline PPO completo, desde la configuracion YAML hasta la exportacion ONNX, para ilustrar el ciclo entrenamiento-evaluacion-despliegue.
- Reproduccion de experimentos: servir de linea base para comparar variantes de PPO (distintos hiperparametros, recompensas o arquitecturas) sobre el mismo entorno Huggy.
- Visualizacion interactiva en el navegador: desplegar el agente en el visor de Hugging Face para demostraciones sin instalar Unity, util en charlas y materiales formativos.
- Pruebas de integracion de ML-Agents: validar que un entorno Unity configurado correctamente carga y ejecuta un modelo ONNX externo antes de entrenar agentes propios.
- Desarrollo de entornos personalizados: tomar este agente como referencia para verificar que las observaciones y acciones de un nuevo entorno son compatibles con el formato de ML-Agents.
- Benchmarking de infraestructura de inferencia: medir latencia de ejecucion de un modelo ONNX pequeno dentro de Unity en distintas plataformas (escritorio, WebGL, movil).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB; el modelo es una red pequena exportada a ONNX y se ejecuta en CPU sin problema.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1050 o superior) acelera la inferencia si el backend lo permite.
- Cabe en cualquier GPU consumer y en entornos integrados (WebGL, movil) por el reducido tamano del modelo.
- Opciones de despliegue: runtime de Unity ML-Agents (Barracuda/Inference Engine), ONNX Runtime, visor de agentes de Hugging Face en el navegador.
- Latencia y throughput: no disponibles; dependen del hardware y del bucle de simulacion de Unity.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sushii-in/ppo-Huggy | Huggy | PPO | ONNX | no disponible | Hugging Face |
| unity/ml-agents Huggy (referencia oficial) | Huggy | PPO | ONNX / .nn | Apache 2.0 (ML-Agents) | GitHub / Hub |
| Agentes PPO de otros entornos ML-Agents (p. ej. Walker, Crawler) | Varios | PPO / SAC | ONNX / .nn | segun autor | Hugging Face |

La comparacion se limita al ecosistema ML-Agents; no existen alternativas de lenguaje comparables porque el modelo no es un LLM. No se dispone de datos de rendimiento para comparar metricas de recompensa entre estos agentes.

## Limitaciones y advertencias

- El agente esta especializado exclusivamente en el entorno Huggy; no generaliza a otras tareas ni entornos.
- No es un modelo de lenguaje: no genera texto, no responde preguntas y no procesa instrucciones.
- La licencia no esta declarada, lo que impide asumir permisos de uso comercial; conviene contactar con el autor antes de reutilizarlo en productos.
- No se documentan sesgos, pero el comportamiento aprendido depende de la distribucion de recompensas del entorno y puede ser fragil ante variaciones de fisica o parametros de simulacion.
- No hay informacion sobre la calidad final del entrenamiento (recompensa media, tasa de exito); el agente podria no haber convergido.
- El repositorio no registra descargas ni validacion de la comunidad, por lo que su reproducibilidad no esta verificada de forma independiente.
- Para produccion en Unity es necesario verificar la compatibilidad de la version de ML-Agents y del formato ONNX con el runtime del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sushii-in/ppo-Huggy
- Documentacion de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Repositorio de ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Tutorial corto (Huggy en el navegador): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Organizacion Unity en Hugging Face (visor de agentes): https://huggingface.co/unity
