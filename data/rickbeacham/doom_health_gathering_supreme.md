# rickbeacham/doom_health_gathering_supreme

## Resumen

`rickbeacham/doom_health_gathering_supreme` es un checkpoint de agente de aprendizaje por refuerzo profundo (deep RL) entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. No es un modelo de lenguaje: es una política neuronal que juega a un escenario concreto de Doom en primera persona, donde el objetivo es recoger paquetes de salud mientras se sobrevive a los enemigos. Lo publica el usuario rickbeacham en Hugging Face, entrenado con la librería Sample-Factory 2.0.

El interés de este artefacto es doble. Por un lado, sirve como referencia reproducible de un agente APPO con una recompensa media declarada de 14,34 ± 4,45 en el entorno, lo que permite comparar políticas y reproducir experimentos. Por otro, ilustra el flujo de trabajo completo de Sample-Factory: descarga desde el Hub, evaluación con `enjoy`, reanudación de entrenamiento con `train` y subida de nuevos checkpoints.

El repositorio ocupa 0,4 GB y contiene pesos y logs de TensorBoard. La información pública es escasa: no se declaran licencia, idiomas ni detalles del dataset de entrenamiento más allá del nombre del entorno. Cualquier uso en producción debe partir de esa base y asumir las limitaciones de un agente entrenado para una única tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional y recurrente para RL (política APPO), definida por la configuración del entorno en Sample-Factory |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; la entrada es el frame del juego y el estado recurrente del agente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | checkpoint de Sample-Factory (pesos y configuración del experimento; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asíncrona de PPO implementada en Sample-Factory que desacopla los workers de recolección de experiencia del learner. La política procesa observaciones visuales del entorno ViZDoom mediante capas convolucionales y mantiene estado recurrente (típicamente una LSTM) para integrar información temporal, algo habitual en entornos parcialmente observables como los shooters en primera persona. La configuración exacta de capas, tamaños y hiperparámetros no se detalla en la información disponible.

El entorno `doom_health_gathering_supreme` es un escenario de ViZDoom en el que el agente debe recoger objetos de salud dispersos por el mapa mientras evita o combate enemigos. La recompensa media declarada es de 14,34 ± 4,45, con `verified: false`, lo que indica que el autor la reporta sin validación externa. No se especifican el número de pasos de entorno, la composición del currículo ni si se aplicaron técnicas auxiliares como reward shaping o self-play.

## Capacidades

- Control de un agente en el entorno `doom_health_gathering_supreme` de ViZDoom: navegación, recogida de objetos y supervivencia.
- Aprendizaje por refuerzo con política estocástica entrenada mediante APPO.
- Evaluación reproducible mediante el script `enjoy` de Sample-Factory.
- Reanudación de entrenamiento desde el checkpoint con `--restart_behavior=resume`.
- Exportación y carga a través del Hub de Hugging Face con la herramienta `sample_factory.huggingface.load_from_hub`.
- Registro de métricas de entrenamiento en TensorBoard (etiqueta `tensorboard` del repo).
- No soporta tool calling, function calling, agentes multi-paso en el sentido de LLM, ni capacidades multilingües.

## Casos de uso

- Reproducción de experimentos de RL: descargar el checkpoint y ejecutar `enjoy` para verificar la recompensa media declarada (14,34 ± 4,45) en un entorno controlado.
- Punto de partida para fine-tuning: reanudar el entrenamiento con `--restart_behavior=resume` y comparar curvas de aprendizaje frente a políticas entrenadas desde cero.
- Benchmark interno de infraestructura de RL: usar el agente como carga de trabajo para medir throughput de workers y learner en Sample-Factory sobre el hardware disponible.
- Docencia y divulgación: ejemplo tangible de agente APPO en un entorno ViZDoom para explicar conceptos de PPO asíncrono, ventaja y recolección distribuida de experiencia.
- Investigación en generalización: evaluar la política en variantes del escenario o con semillas distintas para estudiar la robustez del comportamiento aprendido.
- Integración en pipelines de comparación: servir como baseline fijo contra el que medir nuevas arquitecturas o hiperparámetros en el mismo entorno.
- Análisis de trazas: inspeccionar los logs de TensorBoard incluidos para estudiar la dinámica de entrenamiento (curvas de recompensa, entropía, pérdidas).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados externamente):

| Algoritmo | Entorno | Métrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 14,34 ± 4,45 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de una política convolucional-recurrente de RL, la huella es muy inferior a la de un LLM, pero no se especifica.
- GPU recomendadas: no disponible. Cualquier GPU compatible con PyTorch y Sample-Factory debería poder ejecutar el agente; para entrenamiento se recomienda una GPU dedicada.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repo (0,4 GB) y la naturaleza del modelo, aunque no hay confirmación explícita.
- Opciones de despliegue: Sample-Factory (scripts `enjoy` y `train`), carga desde el Hub con `load_from_hub`. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints comparables del mismo entorno ni de entornos ViZDoom similares.

## Limitaciones y advertencias

- Modelo específico de un único entorno (`doom_health_gathering_supreme`); no generaliza a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no responde a prompts y no tiene capacidades de razonamiento simbólico.
- La métrica declarada (14,34 ± 4,45) está marcada como `verified: false`; conviene reproducirla antes de citarla.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin información sobre sesgos, alucinaciones o robustez fuera de distribución; en RL, el comportamiento puede degradarse con cambios mínimos en el entorno.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- El checkpoint está ligado a la versión de Sample-Factory 2.0; cambios de versión pueden romper la compatibilidad de carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rickbeacham/doom_health_gathering_supreme
- Repositorio Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Guía de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
