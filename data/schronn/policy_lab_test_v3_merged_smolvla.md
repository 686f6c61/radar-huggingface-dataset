# schronn/policy_lab_test_v3_merged_smolvla

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) disenado para control de robots, desarrollado originalmente por Hugging Face y publicado con el paper arXiv:2506.01844. La variante aqui descrita es un fine-tuning realizado por el usuario `schronn` sobre el checkpoint base `lerobot/smolvla_base`, entrenado con el dataset `schronn/lab_test_v3_merged` y empaquetado en el formato de la libreria LeRobot. Con 450 millones de parametros, el modelo busca ofrecer un equilibrio entre capacidad de generalizacion visomotora y coste computacional reducido, permitiendo su despliegue en hardware de consumo.

El modelo resuelve el problema de mapear observaciones visuales y comandos en lenguaje natural a acciones motoras de bajo nivel, lo que lo hace adecuado para tareas de manipulacion robotica guiadas por instrucciones. Frente a VLA de mayor tamano, SmolVLA apuesta por una arquitectura mas ligera que mantiene un rendimiento competitivo en tareas de imitacion, a costa de una menor capacidad de razonamiento abstracto.

Esta ficha se refiere a un checkpoint concreto de fine-tuning, con solo 23 descargas y sin likes en el momento de la consulta, lo que sugiere un uso experimental o de laboratorio mas que un modelo de produccion consolidado. La informacion publica disponible es escasa y se limita a la model card generica de LeRobot y a los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) compacta, segun paper SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones para producir comandos motores a partir de imagenes y una instruccion textual. El paper de referencia (arXiv:2506.01844) describe un diseno compacto orientado a despliegue en hardware de consumo, aunque la model card de este checkpoint no detalla la composicion exacta de capas ni la innovacion arquitectonica concreta.

Este checkpoint concreto es un fine-tuning de `lerobot/smolvla_base` sobre el dataset `schronn/lab_test_v3_merged`, entrenado con la herramienta `lerobot-train`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card generica menciona comandos de entrenamiento con `--policy.type=act`, lo que sugiere que el flujo de LeRobot puede usar la politica ACT como referencia, pero no se confirma que este checkpoint use esa cabeza de accion.

## Capacidades

- Generacion de acciones motoras a partir de observaciones visuales e instrucciones en lenguaje natural.
- Control de robots manipuladores en tareas de imitacion (por ejemplo, el robot `so100_follower` mencionado en la model card).
- Integracion con el ecosistema LeRobot para entrenamiento, evaluacion y grabacion de episodios.
- Despliegue en hardware de consumo segun la descripcion del paper.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio adicional: no disponible.

## Casos de uso

- Manipulacion robotica guiada por lenguaje: el modelo recibe imagenes de la camara del robot y una instruccion textual, y emite acciones de bajo nivel para completar la tarea. Es adecuado por su tamano reducido, que permite ejecucion en tiempo real en estaciones de trabajo con GPU de consumo.
- Prototipado en laboratorio: investigadores pueden fine-tunear el checkpoint base con datasets propios usando `lerobot-train` y evaluar rapidamente con `lerobot-record`, como demuestra este mismo repositorio.
- Evaluacion de politicas de imitacion: el flujo de LeRobot permite grabar episodios de evaluacion (`--episodes=10`) y comparar el rendimiento del checkpoint frente a otras politicas.
- Educacion y docencia en robotica: al ser apache-2.0 y caber en hardware asequible, sirve para cursos practicos de aprendizaje por imitacion y VLA.
- Investigacion en generalizacion visomotora: permite estudiar como un VLA compacto se adapta a nuevos entornos de laboratorio con pocos datos.
- Despliegue en robots de bajo coste: la combinacion de 450 M de parametros y licencia permisiva facilita integrar el modelo en plataformas tipo SO-100 sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 M de parametros en safetensors (fp32) el peso ronda 1,8 GB, y en fp16/bf16 aproximadamente 0,9 GB, mas el coste del codificador visual y los buffers de inferencia.
- GPU recomendadas: no especificadas; por tamano, una GPU consumer con 8-16 GB de VRAM deberia ser suficiente para inferencia en fp16.
- Cabe en GPU consumer: si, segun la descripcion del paper de "consumer-grade hardware".
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| schronn/policy_lab_test_v3_merged_smolvla | 450 M | no disponible | no disponible | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas VLA de mayor tamano (p. ej. RT-2, OpenVLA) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: no aplica de forma directa a la generacion de acciones, pero el modelo puede producir acciones incorrectas o inseguras ante entradas fuera de distribucion.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; el dataset de entrenamiento es especifico de un laboratorio (`lab_test_v3_merged`), lo que limita la generalizacion.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento del fine-tuning.
- Caveat para produccion: checkpoint experimental con muy pocas descargas y sin validacion publica; no se recomienda su uso en entornos reales sin una evaluacion exhaustiva previa.
- No se documentan requisitos de seguridad fisica para el robot controlado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schronn/policy_lab_test_v3_merged_smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de entrenamiento LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/schronn/lab_test_v3_merged
