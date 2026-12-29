# richrast/AML-verl_agent_webshop_qwen25_15b-continuousTS_temp0_paired_eval1_r8_prompt_adaptiv-2e4a5e4b5513

## Resumen

Este repositorio de Hugging Face, publicado por el usuario richrast, contiene un checkpoint de un modelo derivado de Qwen 2.5 1.5B entrenado en el marco del proyecto AML con VERL para la tarea de agente en WebShop. Segun el identificador del repositorio, se trata de una ejecucion experimental con temperatura 0, evaluacion emparejada y un prompt adaptativo, cuyo proposito es el entrenamiento y evaluacion de politicas de agente mediante aprendizaje por refuerzo sobre entornos de compra simulados.

El modelo parte de la familia Qwen 2.5 1.5B, una arquitectura transformer densa de 1.500 millones de parametros, y se ha ajustado con el framework VERL (Volcano Engine Reinforcement Learning) para la libreria de agentes AML. El objetivo es que la politica aprendida sea capaz de interactuar con el entorno WebShop, un benchmark de compras web en el que el agente debe navegar por un catalogo, buscar productos y completar una compra bajo instrucciones en lenguaje natural.

Su relevancia es experimental: el repositorio no publica ficha de modelo, licencia ni datos de evaluacion, y su tamano de 117,7 GB indica que almacena checkpoints de entrenamiento completos (estado del optimizador, ruedas de pesos multiples) mas que un unico conjunto de pesos de inferencia. Por tanto, debe tratarse como un artefacto de investigacion reproducible, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen 2.5 1.5B) |
| Parametros totales | Aproximadamente 1.500 millones (segun el identificador del modelo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | No disponible en la informacion proporcionada |
| Formato de pesos | No disponible en la informacion proporcionada (el repositorio pesa 117,7 GB, compatible con checkpoints de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer denso de la familia Qwen 2.5 con 1.500 millones de parametros, orientado a generacion de texto y a instrucciones. El identificador del repositorio indica que el modelo ha sido entrenado con VERL, el framework de aprendizaje por refuerzo de codigo abierto de Volcano Engine, integrado en el proyecto AML (Agent Modeling Library) para politicas de agente.

La nomenclatura del repositorio describe el regimen de entrenamiento: `agent_webshop` indica el entorno WebShop, `continuousTS` y `temp0` apuntan a un muestreo continuo con temperatura 0, `paired_eval1` sugiere evaluacion emparejada, `r8` podria corresponder a un numero de rollouts o muestras por prompt y `prompt_adaptiv` a un esquema de prompt adaptativo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF, DPO o solo optimizacion por refuerzo con recompensas del entorno. Tampoco hay datos sobre innovaciones tecnicas adicionales.

## Capacidades

- Interaccion con el entorno WebShop: navegacion por catalogo, busqueda y seleccion de productos mediante acciones discretas.
- Generacion de texto y seguimiento de instrucciones heredados del modelo base Qwen 2.5 1.5B.
- Ejecucion de politicas de agente de multiples pasos en un entorno simulado de compras.
- Prompt adaptativo, segun el identificador del repositorio, orientado a la tarea de compra.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento (etiquetas think): no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; la base Qwen 2.5 1.5B es un modelo de texto.

## Casos de uso

- Investigacion en aprendizaje por refuerzo de agentes: el checkpoint permite reproducir o continuar experimentos de VERL sobre WebShop con la configuracion exacta descrita en el identificador del repositorio.
- Evaluacion de politicas de agente en entornos simulados de compra: sirve para medir tasas de exito, pasos hasta la compra y comportamiento de la politica bajo distintas condiciones de muestreo.
- Estudio de sensibilidad a la temperatura y al prompt: el etiquetado `temp0` y `prompt_adaptiv` permite analizar como afecta el muestreo y la formulacion del prompt al rendimiento del agente.
- Linea base para comparativas de algoritmo: al estar entrenado con VERL, puede usarse como referencia frente a otras politicas entrenadas con el mismo entorno y presupuesto de computo.
- Analisis de robustez de agentes en tareas de compra: permite inspeccionar fallos de busqueda, errores de seleccion y bucles de accion en un entorno controlado.
- Reutilizacion como inicializacion para ajuste fino adicional: los pesos de un agente entrenado en WebShop pueden servir de punto de partida para tareas relacionadas de navegacion web o de seleccion de productos en entornos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un transformer denso de 1.500 millones de parametros se situa aproximadamente entre 3 y 4 GB en FP16/BF16 y en torno a 1 a 1,5 GB en cuantizacion de 4 bits, cifras orientativas de la familia base y no verificadas para este checkpoint.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: previsiblemente si en tarjetas con 6 GB o mas de VRAM en 4 bits, aunque no hay datos publicados para este artefacto concreto.
- Opciones de despliegue: no disponibles en la informacion proporcionada; el formato de pesos no se especifica, lo que impide confirmar compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: el repositorio ocupa 117,7 GB, muy por encima del tamano de los pesos inferidos, lo que sugiere la presencia de checkpoints de entrenamiento e historial de optimizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (AML-verl_agent_webshop_qwen25_15b) | Aproximadamente 1.500 millones | No disponible | No disponible | Repositorio publico de Hugging Face, 0 descargas, 12 likes |
| Qwen 2.5 1.5B base | 1.500 millones | No disponible en la informacion | No disponible en la informacion | Repositorio publico de la familia Qwen 2.5 |
| Otros checkpoints de agente WebShop | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base de la misma familia, ya que no se han identificado en la informacion proporcionada alternativas concretas de la misma tarea con datos verificables.

## Limitaciones y advertencias

- El repositorio no incluye ficha de modelo, licencia ni idiomas declarados: el uso comercial no esta acreditado y requiere contacto con el autor.
- El identificador sugiere un ajuste especifico para WebShop; el comportamiento fuera de ese entorno no esta documentado.
- El regimen `temp0` reduce la diversidad de las respuestas, lo que puede degradar la exploracion en tareas abiertas.
- El tamano del repositorio (117,7 GB) sugiere checkpoints de entrenamiento con estado del optimizador, no un paquete listo para inferencia.
- Al no publicarse benchmarks, no existen garantias cuantitativas de rendimiento frente al modelo base.
- Riesgo de alucinacion y de acciones erroneas en el entorno: heredado del modelo base de 1.500 millones de parametros, cuya capacidad de razonamiento de multiples pasos es limitada.
- Sesgos potenciales heredados del corpus de preentrenamiento de Qwen 2.5: no documentados en este repositorio.
- Cero descargas registradas y fecha de creacion reciente (2026-12-28): el artefacto no ha sido validado por la comunidad.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/richrast/AML-verl_agent_webshop_qwen25_15b-continuousTS_temp0_paired_eval1_r8_prompt_adaptiv-2e4a5e4b5513
