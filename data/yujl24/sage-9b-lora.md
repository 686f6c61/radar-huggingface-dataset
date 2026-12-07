# yujl24/SAGE-9B-LoRA

## Resumen

SAGE-9B-LoRA es un adaptador LoRA de tipo PEFT publicado por yujl24 que implementa los pesos del orquestador del trabajo "Skill-routed Agentic Delegation for Tool-integrated Visual Reasoning" (AAAI-27). El adaptador se monta sobre el modelo base Qwen/Qwen3.5-9B y su funcion es leer una pregunta visual, delegar el trabajo a un subagente que utiliza herramientas y sintetizar la evidencia devuelta. No se trata por tanto de un modelo completo, sino de un componente de orquestacion dentro de un pipeline agente.

El artefacto esta pensado para investigacion: el repositorio ocupa unos 0,3 GB y contiene unicamente los tensores del adaptador (adapter_model.safetensors) junto con las configuraciones de carga para PEFT y para el runtime de servicio SGLang. El checkpoint archivado se identifica como sft762 y el autor indica que la correspondencia entre ese checkpoint y las ocho ejecuciones de evaluacion que respaldan las medias reportadas sigue en curso.

Su relevancia es acotada pero especifica: documenta una estrategia de delegacion agente con enrutado por habilidades aplicada a razonamiento visual con herramientas, y publica las trayectorias de entrenamiento (SAGE-SFT-8K) junto con el codigo del experimento. La licencia es propia (sage-adapter-research-use), no estandar, y restringe el uso a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B; el adaptador cubre 248 modulos de proyeccion del backbone de lenguaje |
| Parametros totales | no disponible (el adaptador no declara recuento; el modelo base es de 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo distribuye safetensors en precision original del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | sage-adapter-research-use (license: other, con LICENSE.md propio); el modelo base Qwen se distribuye bajo Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), configuracion PEFT en adapter_config.json y variante adapter_config.sglang.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado sobre 248 modulos de proyeccion del backbone de lenguaje del modelo base Qwen/Qwen3.5-9B. La configuracion por defecto usa una expresion de objetivos archivada que cubre esos 248 modulos; para el lanzador SGLang archivado se proporciona una configuracion alternativa que emplea el ajuste all-linear del runtime de servicio. El autor verifica que las formas de los 248 pares de tensores del adaptador concuerdan con los modulos correspondientes de la arquitectura base.

El entrenamiento se realizo sobre el dataset yujl24/SAGE-SFT-8K, compuesto por trayectorias de entrenamiento del pipeline SAGE. El corpus incluye ejemplos de VisualProbe, y el autor senala que los creadores de Mini-o3 especifican uso exclusivamente de investigacion para modelos entrenados con sus datos. No se detallan en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La innovacion tecnica declarada es el esquema de delegacion agente con enrutado por habilidades: el orquestador no resuelve la pregunta visual directamente, sino que decide la delegacion a un subagente con herramientas y sintetiza la evidencia retornada; en los experimentos de la conferencia el subagente permanece congelado.

## Capacidades

- Orquestacion de razonamiento visual: recibe una pregunta sobre una imagen y coordina la resolucion mediante delegacion a un subagente.
- Delegacion a subagente con uso de herramientas (tool-integrated visual reasoning).
- Sintesis de evidencia devuelta por el subagente para producir la respuesta final.
- Enrutado por habilidades (skill routing) para seleccionar la estrategia de delegacion.
- Preguntas y respuestas visuales (pipeline declarado: visual-question-answering).
- Capacidades heredadas del modelo base Qwen3.5-9B en la medida en que el adaptador las preserve; no se documentan explicitamente en la informacion disponible.
- Soporte de tool calling, agentes multi-paso, modo thinking o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en agentes visuales: reproducir el pipeline SAGE cargando el modelo base Qwen3.5-9B y montando este adaptador como orquestador, con el subagente congelado tal como en los experimentos del paper.
- Evaluacion de esquemas de delegacion: comparar el enrutado por habilidades del orquestador frente a un orquestador monolitico sobre el mismo conjunto de preguntas visuales.
- Analisis de trayectorias SFT: usar el dataset SAGE-SFT-8K junto con el adaptador para estudiar como se distribuyen las decisiones de delegacion en funcion del tipo de pregunta.
- Prototipado de asistentes sobre documentos e imagenes: el orquestador puede integrarse en un flujo donde un subagente extrae informacion de capturas, diagramas o figuras y el adaptador compone la respuesta final.
- Servicio con SGLang: desplegar el adaptador mediante la configuracion adapter_config.sglang.json en un servidor SGLang para experimentar con la carga all-linear en un entorno de inferencia real.
- Verificacion de artefactos y reproducibilidad: emplear el SHA-256 publicado del adapter_model.safetensors para validar la integridad del checkpoint sft762 en pipelines de investigacion.
- Base para experimentos de destilacion o ajuste posterior: al ser un adaptador LoRA de rango 64 sobre un backbone de 9B, sirve como punto de partida para variantes del orquestador en nuevos dominios visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona medias reportadas sobre ocho ejecuciones de evaluacion, pero no incluye los valores numericos ni los conjuntos de evaluacion empleados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al requerir el modelo base Qwen3.5-9B completo, el requisito vendra determinado por ese modelo y por la precision o cuantizacion elegida para el, no por el adaptador (0,3 GB en safetensors).
- GPU recomendadas: no disponibles en la informacion proporcionada. Como referencia general, un backbone de 9B en precision completa requiere GPUs de clase A100/H100; en cuantizaciones de 4-8 bits puede caber en GPUs de consumo, pero el autor no documenta ninguna configuracion concreta.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: PEFT (carga directa del adaptador sobre el modelo base) y SGLang (con la configuracion adapter_config.sglang.json renombrada a adapter_config.json en un directorio de adaptador separado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAGE-9B-LoRA | Adaptador LoRA sobre base de 9B | no disponible | Adaptador PEFT para orquestacion visual | sage-adapter-research-use (solo investigacion) | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B | 9B | no disponible | Modelo base completo | Apache-2.0 | Hugging Face |
| Mini-o3 (referenciado en la model card) | no disponible | no disponible | Modelo de razonamiento visual con herramientas | Investigacion segun terminos del proyecto | GitHub y Hugging Face |

La comparacion directa con alternativas de la misma categoria no es posible con los datos disponibles: SAGE-9B-LoRA no es un modelo autonomo y no publica metricas que permitan situarlo frente a otros orquestadores o modelos de VQA.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar Qwen/Qwen3.5-9B y montar el adaptador; sin el subagente con herramientas del pipeline SAGE, su funcion de orquestacion no se puede reproducir por completo.
- Licencia restrictiva: sage-adapter-research-use limita el uso a investigacion; no se autoriza el uso comercial sin consultar LICENSE.md.
- Restricciones heredadas de los datos: el corpus incluye ejemplos de VisualProbe y datos de Mini-o3, cuyos terminos exigen uso de investigacion para los modelos entrenados con ellos.
- Trazabilidad incompleta: el autor reconoce que la correspondencia entre el checkpoint sft762 y las ocho ejecuciones de evaluacion que respaldan las medias reportadas sigue en curso, lo que limita la reproducibilidad exacta de los resultados del paper.
- Idiomas soportados no documentados; el comportamiento multilingue dependera del modelo base y no esta verificado para este adaptador.
- Longitud de contexto no documentada; las preguntas visuales con contexto muy largo pueden exceder la ventana efectiva del modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad de la sintesis de evidencia ni de la tasa de delegaciones erroneas.
- Sesgos: no se documentan analisis de sesgo del adaptador ni del dataset SAGE-SFT-8K.
- Madurez: repositorio con 0 descargas y 0 likes, publicado en diciembre de 2026; no hay evidencia de uso en produccion ni de mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yujl24/SAGE-9B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (OpenReview): https://openreview.net/forum?id=ImpNFzIFC1
- Codigo del experimento: https://github.com/VoyageWang/SAGE
- Dataset de trayectorias de entrenamiento: https://huggingface.co/datasets/yujl24/SAGE-SFT-8K
- Terminos de Mini-o3: https://github.com/Mini-o3/Mini-o3#license
- Licencia del adaptador: LICENSE.md (en el repositorio de Hugging Face)
- Licencia de Qwen: LICENSE-Qwen (en el repositorio de Hugging Face)
