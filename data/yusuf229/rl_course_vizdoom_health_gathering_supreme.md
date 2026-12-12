# yusuf229/rl_course_vizdoom_health_gathering_supreme

## Resumen

Este repositorio contiene un agente de aprendizaje por refuerzo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario yusuf229 en el contexto de un curso de reinforcement learning, y se distribuye a traves de Sample-Factory 2.0, la libreria de entrenamiento de agentes RL asincronos desarrollada por Alex Petrenko. No es un modelo de lenguaje: es una politica neuronal que juega a un escenario de Doom en primera persona cuyo objetivo es recoger botiquines para mantener la salud mientras esquiva ataques.

La relevancia de este tipo de artefactos es fundamentalmente didactica y de investigacion: sirve como referencia reproducible de un agente APPO en un entorno de control visual con recompensa dispersa. El escenario `health_gathering_supreme` se considera un benchmark clasico de ViZDoom por su dificultad (mapa grande, enemigos que reducen salud y botiquines dispersos).

El repositorio pesa 0,1 GB, no tiene descargas ni likes, y la model card no incluye informacion sobre licencia, idiomas ni arquitectura de red mas alla del algoritmo. Los unicos datos cuantitativos declarados son la recompensa media obtenida: 16,78 +/- 4,76.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional + politica/critica (APPO, Sample-Factory 2.0); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | pesos de Sample-Factory (checkpoint); no se especifica safetensors ni GGUF |
| Entorno de entrenamiento | `doom_health_gathering_supreme` (ViZDoom) |
| Algoritmo | APPO |
| Recompensa media | 16,78 +/- 4,76 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asincrona de PPO implementada en Sample-Factory que desacopla los workers de recogida de experiencia de los workers de calculo de gradientes, permitiendo un uso mas eficiente de CPU y GPU en entornos con paso de simulacion costoso. La politica consume observaciones visuales del entorno ViZDoom (frames en primera persona) y produce acciones discretas de movimiento y disparo. La model card no detalla el numero de capas, canales ni el tamano del estado latente, por lo que esos datos deben consultarse en el checkpoint descargado.

No se especifica en la informacion disponible el numero de pasos de entorno, la composicion del dataset (aqui la "experiencia" se genera por interaccion, no por un corpus fijo), ni si se aplicaron tecnicas adicionales como curiosidad intrinseca, normalizacion de recompensa o aumentos de datos. Tampoco se indica la semilla ni el numero de ejecuciones que respaldan la recompensa reportada. La unica innovacion tecnica implicita es el propio APPO y el uso de Sample-Factory 2.0 para el pipeline de entrenamiento y publicacion en Hugging Face.

## Capacidades

- Control de agente en un entorno 3D en primera persona (ViZDoom) a partir de observaciones visuales.
- Navegacion y recogida de objetos (botiquines) con recompensa dispersa.
- Evasion de ataques de enemigos para preservar la salud.
- Politica entrenada especificamente para el escenario `doom_health_gathering_supreme`; no generaliza a otros mapas o juegos sin reentrenamiento.
- Reanudacion del entrenamiento desde el checkpoint publicado (flag `--restart_behavior=resume`).
- Carga y publicacion via el modulo `sample_factory.huggingface.load_from_hub`.
- No soporta tool calling, function calling, agentes multi-paso linguisticos, vision general, audio ni capacidades multilingues.

## Casos de uso

- Docencia en cursos de reinforcement learning: el checkpoint sirve como ejemplo reproducible de un agente APPO entrenado en ViZDoom; los alumnos pueden cargarlo con `load_from_hub` y ejecutar el script `enjoy` para observar la politica en accion.
- Investigacion en recompensa dispersa: el escenario `health_gathering_supreme` es un caso de estudio de exploracion; este agente puede usarse como linea base al comparar tecnicas de exploracion (curiosidad, RND, etc.).
- Reentrenamiento y fine-tuning: al permitir `--restart_behavior=resume`, se puede continuar el entrenamiento con hiperparametros distintos y medir el impacto en la recompensa media.
- Benchmarking de algoritmos RL: sirve como referencia APPO frente a PPO, A2C u otros algoritmos en el mismo entorno.
- Pruebas de infraestructura de entrenamiento asincrono: util para validar pipelines de Sample-Factory en clusters con muchos workers de CPU.
- Reproducibilidad de experimentos: al estar publicado en el Hub con un identificador estable, permite replicar resultados en articulos o informes docentes.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 16,78 +/- 4,76 |

No se han publicado en la informacion disponible otros benchmarks, comparaciones con lineas base ni curvas de aprendizaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB) y la naturaleza del entorno (ViZDoom), la inferencia es ligera y probablemente cabe en GPUs de consumo, pero no se aporta cifra concreta.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: probablemente si, dado el tamano del checkpoint, aunque no se confirma.
- Opciones de despliegue: Sample-Factory 2.0 (scripts `enjoy` y `train`); no se contemplan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre otros checkpoints APPO publicados para el mismo entorno en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Cualitativamente, podria compararse con otros agentes ViZDoom de Sample-Factory, pero se requeriria buscar sus model cards y recompensas medias, dato que no se ha facilitado.

| Modelo | Algoritmo | Entorno | Recompensa media | Licencia |
|---|---|---|---|---|
| yusuf229/rl_course_vizdoom_health_gathering_supreme | APPO | doom_health_gathering_supreme | 16,78 +/- 4,76 | no disponible |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.
- La politica esta especializada en un unico escenario de ViZDoom; no se espera generalizacion a otros mapas, juegos o tareas.
- La recompensa media declarada (16,78 +/- 4,76) no esta verificada (`verified: false`) y no se indica el numero de episodios ni la semilla.
- La licencia no esta especificada, lo que impide confirmar si el uso comercial esta permitido. Antes de reutilizarlo en produccion, conviene contactar con el autor.
- No se documentan sesgos, pero al ser un agente RL en un videojuego, hereda las dinamicas del simulador y no plantea riesgos de sesgo linguistico o social.
- Riesgo de sobreajuste al escenario y a la configuracion de entrenamiento; cambios en la version de ViZDoom o de Sample-Factory pueden alterar el comportamiento.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de validacion por parte de la comunidad.
- No se aportan curvas de aprendizaje ni analisis de varianza entre semillas, lo que limita la interpretacion del resultado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yusuf229/rl_course_vizdoom_health_gathering_supreme
- Repositorio de Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Guia de integracion con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
- Entorno ViZDoom (referencia del escenario `health_gathering_supreme`): no disponible en la informacion proporcionada.
