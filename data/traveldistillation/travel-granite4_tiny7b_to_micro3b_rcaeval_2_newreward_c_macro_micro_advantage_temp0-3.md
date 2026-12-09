# TravelDistillation/Travel-granite4_tiny7b_to_micro3b_RCAEval_2_newReward_C_Macro_Micro_advantage_temp0.3

## Resumen

Travel-granite4_tiny7b_to_micro3b_RCAEval_2_newReward_C_Macro_Micro_advantage_temp0.3 es un adaptador LoRA entrenado mediante DPO (Direct Preference Optimization) sobre el modelo base granite-4.0-h-micro de IBM. Lo publica el usuario TravelDistillation como parte de un conjunto de experimentos denominado TRaVel, orientado a la destilacion de preferencias entre un modelo mayor (granite-4.0-h-tiny, 7B) y uno menor (granite-4.0-h-micro, 3B) sobre el conjunto de datos RCAEval.

El artefacto no es un modelo completo, sino un adaptador PEFT de aproximadamente 6,4 GB en formato safetensors que debe combinarse con el modelo base para su uso. Su relevancia es acotada: se trata de un experimento de investigacion sobre destilacion de preferencias y evaluacion de fallos en sistemas (RCAEval, root cause analysis), no de un modelo listo para produccion. La model card es practicamente vacia y no declara licencia, idiomas ni resultados de evaluacion.

La nomenclatura del identificador revela la configuracion experimental: recompensa basada en metricas macro y micro, ventaja calculada sobre esas metricas y temperatura de muestreo 0,3 durante la generacion de pares de preferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre granite-4.0-h-micro (arquitectura granitemoehybrid del modelo base) |
| Parametros totales | No disponible (el adaptador LoRA no declara su numero de parametros; el modelo base es granite-4.0-h-micro) |
| Parametros activos | No disponible (depende del modelo base, no declarado en la informacion) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion aplicaria al modelo base tras la fusion) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre granite-4.0-h-micro, un modelo de la familia Granite 4 de IBM con arquitectura hibrida MoE (etiqueta granitemoehybrid en Hugging Face). El adaptador en si es un LoRA de rango no declarado, entrenado con DPO mediante la libreria TRL. El dataset de preferencias es data/preference_pairs_RCAEval_2_granite-4.0-h-micro_to_granite-4.0-h-tiny, generado presumiblemente comparando respuestas del modelo micro con las del modelo tiny sobre tareas de RCAEval (analisis de causa raiz en sistemas).

Los hiperparametros declarados son: learning rate 5e-05, batch de entrenamiento 1 con acumulacion de gradientes de 8 (batch efectivo 8), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con 10 por ciento de warmup, una sola epoca y semilla 42. El entrenamiento se realizo con PEFT 0.21.2, Transformers 5.19.0, PyTorch 2.13.0+cu132, Datasets 5.1.0 y Tokenizers 0.23.3. No se documentan innovaciones tecnicas adicionales ni detalles sobre el volumen de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base granite-4.0-h-micro.
- Ajuste especifico hacia preferencias en tareas de analisis de causa raiz (RCAEval), segun el dataset de entrenamiento.
- Soporte de tool calling y function calling: no disponible en la informacion (depende del modelo base, no verificado para este adaptador).
- Razonamiento multi-paso y agentes: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking, vision o audio: no disponible en la informacion.

## Casos de uso

- Investigacion en destilacion de preferencias: el adaptador sirve como artefacto reproducible para estudiar como un modelo de 3B puede aproximarse a las preferencias de uno de 7B mediante DPO, usando el dataset de pares publicado.
- Experimentos de analisis de causa raiz: puede evaluarse sobre tareas de diagnostico de fallos en sistemas, que es el dominio de RCAEval, comparando su salida con la del modelo tiny que genero las preferencias.
- Baseline en estudios de alineacion: util como punto de comparacion frente a otros adaptadores de la coleccion TRaVel que varian recompensa, temperatura o metrica de ventaja.
- Reproduccion de pipelines DPO: los hiperparametros completos permiten replicar el entrenamiento con TRL y PEFT en entornos de investigacion.
- Evaluacion de recompensas macro y micro: el identificador sugiere el uso de metricas agregadas; puede emplearse para validar si una recompensa basada en macro/micro mejora la calidad de las respuestas en tareas estructuradas.
- Prototipado interno de asistentes de diagnostico: con las cautelas oportunas, puede probarse en entornos controlados para generar hipotesis de causa raiz a partir de trazas y logs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor contiene una entrada sin resultados (results vacio).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; depende del modelo base granite-4.0-h-micro tras fusionar el adaptador. El repositorio del adaptador ocupa 6,4 GB en disco.
- GPU recomendadas: no disponibles en la informacion. Para el modelo base de 3B se requeriria una GPU con suficiente VRAM para el peso completo o cuantizado; no se documenta.
- Compatibilidad con GPU de consumo: no confirmada en la informacion.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT/Transformers; para servirlo es necesario cargar el modelo base y aplicar el adaptador. No se documenta soporte verificado en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (Travel-granite4_tiny7b_to_micro3b_RCAEval_2...) | No disponible (LoRA sobre granite-4.0-h-micro) | No disponible | No disponible | Hugging Face, 29 descargas | Adaptador DPO experimental, model card vacia |
| granite-4.0-h-micro (modelo base) | No disponible en la informacion | No disponible | No disponible | Hugging Face | Modelo completo de IBM; arquitectura granitemoehybrid |
| granite-4.0-h-tiny (modelo profesor) | No disponible en la informacion | No disponible | No disponible | Hugging Face | Modelo de 7B segun el identificador del experimento |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no documenta usos previstos, limitaciones ni datos de evaluacion.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse la licencia del modelo base granite-4.0-h-micro de IBM.
- No se declaran idiomas soportados; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion inherente al modelo base y no cuantificado para este adaptador.
- El adaptador se entrena sobre un dataset especifico de RCAEval; puede sobreajustarse a ese dominio y degradar el rendimiento general del modelo base.
- El identificador sugiere un experimento concreto (temperatura 0,3, recompensa macro/micro); los resultados no son extrapolables a otras configuraciones.
- No hay benchmarks publicados que respalden mejoras frente al modelo base o al profesor.
- El repositorio incluye solo el adaptador; es imprescindible disponer del modelo base para su uso, y la compatibilidad exacta con la version del modelo base no esta verificada.
- El nombre del modelo base en la model card es "models/granite-4.0-h-micro", una ruta local, lo que sugiere que el autor no enlaza al repositorio oficial de Hugging Face.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/TravelDistillation/Travel-granite4_tiny7b_to_micro3b_RCAEval_2_newReward_C_Macro_Micro_advantage_temp0.3
- Modelo base referenciado: https://huggingface.co/models/granite-4.0-h-micro
- Dataset de preferencias: data/preference_pairs_RCAEval_2_granite-4.0-h-micro_to_granite-4.0-h-tiny (referenciado en la model card, sin URL publica verificada)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
