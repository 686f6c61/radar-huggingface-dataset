# TravelDistillation/Travel-granite4_tiny7b_to_micro3b_RCAEval_2_newReward_C_Macro_Micro_beta2_0.7

## Resumen

Travel-granite4_tiny7b_to_micro3b_RCAEval_2_newReward_C_Macro_Micro_beta2_0.7 es un adaptador LoRA entrenado mediante DPO (Direct Preference Optimization) sobre el modelo base Granite 4.0-h-micro de IBM. Lo publica el usuario TravelDistillation como parte de una coleccion de experimentos de destilacion y ablaciones (variante "student only", grupo "Granite 4 (Tiny 7B -> Micro 3B) — RQ3 Ablations"). El objetivo declarado por la nomenclatura es transferir preferencias desde un modelo profesor de mayor tamano (Granite 4.0-h-tiny, 7B) hacia un modelo alumno mas pequeno (Granite 4.0-h-micro, 3B) usando pares de preferencia generados sobre el conjunto de evaluacion RCAEval.

El modelo no es un modelo completo, sino un adaptador PEFT de 6,4 GB que debe cargarse junto con el modelo base. La model card es practicamente vacia: no documenta descripcion, usos previstos, datos de entrenamiento ni resultados de evaluacion, y el model-index no contiene ninguna entrada de resultados. Se trata, por tanto, de un artefacto de investigacion experimental mas que de un modelo listo para produccion.

Su relevancia es limitada y acotada al contexto de investigacion en destilacion de preferencias y evaluacion de tecnicas de alineacion sobre arquitecturas hibridas MoE. Para cualquier uso fuera de ese ambito conviene recurrir directamente al modelo base Granite 4.0-h-micro, que si dispone de documentacion y evaluaciones publicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Granite 4.0-h-micro (arquitectura hibrida MoE, tag `granitemoehybrid`) |
| Parametros totales | No disponible para el adaptador; el modelo base Granite 4.0-h-micro es de aproximadamente 3B parametros |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft (PEFT 0.21.2), transformers 5.19.0, trl |
| Modelo base | models/granite-4.0-h-micro |
| Metodo de entrenamiento | DPO con LoRA |
| Tamano del repo | 6,4 GB |
| Descargas | 31 |
| Likes | 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Granite 4.0-h-micro, un modelo de la familia Granite 4 de IBM cuya etiqueta `granitemoehybrid` indica una arquitectura hibrida con componentes de mezcla de expertos (MoE). El adaptador en si es un LoRA entrenado con DPO usando la libreria TRL, lo que implica que el ajuste se realizo sobre pares de preferencia (elegido/rechazado) en lugar de sobre datos supervisados convencionales.

Los hiperparametros documentados en la model card son: learning rate de 5e-05, batch de entrenamiento de 1 con 8 pasos de acumulacion de gradiente (batch efectivo de 8), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con 0,1 de warmup, una sola epoca y semilla 42. El dataset de entrenamiento es `data/preference_pairs_RCAEval_2_granite-4.0-h-micro_to_granite-4.0-h-tiny`, que por su nombre corresponde a pares de preferencia construidos sobre el benchmark RCAEval y generados en la direccion micro (alumno) hacia tiny (profesor). El sufijo del nombre del modelo (`newReward_C_Macro_Micro_beta2_0.7`) sugiere una funcion de recompensa basada en agregacion macro/micro con un coeficiente beta de 0,7, aunque no se detalla su definicion. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas previas de SFT.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Granite 4.0-h-micro.
- Ajuste de preferencias orientado a tareas de evaluacion de analisis de causa raiz (RCAEval), segun la nomenclatura del dataset.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este adaptador (depende del modelo base).
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no documentados; el adaptador no anade modalidades.
- El adaptador esta pensado como variante "student only" dentro de una ablacion, por lo que su comportamiento esta especializado en la distribucion de preferencias usada en el entrenamiento.

## Casos de uso

- Investigacion en destilacion de preferencias: permite reproducir y comparar la transferencia de preferencias de un profesor de 7B a un alumno de 3B sobre el benchmark RCAEval, usando la configuracion DPO documentada (beta 0,7, recompensa macro/micro).
- Ablaciones controladas de DPO: al fijar semilla, learning rate y scheduler, sirve como punto de comparacion frente a otras variantes de la coleccion (distintos betas, funciones de recompensa o direcciones de destilacion).
- Analisis de causa raiz en entornos de evaluacion: el adaptador esta ajustado sobre pares de preferencia derivados de RCAEval, por lo que puede emplearse para estudiar como varia la calidad de las respuestas del modelo base en ese tipo de tareas.
- Estudio de adaptadores de bajo rango sobre arquitecturas hibridas MoE: util para medir como un LoRA DPO afecta a un modelo Granite 4 hibrido sin reentrenar los pesos completos.
- Prototipado de pipelines de alineacion: sirve de plantilla para montar flujos TRL + PEFT con datasets de preferencia y evaluacion con recompensas personalizadas.
- Reproducibilidad de experimentos academicos: al estar publicados los hiperparametros y el dataset referenciado, facilita la replicacion en entornos de investigacion con recursos limitados (adaptador de 6,4 GB sobre un base de 3B).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor contiene una entrada sin resultados (`results: []`) y la model card no incluye ninguna tabla de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 6,4 GB en safetensors y debe sumarse al modelo base Granite 4.0-h-micro (aproximadamente 3B parametros). En FP16 el base ocupa del orden de 6-7 GB, por lo que el conjunto requiere en torno a 12-14 GB de VRAM; en cuantizacion de 8 bits o 4 bits del base el requisito baja considerablemente, aunque no se documentan cuantizaciones del adaptador.
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa; RTX 4090 (24 GB) o RTX 3090 para FP16; GPUs consumer de 16 GB o menos solo con el base cuantizado.
- Cabe en GPU consumer: si, en tarjetas de 24 GB en FP16 y en tarjetas de 12-16 GB con el base cuantizado, siempre que se cargue correctamente el adaptador PEFT.
- Opciones de despliegue: transformers + PEFT (ruta nativa documentada); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador y su compatibilidad con adaptadores LoRA sobre arquitecturas hibridas MoE debe validarse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Travel-granite4_tiny7b_to_micro3b_RCAEval_2_newReward_C_Macro_Micro_beta2_0.7 | Adaptador sobre base ~3B | No disponible | LoRA + DPO | No disponible | Hugging Face (31 descargas) |
| Granite 4.0-h-micro (modelo base) | ~3B | No disponible en esta ficha | MoE hibrido | No disponible en esta ficha | Hugging Face (oficial IBM) |
| Granite 4.0-h-tiny (profesor en el experimento) | ~7B | No disponible en esta ficha | MoE hibrido | No disponible en esta ficha | Hugging Face (oficial IBM) |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria. La comparacion relevante es cualitativa: frente al modelo base, este adaptador incorpora un ajuste DPO especifico sobre pares de preferencia de RCAEval; frente al profesor de 7B, el objetivo del experimento es aproximar su comportamiento con un modelo de menos de la mitad de parametros.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgos de alucinacion ni limitaciones especificas; se heredan los del modelo base Granite 4.0-h-micro, no evaluados aqui.
- No hay resultados de evaluacion publicados: no es posible verificar que el adaptador mejore al base en ninguna tarea.
- El ajuste se realizo sobre un unico dataset de preferencia derivado de RCAEval, por lo que el adaptador puede sobreajustarse a ese dominio y degradar el rendimiento general del base.
- Entrenamiento con una sola epoca y batch efectivo de 8: la senal de preferencia es limitada y el adaptador puede ser sensible a la semilla y a la configuracion.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion; hay que consultar la licencia del modelo base Granite 4.0-h-micro de IBM.
- Idiomas no documentados: no se garantiza un comportamiento multilingue adecuado.
- Es un artefacto experimental de investigacion (variante "student only" de una ablacion), no un modelo validado para produccion.
- El nombre del modelo incluye un coeficiente beta de 0,7 y una funcion de recompensa macro/micro cuya definicion exacta no se documenta, lo que dificulta la interpretacion de los resultados.
- No se documenta compatibilidad con motores de inferencia de alto rendimiento (vLLM, TGI) ni con cuantizaciones del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TravelDistillation/Travel-granite4_tiny7b_to_micro3b_RCAEval_2_newReward_C_Macro_Micro_beta2_0.7
- Modelo base: https://huggingface.co/models/granite-4.0-h-micro
- Dataset de preferencias referenciado: data/preference_pairs_RCAEval_2_granite-4.0-h-micro_to_granite-4.0-h-tiny (no se encontro URL publica en la informacion proporcionada)
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio TRL: https://github.com/huggingface/trl
- Paper de DPO: https://arxiv.org/abs/2305.18290
- Paper de LoRA: https://arxiv.org/abs/2106.09685
