# YichengXia/Inkling-2-Mini-unfolding-forgetting-checkpoints

## Resumen

Inkling-2-Mini unfolding-forgetting checkpoints es una coleccion de adaptadores LoRA (PEFT) entrenados sobre el modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario YichengXia. El objetivo del repositorio no es ofrecer un fine-tune generalista, sino documentar el fenomeno del olvido catastrofico (catastrophic forgetting) cuando se ensena a un modelo una convencion tecnica muy concreta: el unfolding de tensores modo-n de Kolda y Bader. Los adaptadores se comparan segun la metodologia de entrenamiento empleada: SFT sobre trazas correctas del propio modelo, RL estilo GRPO, destilacion on-policy (OPD) y autodestilacion on-policy (OPSD).

El repositorio incluye todos los checkpoints citados o analizados en el proyecto github.com/xiayicheng3-code/unfolding-forgetting, con configuraciones de rango 32, rango 8 y rango 1, tanto sobre todos los modulos como restringidos a la atencion. Los adaptadores de rango 1 y solo atencion tienen un tamano de 611K parametros, mientras que los de rango 32 sobre todos los modulos alcanzan aproximadamente 1,5 GB. El modelo base Inkling-2-Mini emplea una arquitectura Mixture-of-Experts con 128 expertos por capa, segun los nombres de tensores y las notas del autor.

Su relevancia actual es metodologica: el repositorio proporciona artefactos reproducibles (configuraciones de entrenamiento, metricas por paso y resultados de evaluacion en el repositorio de GitHub) para estudiar como el aprendizaje de una habilidad estrecha degrada habilidades cercanas, y compara experimentalmente SFT frente a RL frente a destilacion on-policy en un mismo modelo base. Se trata de artefactos de investigacion con una sola semilla por ejecucion, no de fine-tunes listos para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre modelo base Mixture-of-Experts (128 expertos por capa), segun notas del autor; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | No disponible para el modelo base; adaptadores: ~1,5 GB en rango 32 sobre todos los modulos, 11,6M parametros en rango 1 sobre todos los modulos, 611K parametros en rango 1 solo atencion |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors de adaptadores LoRA) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json, exportados por Tinker) |

Detalles de configuracion relevantes: Tinker mantiene lora_alpha = 32 en todos los rangos, de modo que un adaptador de rango 1 se escala por 32 y uno de rango 32 por 1. Los factores LoRA de expertos se comparten entre los 128 expertos de cada capa (una A para gate/up y una B para down). Los nombres de tensores siguen la exportacion de Tinker (por ejemplo, language_model.layers.N.attn.wq_du.lora_A.weight).

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini de Thinking Machines, sobre el que se aplican adaptadores LoRA con PEFT. Las notas del autor indican que el base utiliza 128 expertos por capa, lo que confirma una arquitectura Mixture-of-Experts, aunque no se detallan el numero total de parametros, la longitud de contexto ni los datos de preentrenamiento del modelo base. Los adaptadores se exportan desde el stack Tinker con nombres de tensor especificos de esa plataforma; el autor advierte de que cargarlos en otros stacks puede requerir mapear los nombres a los modulos correspondientes y que esa opcion no se ha probado.

El entrenamiento se organiza en siete ejecuciones, todas con una sola semilla y con el objetivo de ensenar al modelo la convencion de unfolding modo-n de Kolda y Bader. SFT se entrena sobre trazas correctas generadas por el propio modelo (sft-max2 en rango 32, con checkpoints en pasos 36, 48 y 54; sft-max2-r8 en rango 8, que reproduce el zigzag de orden de lotes del rango 32). RL estilo GRPO (rl-e0.3, rango 32, checkpoints en pasos 5, 10 y 42; rl-e0.3-r1 en rango 1; rl-e0.3-attn-r1 en rango 1 solo atencion con 14 pasos) usa el checkpoint rl-e0.3/step010 como profesor para OPD. OPD (opd-attn-r1, rango 1 solo atencion, 9 pasos) parte de rl-e0.3/step010 y su paso 42 es el adaptador publicado como YichengXia/Inkling-2-Mini-kolda-unfold-opd-r1-attn. OPSD (opsd-attn-r1) congela el modelo base y utiliza la definicion como profesor, con 9 pasos y sondas en los pasos 25 y 42.

## Capacidades

- Generacion de texto y aprendizaje de una habilidad tecnica concreta: el unfolding de tensores modo-n de Kolda y Bader.
- Entrenamiento por SFT, RL y destilacion on-policy, con metricas y resultados de evaluacion publicados en el repositorio de GitHub.
- Diagnostico de olvido catastrofico: el repositorio esta disenado para medir que otras habilidades cambian al aprender la convencion objetivo.
- Adaptadores ligeros y acoplables: versiones de rango 1 y solo atencion con 611K parametros, utiles para analisis de pesos.
- Escalado controlado de rango (1, 8 y 32) y de cobertura de modulos (todos frente a solo atencion).
- Capacidades de tool calling, vision, audio o agentes no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre olvido catastrofico: utilizar los checkpoints por paso (SFT pasos 36/48/54, RL pasos 5/10/42, OPD y OPSD pasos 25/42) para medir exactamente cuando y cuanto se degradan habilidades proximas al aprender el unfolding de Kolda y Bader, reproduciendo las sondas del repositorio.
- Analisis de pesos y estabilidad: cargar sft-max2/step036, rl-e0.3/step005 y rl-e0.3-r1/step010 (segun las notas, elegidos para analisis de pesos) para inspeccionar factores LoRA y el efecto de lora_alpha = 32 en rangos bajos.
- Comparativa de metodologias de ajuste: entrenar con el mismo base el mismo skill mediante SFT, RL, OPD y OPSD y comparar las curvas de precision objetivo y de "length creep", usando rl-e0.3-r1 como caso de mayor deriva de longitud.
- Estudio del escalado de rango y cobertura: comparar rl-e0.3 (rango 32), rl-e0.3-r1 (rango 1, 11,6M parametros) y rl-e0.3-attn-r1 (rango 1 solo atencion, 611K parametros) con el mismo presupuesto de pasos para aislar el coste de capacidad del adaptador.
- Destilacion on-policy como metodo de consolidacion: usar el adaptador publicado opd-attn-r1 (paso 42) como referencia de OPD partiendo de rl-e0.3/step010, con su propia model card completa para reproducir el protocolo.
- Reproduccion y auditoria de experimentos: las configuraciones de entrenamiento, metricas por paso y resultados de evaluacion estan en results/train/ y results/*.txt del repositorio de GitHub, lo que permite replicar o auditar las conclusiones del estudio.

## Benchmarks y rendimiento

La informacion disponible solo incluye un dato de rendimiento: en la ejecucion sft-max2, el paso 48 alcanza la mejor precision objetivo (0,65). No se han publicado tablas completas de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Los resultados detallados por checkpoint se encuentran en el repositorio de GitHub (results/*.txt), no en la model card.

| Run | Checkpoint relevante | Metrica conocida |
|---|---|---|
| sft-max2 | step048 | Precision objetivo 0,65 (mejor de la ejecucion) |
| sft-max2 | step054 | Final de la ejecucion (sin cifra disponible) |
| rl-e0.3 | step010 | Profesor de OPD (sin cifra disponible) |
| rl-e0.3-r1 | step042 | Mayor deriva de longitud de todas las ejecuciones (sin cifra disponible) |
| opd-attn-r1 | step042 | Adaptador publicado (sin cifra disponible) |
| opsd-attn-r1 | step025 y step042 | Sondas pre-registradas (sin cifra disponible) |

## Requisitos de hardware

- VRAM para inferencia: no disponible. El tamano del repositorio es de 3,0 GB, que incluye todos los checkpoints; un adaptador de rango 1 solo atencion ocupa 611K parametros y uno de rango 32 sobre todos los modulos aproximadamente 1,5 GB, pero la VRAM de inferencia depende del modelo base Inkling-2-Mini, cuyos parametros totales y activos no se indican.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los checkpoints se exportaron y solo se han ejecutado en Tinker; cargarlos en otros stacks (vLLM, llama.cpp, Ollama, TGI) no esta probado y puede requerir mapear los nombres de tensor (por ejemplo, language_model.layers.N.attn.wq_du.lora_A.weight) a los modulos del stack destino.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros adaptador | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini unfolding-forgetting (este) | Coleccion LoRA sobre Inkling-2-Mini (MoE) | 611K (rango 1 atencion) a ~1,5 GB (rango 32 todos modulos) | No disponible | Apache-2.0 | Hugging Face, solo ejecutado en Tinker |
| YichengXia/Inkling-2-Mini-kolda-unfold-opd-r1-attn | Adaptador LoRA unico (mismos pesos que opd-attn-r1/step042) | 611K (rango 1 atencion) | No disponible | Apache-2.0 | Hugging Face con model card completa |
| thinkingmachines/Inkling-2-Mini | Modelo base MoE | No aplica (sin adaptador) | No disponible | Apache-2.0 | Hugging Face |

No se conocen otros modelos comparables en la informacion disponible. La diferencia clave entre este repositorio y el adaptador individual opd-attn-r1-attn es que aqui se incluyen todos los checkpoints y las ejecuciones intermedias (SFT, RL en varios rangos, OPD y OPSD) para el estudio del olvido catastrofico.

## Limitaciones y advertencias

- Son artefactos de investigacion para una habilidad muy estrecha (unfolding de Kolda y Bader), no fine-tunes generalistas; no deben usarse como sustituto del modelo base en tareas generales.
- Olvido catastrofico documentado: varios checkpoints degradan mediblemente habilidades cercanas, lo que constituye el propio objeto de estudio del repositorio.
- Una sola semilla por ejecucion: las conclusiones no tienen replicacion estadistica.
- Dependencia de Tinker: los nombres de tensor siguen su exportacion y la carga en otros stacks no esta probada.
- lora_alpha = 32 constante en todos los rangos implica un escalado de 32 en adaptadores de rango 1, lo que hay que tener en cuenta al combinar o portar pesos.
- Los factores LoRA de expertos se comparten entre los 128 expertos de cada capa, lo que limita la expresividad del adaptador.
- Idiomas soportados, longitud de contexto y datos del base no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 tanto del base como de los adaptadores: sin restriccion de uso comercial conocida, aunque conviene verificar los terminos del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/YichengXia/Inkling-2-Mini-unfolding-forgetting-checkpoints
- Adaptador OPD publicado: https://huggingface.co/YichengXia/Inkling-2-Mini-kolda-unfold-opd-r1-attn
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de GitHub del proyecto: https://github.com/xiayicheng3-code/unfolding-forgetting
