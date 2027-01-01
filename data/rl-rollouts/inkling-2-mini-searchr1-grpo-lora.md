# rl-rollouts/Inkling-2-Mini-SearchR1-GRPO-LoRA

## Resumen

Inkling-2-Mini-SearchR1-GRPO-LoRA es el checkpoint final (paso 125) de un ajuste por refuerzo con GRPO en linea sobre el modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario `rl-rollouts`. Forma parte del material experimental del articulo *Reinforcement Learning Can Be Recovered From Its Own Rollouts*, cuyo objetivo es reproducir el ajuste de un modelo para la tarea Search-R1 (razonamiento con uso de buscador) a partir de los propios rollouts generados durante el entrenamiento.

No se trata de pesos completos, sino de un adaptador LoRA de rango 32 exportado desde Tinker en el paso 125 de entrenamiento, de aproximadamente 1,5 GB en el repositorio. Su interes practico es bajo como modelo listo para produccion, pero es relevante como artefacto de investigacion reproducible: permite reconstruir la politica final del experimento cargando el adaptador sobre el modelo base y disponer de los rollouts asociados en el dataset `rl-rollouts/Inkling-2-Mini-SearchR1-GRPO-rollouts`.

Las especificaciones del modelo base (arquitectura, parametros, contexto, idiomas) no estan detalladas en la informacion proporcionada; a continuacion se marcan como no disponibles los campos que dependen de ellas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `thinkingmachines/Inkling-2-Mini`; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptador LoRA de rango 32, ~1,5 GB en repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador LoRA no incluye pesos cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (la del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT LoRA, rango 32) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 aplicado sobre `thinkingmachines/Inkling-2-Mini`, obtenido mediante GRPO en linea (algortimo de optimizacion de politica con recompensas basadas en un grupo de rollouts por prompt) en el entorno Search-R1, es decir, un ajuste orientado a que el modelo aprenda a intercalar razonamiento con llamadas de busqueda. El checkpoint corresponde al paso 125, el ultimo reportado en el articulo.

El adaptador fue exportado desde Tinker tras el paso 125 de RL y su `base_model_name_or_path` aparece vacio, por lo que debe cargarse explicitamente sobre el modelo base. La carga recomendada en la model card es la combinacion estandar de `AutoModelForCausalLM` con `PeftModel.from_pretrained`, indicando por separado el modelo base y el repositorio del adaptador. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del dataset de prompts, recompensas empleadas ni detalles de la fase de RLHF/DPO del modelo base original.

## Capacidades

- Ajuste especifico para razonamiento con uso de buscador (entorno Search-R1), con paso de pensamiento y llamada a herramienta de busqueda antes de responder.
- Generacion de texto autoregresiva heredada del modelo base, cuya calidad no se documenta en la informacion disponible.
- Soporte de tool calling orientado al escenario Search-R1 (consulta a motor de busqueda), aunque no se detalla el formato exacto en la model card.
- Multi-turno por construccion en el entorno de RL, pero sin datos confirmados de ventana de contexto.
- Capacidades multilingues: no disponible.
- Modo pensamiento: no se documenta explicitamente en la informacion proporcionada; el escenario Search-R1 implica encadenar razonamiento y busqueda.
- No se documentan capacidades de vision, audio ni otros dominios.

## Casos de uso

- Reproduccion de investigacion en RL: cargar el adaptador sobre `thinkingmachines/Inkling-2-Mini` y comparar la politica final (paso 125) con versiones intermedias o con el modelo base para estudiar el efecto del GRPO en lineas como proporcionadas por los rollouts del dataset.
- Analisis de trayectorias de busqueda: usar los rollouts publicados en `rl-rollouts/Inkling-2-Mini-SearchR1-GRPO-rollouts` junto con el adaptador para inspeccionar como evolucionan las consultas al buscador y la precision de las respuestas.
- Investigacion sobre RL auto-reproducible: el articulo propone recuperar el RL a partir de sus propios rollouts; este checkpoint actua como politica de referencia para experimentos de reciclaje de trazas.
- Generacion de consultas de busqueda en dominios abiertos: el ajuste induce al modelo a decidir cuando y con que frase consultar un buscador, util como componentee en pipelines de RAG o de agentes de investigacion.
- Fine-tuning incremental con PEFT: al ser un adaptador LoRA aislado, se puede integrar facilmente sobre el modelo base para nuevas rondas de ajuste con GRPO o DPO sin tocar los pesos originales.
- Educacion y demostraciones en articulos o tareas practicas sobre GRPO con herramientas: sirve como ejemplo concreto de adaptador exportado de Tinker y de como cargarlo con `transformers` + `peft`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base `thinkingmachines/Inkling-2-Mini`, cuyas dimensiones no estan disponibles; el adaptador en si ocupa ~1,5 GB en disco y no sustituye a los pesos base.
- GPU recomendadas: no disponibles, al no conocer el tamano del modelo base.
- Cabe en consumer GPU: no disponible por el mismo motivo.
- Opciones de despliegue: carga mediante `transformers` y `peft` segun la model card; `vLLM`, `llama.cpp`, `Ollama` y `TGI` no se mencionan y su compatibilidad con adaptadores LoRA sobre este base concreto no esta documentada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-SearchR1-GRPO-LoRA (este) | No disponible (adaptador LoRA rango 32 sobre Inkling-2-Mini) | No disponible | Sin benchmarks | Apache-2.0 | Hugging Face, 0 descargas |
| Inkling-2-Mini (base) | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face, repo `thinkingmachines/Inkling-2-Mini` |
| Otros modelos Search-R1 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo completo; sin cargarlo sobre `thinkingmachines/Inkling-2-Mini` no es funcional.
- `base_model_name_or_path` esta vacio, por lo que hay que especificar manualmente el modelo base al cargar; hacerlo mal provoca fallos silenciosos.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fidelidad ni de tasas de alucinacion para esta politica.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles; se desconocen los idiomas soportados.
- Restricciones de licencia: Apache-2.0 heredada del modelo base; sin embargo, el uso experimental y sin benchmarks publicados desaconseja uso en produccion sin evaluacion propia.
- Checkpoint intermedio: corresponde al paso 125 de un run concreto; no es un modelo final pulido ni validado mas alla de lo reportado en el articulo.
- No se documenta el formato de tool calling exacto esperado por el adaptador, lo que complica su integracion directa en frameworks de agentes.
- El articulo asociado figura con autor como "TBD" y sin arXiv ID, por lo que las referencias academicas no estan completas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/rl-rollouts/Inkling-2-Mini-SearchR1-GRPO-LoRA
- Dataset de rollouts: https://huggingface.co/datasets/rl-rollouts/Inkling-2-Mini-SearchR1-GRPO-rollouts
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
