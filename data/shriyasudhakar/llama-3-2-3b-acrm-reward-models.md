# shriyasudhakar/Llama-3.2-3B-ACRM-reward-models

## Resumen

Llama-3.2-3B-ACRM-reward-models es un conjunto de cuatro modelos de recompensa (reward models) implementados como adaptadores LoRA sobre el modelo base meta-llama/Llama-3.2-3B. Lo publica el usuario shriyasudhakar como artefacto del proyecto academico CS329H titulado "ACRM: An Axis-Conditioned Reward Model for Multi-Objective Preference Learning". No se trata de un modelo de lenguaje generativo autonomo, sino de cabezas de puntuacion (score heads) que se anaden sobre el modelo base para evaluar respuestas segun criterios de utilidad (helpfulness) y seguridad (safety).

El repositorio contiene cuatro variantes: `acrm` (un unico modelo condicionado por eje que puntua utilidad o seguridad segun el criterio indicado), `helpful` (modelo de recompensa de utilidad al estilo Safe RLHF), `safety` (modelo de coste de seguridad, donde menor coste implica mayor seguridad) y `combined` (modelo de recompensa entrenado sobre etiquetas de preferencia globales). Todos se entrenaron durante una epoca sobre PKU-SafeRLHF y PKU-SafeRLHF-single-dimension.

El interes de esta publicacion es de nicho: sirve como material reproducible para investigacion en aprendizaje por preferencias multiobjetivo y en RLHF con restricciones de seguridad. No es un modelo para produccion general, sino un componente que requiere el codigo del proyecto para funcionar. El tamano del repositorio (0,4 GB) corresponde unicamente a los adaptadores y cabezas de puntuacion, no a los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Llama 3.2 (base: meta-llama/Llama-3.2-3B) con cabeza de puntuacion lineal |
| Parametros totales | No disponible (el modelo base Llama-3.2-3B tiene 3,2 mil millones; el adaptador LoRA anade un numero no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.2, no confirmada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador LoRA: adapter_model.safetensors) y score_head.pt (cabeza de puntuacion en PyTorch) |

## Arquitectura y entrenamiento

Cada variante consiste en un adaptador LoRA de rango 16 y alpha 32 aplicado sobre meta-llama/Llama-3.2-3B, mas una cabeza de puntuacion lineal que transforma la representacion del modelo en un escalar de recompensa o coste. La configuracion de entrenamiento es identica en las cuatro variantes: learning rate 1e-4, semilla 42 y una sola epoca sobre los conjuntos PKU-SafeRLHF y PKU-SafeRLHF-single-dimension.

La innovacion principal del proyecto es el modelo ACRM, que condiciona la puntuacion por eje: un mismo modelo puntua utilidad o seguridad segun el criterio que se le indique, en lugar de requerir modelos separados para cada objetivo. Las variantes `helpful`, `safety` y `combined` actuan como lineas base al estilo Safe RLHF. No se documentan en la informacion disponible detalles sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO mas alla del entrenamiento supervisado de los propios reward models.

## Capacidades

- Puntuacion de respuestas segun utilidad (variante `helpful` y eje helpfulness de `acrm`).
- Puntuacion de coste de seguridad, donde menor coste indica mayor seguridad (variante `safety`).
- Puntuacion condicionada por eje con un unico modelo (variante `acrm`).
- Puntuacion de preferencia global (variante `combined`).
- Integracion con el pipeline del proyecto mediante `scripts/score.sh` y la funcion `load_reward_model`.
- No genera texto de forma autonoma: requiere el codigo del proyecto y acceso al modelo base.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Investigacion en RLHF multiobjetivo: usar la variante `acrm` para puntuar respuestas segun utilidad o seguridad dentro de un bucle de entrenamiento por preferencias, evitando mantener dos reward models separados.
- Evaluacion de seguridad de respuestas generadas: emplear la variante `safety` como modelo de coste para filtrar o penalizar salidas inseguras en un pipeline de evaluacion offline.
- Reproduccion de experimentos academicos: descargar el repositorio en `checkpoints/full` y ejecutar `scripts/score.sh` para replicar los resultados del proyecto CS329H.
- Linea base para comparativas: usar `helpful`, `safety` y `combined` como referencias Safe RLHF frente a las que medir la mejora de ACRM en experimentos propios.
- Etiquetado asistido de preferencias: puntuar pares de respuestas con el reward model para prefiltrar datos antes de una anotacion humana costosa.
- Docencia y formacion: material didactico para ilustrar como se construye y entrena un reward model con LoRA sobre un LLM pequeno y datos de preferencia publicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 0,4 GB, pero la inferencia requiere cargar el modelo base Llama-3.2-3B completo (unos 6-7 GB en fp16), por lo que la VRAM efectiva es la del modelo base mas la cabeza de puntuacion.
- GPU recomendadas: no especificadas por el autor; por tamano del modelo base, una GPU con al menos 8-10 GB de VRAM en fp16 resulta suficiente.
- Cabe en GPUs de consumo como RTX 3090, RTX 4090 o superiores; en tarjetas con menos VRAM seria necesario cuantizar el modelo base, aunque no se documentan opciones de cuantizacion.
- Opciones de despliegue: el autor indica explicitamente que se cargue con el codigo del proyecto (`acrm.model.load_reward_model`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-ACRM-reward-models | 3,2 mil millones (base) | No disponible | Reward model LoRA multiobjetivo | llama3.2 | Hugging Face, requiere codigo del proyecto |
| Modelos de recompensa Safe RLHF publicos | Variable | No disponible | Reward/cost models | Variable | No disponible en la informacion proporcionada |
| Otros reward models sobre Llama 3.2 | 3,2 mil millones (base) | No disponible | Reward model | llama3.2 | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el codigo del proyecto (`acrm.model`) y sin acceso a meta-llama/Llama-3.2-3B no puede utilizarse.
- Entrenado unicamente durante una epoca sobre PKU-SafeRLHF; no se documenta validacion extensa ni robustez fuera de ese dominio.
- El repositorio tiene cero descargas y cero likes, lo que sugiere ausencia de validacion por parte de la comunidad.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de idioma; los idiomas soportados figuran como no disponibles.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obliga a cumplir la Acceptable Use Policy de Meta; debe revisarse antes de cualquier uso en produccion.
- No apto para despliegue en produccion sin evaluacion previa: es un artefacto de investigacion academica.
- La fecha de creacion del repositorio (2026-12-01) resulta anomala y conviene verificarla antes de citarla.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shriyasudhakar/Llama-3.2-3B-ACRM-reward-models
- Codigo, resultados e instrucciones del proyecto: https://github.com/shriyasudhakar/cs329h-acrm
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Licencia Llama 3.2: incluida en el repositorio (`LICENSE` y `NOTICE`)
