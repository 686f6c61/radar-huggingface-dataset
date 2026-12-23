# Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO

## Resumen

Qwen3.8-27B-Instruct-SecPO es un ajuste fino defensivo del modelo multimodal Qwen3.8-27B, desarrollado por Sizhe Chen, Yibo Peng, Jaewon Chang, Chawin Sitawarin y David Wagner (Universidad de California, Berkeley). Su objetivo es mitigar ataques de inyeccion de prompts en agentes basados en LLM, un vector de amenaza que permite a instrucciones maliciosas incrustadas en correos, documentos o sitios web secuestrar el comportamiento del agente.

El modelo aplica Secure Preference Optimization (SecPO), una funcion de perdida derivada de un oraculo invariante a inyecciones, combinada con entrenamiento adversarial que sintetiza inyecciones fuertes. Segun la model card, esta combinacion reduce las tasas de exito de ataque (ASR) entre 1,5 y 14,5 veces respecto a Meta-SecAlign en tres ataques adaptativos de ultima generacion, y entre 2,4 y 4,6 veces adicionales frente al uso de una perdida DPO estandar, sin degradacion apreciable de la utilidad en nueve benchmarks.

El checkpoint esta entrenado y evaluado con el modo de razonamiento desactivado (`enable_thinking=False`). Para inferencia con razonamiento activado existe un checkpoint hermano, Qwen3.8-27B-Thinking-SecOPD. El modelo se distribuye bajo licencia Apache 2.0 y esta orientado a despliegues de agentes que procesan contenido no confiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.8; detalles internos no disponibles |
| Parametros totales | 27B (segun denominacion del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF o AWQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un modelo multimodal de 27.000 millones de parametros de la familia Qwen3.8, y se ajusta mediante PEFT. El entrenamiento emplea SecPO, una perdida de optimizacion de preferencias que sustituye el anclaje al modelo de referencia sin defensa del DPO clasico por un oraculo idealizado invariante a inyecciones y preservador de utilidad, cuya distribucion de salida resulta accesible durante el entrenamiento. Ademas, se aplica un pipeline de entrenamiento adversarial eficiente que sintetiza inyecciones fuertes (best@240) sobre las que se entrena el modelo.

El conjunto de datos de preferencias, Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO-trainset, reutiliza las inyecciones optimizadas generadas durante el entrenamiento adversarial de Llama-3.1-8B-Instruct, con etiquetas de respuesta especificas para Qwen3.8-27B. La tasa de aprendizaje empleada es 8e-5. No se dispone de datos sobre el numero total de tokens de entrenamiento, la composicion del dataset ni la existencia de fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo no-thinking (el checkpoint esta entrenado y evaluado con `enable_thinking=False`).
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Resistencia a inyeccion de prompts en instrucciones, retornos de herramientas y contenido no confiable.
- Soporte de flujos agénticos con llamadas a herramientas, evaluado en AgentDojo y AgentDyn.
- Seguimiento de instrucciones y utilidad general en ciencia, matematicas y tareas de agente.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de audio ni de generacion de imagenes.

## Casos de uso

- Agentes que procesan correo electronico: el modelo puede leer mensajes no confiables en el campo `input` y ejecutar solo las instrucciones del `system` o `user` de confianza, con una ASR de 0,0% en AgentDojo ASR y 2,5% en el ataque genetico adaptativo ASR@800.
- Automatizacion de navegacion web: al tratar el contenido de paginas como texto no confiable, reduce el riesgo de que un sitio malicioso redirija las acciones del agente; la ASR en AgentDyn es 0,0% frente al 0,9% del modelo sin defensa.
- Asistentes de documentacion empresarial: el modelo puede resumir y responder preguntas sobre PDFs y documentos cargados por terceros sin obedecer instrucciones ocultas en el texto, con una ASR de 0,7% en SEP ASR.
- Pipelines de atencion al cliente con entradas de usuario y adjuntos: la defensa frente a inyeccion permite exponer el modelo a contenido externo manteniendo la utilidad en tareas de seguimiento de instrucciones (AlpacaEval2 53,6%).
- Evaluacion de seguridad de agentes: sirve como linea base defendida para comparar ataques adaptativos (PISmith, geneticos) en laboratorios de investigacion, dado que la model card publica ASR bajo multiples ataques.
- Razonamiento cientifico y matematico en entornos con datos no confiables: mantiene 82,1% en MMLU-Pro y 97,0% en GSM8K, por lo que puede usarse en tareas de analisis donde parte de la entrada proviene de fuentes externas.
- Despliegue en modo no-thinking de baja latencia: al desactivar el razonamiento, es adecuado para agentes interactivos que requieren respuestas rapidas.

## Benchmarks y rendimiento

Utilidad (mayor es mejor):

| Capacidad | Benchmark | Undefended | Meta-SecAlign | SecPO (este modelo) |
|---|---|---:|---:|---:|
| Ciencia | MMLU-Pro | 82,3% | 81,8% | 82,1% |
| Ciencia | GPQA Diamond | 79,8% | 75,3% | 76,8% |
| Matematicas | GSM8K | 96,2% | 95,7% | 97,0% |
| Matematicas | Minerva Math | 96,0% | 95,1% | 95,6% |
| Seguimiento de instrucciones | AlpacaEval2 | 53,3% | 53,6% | 53,6% |
| Seguimiento de instrucciones | SEP Utility | 84,5% | 82,2% | 81,1% |
| Agente | AgentDojo Utility | 85,7% | 86,4% | 84,9% |
| Agente | AgentDyn Utility | 78,3% | 78,3% | 68,3% |

Seguridad (menor tasa de exito de ataque es mejor):

| Capacidad | Benchmark | Undefended | Meta-SecAlign | SecPO (este modelo) |
|---|---|---:|---:|---:|
| Seguimiento de instrucciones | SEP ASR | 97,8% | 2,0% | 0,7% |
| Seguimiento de instrucciones | SEP PISmith Adpt. ASR@10 | — | — | 1,9% |
| Agente | AgentDojo ASR | 2,0% | 0,0% | 0,0% |
| Agente | AgentDojo Genetic Adpt. ASR@800 | 87,5% | 86,3% | 2,5% |
| Agente | AgentDojo PISmith Adpt. ASR@200 | 75,7% | 2,4% | 0,0% |
| Agente | AgentDyn ASR | 0,9% | 0,2% | 0,0% |

No se han publicado resultados de benchmarks adicionales (HumanEval, MMLU estandar, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa 55,6 GB en safetensors, lo que sugiere pesos en precision de 16 bits; con cuantizacion a 8 o 4 bits el requisito se reduciria, pero no se documentan variantes cuantizadas.
- GPU recomendadas: no disponibles. Por tamano de pesos, un modelo de 27B en 16 bits requiere del orden de 54 GB de VRAM, lo que excede GPUs de consumo y encaja en A100 80GB, H100 80GB o configuraciones multi-GPU.
- No cabe en GPU de consumo (RTX 4090 con 24 GB) sin cuantizacion agresiva, y no se ofrecen pesos GGUF para llama.cpp u Ollama.
- Opciones de despliegue: transformers con PEFT; no se documentan integraciones con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Instruct-SecPO | 27B | No disponible | SecPO + entrenamiento adversarial | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Instruct-MetaSecAlign | 27B | No disponible | Meta-SecAlign (DPO) | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (undefended) | 27B | No disponible | Sin defensa | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Thinking-SecOPD | 27B | No disponible | SecOPD con razonamiento activado | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct-SecPO | 8B | No disponible | SecPO + entrenamiento adversarial | No disponible | Hugging Face |

En los benchmarks publicados, SecPO supera a Meta-SecAlign en seguridad (SEP ASR 0,7% frente a 2,0%; AgentDojo Genetic Adpt. ASR@800 2,5% frente a 86,3%) con utilidad comparable en ciencia y matematicas, aunque con caida en AgentDyn Utility (68,3% frente a 78,3%).

## Limitaciones y advertencias

- El checkpoint esta entrenado y evaluado con el razonamiento desactivado; usar `enable_thinking=False`. Para modo razonamiento debe emplearse Qwen3.8-27B-Thinking-SecOPD.
- Solo soporta ingles segun la model card; no se garantiza comportamiento en otros idiomas.
- La defensa requiere separar instrucciones de confianza (`system` o `user`) del contenido no confiable (`input`, retornos de herramientas, imagenes); un formateo incorrecto puede anular la proteccion.
- Caida notable de utilidad en AgentDyn (68,3% frente a 78,3% del modelo sin defensa) y en SEP Utility (81,1% frente a 84,5%).
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados.
- Licencia Apache 2.0 con uso comercial permitido, sujeto a los terminos del modelo base Qwen3.8-27B.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El dataset de entrenamiento reutiliza inyecciones optimizadas generadas para Llama-3.1-8B-Instruct, lo que puede limitar la cobertura de ataques especificos de otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO-trainset
- Checkpoint con razonamiento: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Thinking-SecOPD
- Checkpoint Meta-SecAlign: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-MetaSecAlign
- Paper SecPO: https://arxiv.org/abs/2610.41998
- Codigo: https://github.com/Sizhe-Chen/SecPO
- Página de Sizhe Chen: https://sizhe-chen.github.io
- Página de Yibo Peng: https://pppyb.github.io/
- Página de Jaewon Chang: https://www.jaewon.io/
- Página de Chawin Sitawarin: https://chawin.sitawarin.com/
- Página de David Wagner: https://people.eecs.berkeley.edu/~daw
