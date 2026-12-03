# RoboHarness-RL/RoboHarness-RL-Qwen3.5-9B-RoboTwin

## Resumen

RoboHarness-RL-Qwen3.5-9B-RoboTwin es un checkpoint de un modelo de visión-lenguaje (VLM) especializado en manipulación robótica, desarrollado por el grupo RoboHarness-RL (aim-uofa) y construido a partir de Qwen/Qwen3.5-9B. El modelo se ha entrenado con LiteHarness y aprendizaje por refuerzo multi-turno mediante GRPO sobre el benchmark de simulación RoboTwin 2.0, empleando únicamente escenas limpias (clean-scene) durante el entrenamiento. Resuelve el problema de convertir un VLM generalista en un agente capaz de razonar en varios pasos y emitir acciones de manipulación en entornos robóticos simulados.

La relevancia del checkpoint reside en su enfoque de RL agéntico: en lugar de un simple ajuste supervisado, aplica GRPO sobre trayectorias multi-turno, lo que eleva la tasa de éxito en RoboTwin 2.0 del 20,0 % del modelo base al 44,0 % en condiciones limpias y del 15,6 % al 38,0 % en escenarios aleatorizados no vistos. El modelo tiene 9.409.813.744 parámetros (9,4 mil millones) y se distribuye en formato safetensors con licencia Apache 2.0.

Se trata de un modelo de investigación orientado a evaluación reproducible en simulación, no de un asistente conversacional general. Su utilidad principal es servir como referencia para pipelines de RL agéntico aplicado a robótica y como punto de partida para experimentos de manipulación con VLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), adaptado como VLM para manipulación robótica; detalles internos de atención y capas no disponibles |
| Parametros totales | 9.409.813.744 (9,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (los pesos base siguen la licencia de Qwen3.5) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-9B |
| Metodo de entrenamiento | LiteHarness + GRPO multi-turno sobre RoboTwin 2.0 (solo escenas limpias) |
| Tamano del repositorio | 18,8 GB |
| Descargas | 58 |
| Fecha de creacion | 29 de noviembre de 2026 |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3.5-9B, un transformer decoder-only de 9,4 mil millones de parámetros, y lo adapta como VLM para manipulación robótica. El entrenamiento se realiza con LiteHarness, el entorno de evaluación y ejecución del proyecto, y con GRPO (Group Relative Policy Optimization) multi-turno, un algoritmo de RL sin crítico que optimiza la política a partir de recompensas comparativas entre trayectorias generadas. El entrenamiento se limita a escenas limpias de RoboTwin 2.0, mientras que la evaluación incluye tanto condiciones limpias como aleatorizadas con instrucciones no vistas.

La innovación principal es el enfoque agéntico: el modelo no emite una única acción, sino que razona en varios pasos dentro de un bucle de interacción con el simulador, recibiendo observaciones visuales y textuales y produciendo acciones de manipulación. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas adicionales de SFT o DPO más allá de la comparación con un baseline SFT que figura en los resultados.

## Capacidades

- Razonamiento visual-lenguaje aplicado a manipulación robótica en entornos simulados.
- Ejecución de tareas de manipulación multi-paso dentro del bucle LiteHarness sobre RoboTwin 2.0.
- Interpretación de instrucciones en lenguaje natural para seleccionar y ejecutar acciones sobre objetos.
- Procesamiento de observaciones visuales (imágenes de la escena) combinadas con el estado de la tarea.
- Generalización a instrucciones no vistas en condiciones limpias y aleatorizadas, aunque con caída de rendimiento.
- Capacidades de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: sí, es el núcleo del entrenamiento con GRPO multi-turno.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Evaluación reproducible de manipulación en simulación: el modelo se integra en el pipeline de LiteHarness para ejecutar 250 episodios sobre 50 tareas y 5 semillas reservadas, lo que permite comparar configuraciones de RL de forma estandarizada.
- Investigación en RL agéntico: sirve como referencia para estudiar cómo GRPO multi-turno mejora la política de un VLM frente a SFT y frente al modelo base en tareas de manipulación.
- Baseline para nuevas variantes de harness: al estar entrenado solo con escenas limpias, es un punto de partida natural para medir la brecha de generalización hacia escenas aleatorizadas.
- Desarrollo de políticas de manipulación con instrucciones en lenguaje natural: el modelo traduce instrucciones a acciones dentro del simulador, lo que permite prototipar interfaces de alto nivel para robots.
- Estudio de robustez ante instrucciones no vistas: la evaluación con instrucciones no vistas en condiciones limpias y aleatorizadas permite analizar la sensibilidad del modelo a variaciones lingüísticas.
- Reproducción de resultados del paper: el checkpoint y los scripts de evaluación permiten replicar las cifras publicadas (44,0 % en limpio y 38,0 % en aleatorizado) y verificar la metodología.
- Punto de partida para fine-tuning en dominios robóticos propios: al ser Apache 2.0 y estar en safetensors, puede adaptarse a otros simuladores o tareas con infraestructura estándar de Hugging Face.

## Benchmarks y rendimiento

Resultados en RoboTwin 2.0, evaluados con LiteHarness sobre 250 episodios por condición (50 tareas × 5 semillas reservadas con instrucciones no vistas):

| Configuracion | Clean | Randomized (unseen) |
|---|---|---|
| Base (Qwen3.5-9B) | 20,0 % | 15,6 % |
| SFT | 31,2 % | 26,4 % |
| RoboHarness-RL | 44,0 % | 38,0 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 9,4 mil millones de parámetros en safetensors (18,8 GB en el repo), la carga en precisión original requiere del orden de 19 GB o más de memoria, sin contar el estado del simulador ni las observaciones visuales.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, un modelo de 9,4 mil millones de parámetros encaja en GPUs de 24 GB o más en precisión reducida, pero el autor no publica requisitos.
- Compatibilidad con GPU de consumo: no confirmada por el autor; dependerá de la cuantización aplicada por el usuario, que no está documentada.
- Opciones de despliegue: el proyecto proporciona scripts de evaluación propios (scripts/evaluate.sh) sobre LiteHarness; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en RoboTwin 2.0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboHarness-RL-Qwen3.5-9B-RoboTwin | 9,4 mil millones | no disponible | 44,0 % clean / 38,0 % randomized | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9,4 mil millones | no disponible | 20,0 % clean / 15,6 % randomized | licencia Qwen3.5 | Hugging Face |
| Baseline SFT sobre Qwen3.5-9B | 9,4 mil millones | no disponible | 31,2 % clean / 26,4 % randomized | no disponible | no disponible como checkpoint público en la información proporcionada |

No se dispone de datos de otros VLM robóticos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente con escenas limpias de RoboTwin 2.0: la generalización a escenas aleatorizadas cae al 38,0 %, una brecha de 6 puntos respecto a la condición limpia.
- Especializado en simulación: no hay evidencia de transferencia a robots físicos ni a otros simuladores.
- Ámbito de tarea restringido a manipulación robótica en RoboTwin 2.0; no es un modelo conversacional general.
- Riesgo de alucinación y de acciones inválidas fuera del entorno de entrenamiento; no se documentan evaluaciones de seguridad.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingüe.
- Longitud de contexto: no disponible, lo que impide planificar tareas de horizonte largo con garantías.
- Licencia Apache 2.0 para el checkpoint, pero los pesos base siguen la licencia de Qwen3.5; conviene revisar ambas antes de uso comercial.
- Modelo de investigación con 58 descargas y sin likes: ecosistema de validación muy limitado.
- No se documentan cuantizaciones oficiales, por lo que el despliegue en hardware modesto requiere trabajo adicional del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoboHarness-RL/RoboHarness-RL-Qwen3.5-9B-RoboTwin
- Paper: https://arxiv.org/abs/2611.32016
- Página del proyecto: https://aim-uofa.github.io/RoboHarness-RL/
- Código: https://github.com/aim-uofa/RoboHarness-RL
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
