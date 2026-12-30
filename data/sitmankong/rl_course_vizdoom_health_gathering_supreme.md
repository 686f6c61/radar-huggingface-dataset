# sitmankong/rl_course_vizdoom_health_gathering_supreme

## Resumen

`sitmankong/rl_course_vizdoom_health_gathering_supreme` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario 3D en primera persona habitual en investigacion en RL. Lo publica el usuario de Hugging Face `sitmankong` como parte de un curso de refuerzo, utilizando la libreria Sample-Factory 2.0.

No es un modelo de lenguaje: es una politica neuronal que recibe observaciones visuales del entorno ViZDoom y emite acciones para maximizar la recompensa acumulada (recoger botiquines de salud evitando morir). El repositorio ocupa aproximadamente 0,2 GB e incluye pesos y configuracion del experimento en formato nativo de Sample-Factory.

Su relevancia es acotada: sirve como referencia reproducible de un pipeline completo de entrenamiento RL (entorno, algoritmo, carga desde el Hub y reanudacion del entrenamiento) y como punto de partida para experimentos docentes o de investigacion sobre ViZDoom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal de aprendizaje por refuerzo (APPO, Sample-Factory 2.0); arquitectura exacta de la red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; entorno de observaciones por paso) |
| Tipos de cuantizacion | no disponible (pesos RL en formato nativo de Sample-Factory, sin cuantizacion documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | formato nativo de Sample-Factory (carga mediante `sample_factory.huggingface.load_from_hub`); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El agente se entrena con APPO, la variante asincrona de PPO implementada en Sample-Factory 2.0. La politica procesa observaciones del entorno ViZDoom (`doom_health_gathering_supreme`) y produce acciones discretas; la red exacta (codificador convolucional, capas recurrentes, tamano de capas) no se detalla en la model card.

No se documentan detalles del entrenamiento: ni numero de pasos totales, ni hiperparametros, ni si se empleo currículo o configuracion concreta de Sample-Factory. La model card solo indica que es un modelo APPO entrenado en ese entorno y que se puede continuar el entrenamiento con `--restart_behavior=resume` y un `--train_for_env_steps` suficientemente alto.

## Capacidades

- Control de agente en el entorno ViZDoom `doom_health_gathering_supreme` a partir de observaciones visuales.
- Politica entrenada con refuerzo (APPO) para maximizar recompensa en ese escenario concreto.
- Carga directa desde Hugging Face Hub con el modulo `sample_factory.huggingface.load_from_hub`.
- Ejecucion mediante el script `sf_examples.vizdoom.enjoy_vizdoom`.
- Reanudacion del entrenamiento con `train_vizdoom` y `--restart_behavior=resume`.
- No dispone de generacion de texto, tool calling, capacidades multilingues ni vision general: es una politica RL especifica de un entorno.

## Casos de uso

- Docencia en cursos de aprendizaje por refuerzo: ejemplo reproducible para explicar como se carga un agente desde el Hub y se ejecuta en el entorno con `enjoy_vizdoom`.
- Reproduccion de experimentos: sirve como punto de partida para verificar resultados de APPO en ViZDoom health gathering sin entrenar desde cero.
- Fine-tuning y reanudacion de entrenamiento: usar el script `train_vizdoom` con `--restart_behavior=resume` para continuar el entrenamiento y comparar curvas de recompensa.
- Benchmark interno de entornos RL: referencia base para evaluar cambios en la configuracion de APPO (red, hiperparametros) en el mismo entorno.
- Investigacion exploratoria sobre ViZDoom: comprobar el comportamiento aprendido del agente (recogida de botiquines) como linea base previa a experimentos propios.
- Pruebas de infraestructura de RL: validar la integracion Sample-Factory + Hugging Face Hub en pipelines de entrenamiento y despliegue en un entorno real.

## Benchmarks y rendimiento

| Algoritmo | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 10,11 +/- 4,82 | no |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa 0,2 GB en disco y el agente es pequeno en comparacion con LLM, pero no se documenta el consumo real.
- GPU recomendadas: no disponibles; al ser un modelo ViZDoom, se ejecuta habitualmente en GPU consumer.
- Cabe en consumer GPU: no se especifica; por tamano del repositorio (0,2 GB) es previsible que quepa en GPUs consumer, aunque no hay confirmacion del autor.
- Opciones de despliegue: Sample-Factory con `sf_examples.vizdoom.enjoy_vizdoom`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sitmankong/rl_course_vizdoom_health_gathering_supreme (APPO) | no disponible | no aplica | mean_reward 10,11 +/- 4,82 en doom_health_gathering_supreme | no disponible | Hugging Face |
| Otros agentes APPO/Sample-Factory para ViZDoom | no disponible | no aplica | no disponible | no disponible | no disponible | 

No se dispone de datos verificados de modelos comparables para construir una comparativa numerica fiable.

## Limitaciones y advertencias

- Es un agente especifico del entorno `doom_health_gathering_supreme`: no generaliza fuera de ese escenario.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- El resultado declarado (mean_reward 10,11 +/- 4,82) esta marcado como `verified: false`; no hay verificacion independiente.
- No se documentan datos de entrenamiento, hiperparametros ni configuracion exacta, lo que dificulta la reproducibilidad completa.
- No es un modelo de lenguaje: carece de capacidades de generacion, multilingues o de razonamiento simbolico fuera del entorno RL.
- La informacion publicada es escasa (0 descargas, 0 likes); no hay evidencia de validacion por pares ni de mantenimiento.
- Riesgo de alucinacion no aplica; el riesgo relevante es el rendimiento insuficiente o inestable en el entorno si se cambia la configuracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sitmankong/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (repositorio): https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Documentacion de integracion Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
- Escenario ViZDoom health gathering supreme: no disponible como enlace explicito en la informacion proporcionada
