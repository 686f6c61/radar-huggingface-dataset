# Papajams/vrpo-liarsdice2d5f-checkpoint

## Resumen

Este repositorio no contiene un modelo de lenguaje generativo, sino un checkpoint de PyTorch de una política entrenada con refuerzo (RL) para el juego de información imperfecta Liar's Dice en su variante 2D5F (dos dados, cinco caras). Lo publica el usuario Papajams como artefacto de reproducción del artículo arXiv 2605.19235, titulado "GAE Falls Short in Imperfect-Information Self-Play Reinforcement Learning", en el marco de un hackathon de reproducción de NeurIPS 2026 en la categoría de entornos RL. El algoritmo empleado es VRPO, entrenado con el stack MARVEL de los autores del paper, y el artefacto corresponde a la iteración 2000 con semilla 0.

El interés del checkpoint es acotado y muy específico: sirve como evidencia de que una política entrenada con VRPO alcanza una exploitability exacta de 0,0994 en Liar's Dice 2D5F, frente a 0,1178 de una comparativa IPPO y 0,8906 de una política uniforme sobre acciones legales. No es un modelo utilizable para generación de texto, código ni ninguna tarea de NLP: es un artefacto de investigación en RL multiagente. El propio autor advierte que no constituye una entrada compliant al premio del hackathon, ya que no se ha medido la recompensa base frente a entrenada sobre las tareas empaquetadas de OpenEnv.

El tamaño del repositorio es de 0,1 GB y el fichero de checkpoint (`ckpt_2000.pt`) ocupa 50.222.027 bytes. La licencia y los idiomas no están declarados. La relevancia actual deriva del debate sobre el papel de GAE (Generalized Advantage Estimation) en el autoaprendizaje con información imperfecta, no de capacidades de modelo fundacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política/valor para RL (config `v1.3`), no disponible el detalle de capas |
| Parametros totales | no disponible (el checkpoint incluye política, crítico y estado del optimizador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el estado del juego 2D5F es acotado) |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante PyTorch, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch, contenedor zip con `agent_resume_state_dict`, crítico, optimizador, contadores de iteración y `train_config`) |

## Arquitectura y entrenamiento

El artefacto es un checkpoint de una política entrenada con VRPO (algoritmo propuesto en el artículo de referencia) sobre el juego Liar's Dice 2D5F, un juego de información imperfecta con dos dados de cinco caras. El `train_config` observado incluye `game_name=liarsdice2d5f`, `algo_name=vrpo`, arquitectura `v1.3` y `exact_exploitability` como rutina de evaluación. El entrenamiento se realizó con el stack MARVEL de los autores, no mediante un servidor OpenEnv, según declara explícitamente la model card. La semilla de reproducción es 0 y el checkpoint corresponde a la iteración 2000.

No se especifican en la información disponible el número de tokens (no aplica), la composición del dataset (el entorno genera episodios de autoaprendizaje) ni detalles de RLHF/DPO. La innovación técnica que motiva el artefacto es el cuestionamiento de GAE en autoaprendizaje con información imperfecta, evaluado mediante exploitability exacta en lugar de recompensa de episodio, lo que actúa como control anti-reward-hacking. El SHA-256 del checkpoint, troceado en la model card, es `dd43d7bc f04e4a60 96a4d502 86a12bb9 ec6f8011 8112e3ce e1fd36a3 eab311d4`.

## Capacidades

- Jugar Liar's Dice 2D5F como política entrenada, con evaluación mediante exploitability exacta.
- Servir como referencia de reproducibilidad para el artículo arXiv 2605.19235 (semilla 0, iteración 2000).
- Permitir comparación algorítmica frente a IPPO y frente a una política uniforme sobre acciones legales.
- Actuar como base para verificaciones de reward-hacking mediante replay determinista y exploitability exacta.
- No soporta tool calling ni function calling.
- No soporta agentes multi-step en el sentido de LLM; el "agente" es la política del juego.
- No tiene capacidades multilingües ni procesamiento de lenguaje natural.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reproducción de resultados de investigación: cargar `ckpt_2000.pt` con la clase de modelo MARVEL y evaluar sobre las tareas held-out empaquetadas en `Papajams/liarsdice-openenv` para verificar la exploitability reportada de 0,0994.
- Comparación de algoritmos de RL: usar el checkpoint VRPO como referencia frente a la ejecución IPPO (0,1178) para estudiar el impacto de GAE en información imperfecta.
- Auditoría anti-reward-hacking: emplear el evaluador de exploitability exacta incluido en el dataset OpenEnv para validar que la política no explota la función de recompensa.
- Docencia en RL multiagente: ilustrar autoaprendizaje en juegos de información imperfecta con un artefacto pequeño (50 MB) y verificable por hash.
- Validación de pipelines de reproducción: comprobar que el servidor OpenEnv y el verificador de replay determinista reproducen episodios coherentes con el checkpoint.
- Base para experimentos de post-entrenamiento: partir de esta política para lanzar runs adicionales a través del servidor OpenEnv y medir la recompensa base frente a entrenada, paso pendiente según el autor.
- Estudio de robustez de políticas: analizar la brecha entre recompensa de episodio y exploitability exacta en un juego de dos dados y cinco caras.

## Benchmarks y rendimiento

| Política | Exploitability exacta (iteración 2000) |
|---|---:|
| VRPO checkpoint | 0,09944040497167361 |
| IPPO comparativa | 0,11779644605657283 |
| Baseline uniforme sobre acciones legales (evaluador independiente) | 0,890597630829 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de NLP en la información disponible, ya que el artefacto no es un modelo de lenguaje. El autor advierte que el baseline uniforme no equivale a una red neuronal inicializada aleatoriamente, por lo que la tabla evidencia calidad de política entrenada y potencial anti-reward-hacking, no una comparación completa base-entrenado.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para cargar el checkpoint (50 MB) y ejecutar inferencia de la política; el estado del optimizador incluido eleva el uso en memoria durante reanudación de entrenamiento.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también CPU para inferencia.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: carga directa con PyTorch y la clase de modelo MARVEL; servidor OpenEnv y Dockerfile incluidos en el dataset `Papajams/liarsdice-openenv`; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de artefacto).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Artefacto | Algoritmo | Juego | Exploitability exacta | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Papajams/vrpo-liarsdice2d5f-checkpoint | VRPO | Liar's Dice 2D5F | 0,0994 | no disponible | Hugging Face |
| Ejecución IPPO de referencia (mismo paper) | IPPO | Liar's Dice 2D5F | 0,1178 | no disponible | referenciada en model card |
| Baseline uniforme sobre acciones legales | — | Liar's Dice 2D5F | 0,8906 | no disponible | evaluador independiente |

No se dispone de comparación con otros checkpoints de RL publicados para el mismo juego en la información proporcionada.

## Limitaciones y advertencias

- No es una entrada compliant al premio del hackathon: falta medir recompensa base frente a entrenada sobre las tareas OpenEnv empaquetadas, con semillas, modo de oponente e intervalos de confianza.
- El checkpoint se produjo con el stack MARVEL, no mediante un run de post-entrenamiento lanzado a través del servidor OpenEnv, lo que el autor señala como posible requisito de cumplimiento estricto.
- La comparación con baseline uniforme no sustituye a una comparación base-entrenado con red inicializada aleatoriamente.
- Licencia no declarada: no se puede asumir uso comercial permitido.
- Riesgo de sobreajuste al juego y variante concretos (Liar's Dice 2D5F); no generaliza a otros juegos ni a tareas de NLP.
- Riesgo de alucinación no aplica; el riesgo análogo es reward-hacking, mitigado parcialmente por exploitability exacta y replay determinista.
- El checkpoint incluye estado del optimizador y contadores, por lo que su uso como política de inferencia requiere extraer únicamente `agent_resume_state_dict`.
- No hay información sobre sesgos, idiomas ni restricciones adicionales de uso.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Papajams/vrpo-liarsdice2d5f-checkpoint
- Dataset OpenEnv asociado: https://huggingface.co/datasets/Papajams/liarsdice-openenv
- Artículo de referencia: arXiv 2605.19235, "GAE Falls Short in Imperfect-Information Self-Play Reinforcement Learning"
