# yujin-choi/rl_course_vizdoom_health_gathering_supreme

## Resumen

Este repositorio contiene un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario yujin-choi como material didactico de un curso de reinforcement learning, y se apoya en Sample-Factory 2.0, la libreria de referencia de alex-petrenko para entrenamiento asincrono de agentes en entornos complejos. No se trata de un modelo de lenguaje: es una politica neuronal que juega a un escenario de ViZDoom orientado a la recoleccion de botiquines mientras esquiva ataques.

El interes practico es acotado: sirve como ejemplo reproducible de como empaquetar y distribuir un checkpoint de RL en Hugging Face mediante el flujo `load_from_hub` de Sample-Factory, y como referencia de rendimiento base en un entorno de dificultad "supreme". El autor declara una recompensa media de 12,24 +/- 5,21 en la metrica `mean_reward`, sin verificacion externa.

El repositorio ocupa 0,1 GB, no tiene descargas ni likes registrados, y no incluye informacion sobre licencia, idiomas ni composicion del dataset de entrenamiento mas alla del nombre del entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional + politica/critica para RL (algoritmo APPO sobre Sample-Factory 2.0); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint en formato nativo de Sample-Factory) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint de Sample-Factory (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asincrona de PPO implementada en Sample-Factory que desacopla la recoleccion de experiencia (workers) del calculo de gradientes (learner). La politica procesa observaciones visuales del entorno ViZDoom `health_gathering_supreme` y produce acciones discretas. No se dispone de informacion sobre el numero de parametros, la arquitectura exacta de la red (canales, capas, tamaños de capa oculta) ni el numero total de pasos de entorno empleados en el entrenamiento, mas alla de que el autor sugiere reanudar con `--train_for_env_steps=10000000000` si se quiere continuar.

El entorno `doom_health_gathering_supreme` es un escenario de ViZDoom en el que el agente debe recoger botiquines mientras recibe dano de proyectiles enemigos; la dificultad "supreme" implica una presion de dano elevada. No se documenta si hubo ajuste de hiperparametros, curriculum, recompensas shaping adicionales ni tecnicas de aumento de datos. No hay informacion sobre composicion del dataset (aqui el "dataset" es el propio entorno simulado).

## Capacidades

- Control de agente en un entorno visual 3D de ViZDoom (`health_gathering_supreme`).
- Toma de decisiones en tiempo real a partir de observaciones de pixeles.
- Politica entrenada especificamente para maximizar la recompensa del escenario de recogida de botiquines bajo fuego enemigo.
- Reanudacion de entrenamiento mediante `--restart_behavior=resume` en Sample-Factory.
- Carga y publicacion en Hugging Face mediante `sample_factory.huggingface.load_from_hub` y el flag `--push_to_hub`.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues ni modos de razonamiento extendido: no es un modelo de lenguaje.

## Casos de uso

- Docencia de reinforcement learning: el checkpoint sirve como ejemplo funcional de un agente APPO en un entorno ViZDoom, util para que estudiantes comparen curvas de entrenamiento y ajusten hiperparametros sobre una base ya entrenada.
- Reproduccion de experimentos: permite cargar el modelo con `load_from_hub` y ejecutar el script `enjoy` para verificar el rendimiento declarado (12,24 +/- 5,21 de recompensa media) sin reentrenar desde cero.
- Punto de partida para fine-tuning: reanudar el entrenamiento con `--restart_behavior=resume` y aumentar `--train_for_env_steps` para explorar si el agente mejora en el mismo escenario.
- Benchmark interno de Sample-Factory: usar el agente como referencia de rendimiento en `doom_health_gathering_supreme` dentro de pipelines de evaluacion de la libreria.
- Demostracion de despliegue en Hugging Face: ilustra el flujo completo de subida, descarga y ejecucion de un checkpoint de RL con la integracion oficial de Sample-Factory.
- Material para cursos o talleres: al ser un repo pequeno (0,1 GB) y con instrucciones explicitas de descarga y ejecucion, encaja en sesiones practicas de laboratorio sin infraestructura pesada.
- Investigacion sobre robustez en entornos con dano: el escenario "supreme" permite estudiar politicas que priorizan supervivencia y recogida de recursos bajo presion, aunque el alcance queda limitado a este entorno concreto.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 12,24 +/- 5,21 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0,1 GB, por lo que el checkpoint es pequeno y probablemente cabe en GPUs de consumo, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano del repo es plausible en RTX 3060 o superiores, pero no hay dato oficial.
- Opciones de despliegue: Sample-Factory 2.0 (scripts `enjoy` y `train`), con soporte de carga desde Hugging Face mediante `load_from_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otros checkpoints comparables publicados por el mismo autor o en el mismo entorno con los que establecer una comparacion de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling ni agentes multi-paso.
- Uso restringido al entorno `doom_health_gathering_supreme`; no es transferible a otras tareas sin reentrenamiento.
- Licencia no especificada: no se puede asumir uso comercial permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Rendimiento declarado no verificado (`verified: false`); la recompensa media de 12,24 +/- 5,21 tiene una desviacion estandar alta (5,21), lo que sugiere variabilidad considerable entre episodios.
- Sin informacion sobre sesgos, alucinacion (no aplica en el sentido habitual) ni limitaciones de contexto o idioma, al no ser un modelo generativo.
- Repositorio sin descargas ni likes y creado en una fecha futura (2026-12-03), lo que sugiere que puede tratarse de un artefacto de curso o de un repo de prueba; conviene validar su procedencia antes de reutilizarlo.
- No se documenta la version exacta de Sample-Factory ni las dependencias, por lo que la reproducibilidad puede requerir ajustes.

## Enlaces

- Hugging Face: https://huggingface.co/yujin-choi/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (GitHub): https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Guia de integracion con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
