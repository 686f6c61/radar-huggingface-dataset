# ovi-distill/ministral3-distillation-students

## Resumen

`ovi-distill/ministral3-distillation-students` es un repositorio de artefactos de investigacion del proyecto ovi-distill, centrado en destilacion on-policy de modelos de lenguaje. Contiene 28 ejecuciones de entrenamiento (runs) en las que se destila un estudiante de 3B parametros (copia local de Ministral 3 3B base, solo texto) a partir de un profesor de 14B (copia local de Ministral 3 14B instruct, solo texto), comparando el metodo propuesto OVI dense frente a la linea base GKD.

El repositorio no es un modelo listo para produccion: el propio autor indica que los artefactos se suben para permitir la reevaluacion de los experimentos y que no estan ajustados para ningun uso concreto. Cada carpeta corresponde a una ejecucion nombrada como `<grupo>__<celda>__s<semilla>`, con el estudiante en formato Hugging Face dentro de `global_step_<N>/actor/huggingface/`.

Su relevancia es metodologica: ofrece puntos de control comparables con distintas tasas de aprendizaje, coeficientes de critico de valor (`vc_lam`) y variantes de destilacion, lo que permite reproducir y auditar los resultados del proyecto. El repositorio ocupa 242,8 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Ministral 3 3B base, solo texto); detalles no disponibles |
| Parametros totales | 3B (estudiante); profesor de 14B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face); metadatos `fsdp_config.json`, `lora_train_meta.json` y `value_critic.pt` |

## Arquitectura y entrenamiento

El estudiante parte de una copia local de `ministral-3-3b-base-text` (version solo texto de un checkpoint multimodal de Ministral 3) y se destila desde una copia local de `ministral-3-14b-instruct-text`. El entrenamiento es de destilacion on-policy: el estudiante genera trayectorias y se alinea con el profesor mediante objetivos de destilacion. Las ejecuciones comparan el metodo OVI dense (con parametro `eta1`) frente a GKD con divergencia forward KL y `top128`.

El repositorio documenta variaciones sistematicas: tasas de aprendizaje de 1e-5, 3e-5, 1e-4 y 3e-4; coeficientes de critico de valor `vc_lam` de 0, 1, 3, 10 y 30; variantes RLOO con 1 y 10 muestras; y ejecuciones con 33 pasos (`33steps`) o rangos de pasos `1118-2000`. Cuando existe `lora_merged.json`, los adaptadores LoRA estan fusionados en los pesos del estudiante. Algunas ejecuciones incluyen un critico de valor aprendido (`value_critic.pt`). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en el dominio matematico, que es el foco de las ejecuciones (`math_mn3_3b_t14b`).
- Destilacion on-policy con profesor instructivo de 14B, orientada a transferir comportamiento de razonamiento.
- Puntos de control evaluables en formato Hugging Face con `transformers`.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Reevaluacion de experimentos de destilacion: cargar cada carpeta `global_step_<N>/actor/huggingface/` con `transformers` y medir exactitud en el conjunto matematico del proyecto para reproducir las comparativas OVI dense frente a GKD.
- Estudio de sensibilidad a hiperparametros: las ejecuciones con `lr` de 1e-5 a 3e-4 permiten analizar el efecto de la tasa de aprendizaje en la convergencia de la destilacion on-policy.
- Analisis del critico de valor: las variantes `vc_lam` de 0 a 30 y las ejecuciones `Lcritic_*` permiten estudiar como el critico aprendido modula la senal de destilacion.
- Comparativa de metodos de destilacion: los pares `gkd_fkl_top128` frente a `ovi_dense_eta1` con la misma semilla y configuracion sirven para comparar algoritmos de forma controlada.
- Investigacion sobre LoRA en destilacion: las ejecuciones con `lora_merged.json` permiten inspeccionar el efecto de fusionar adaptadores LoRA en los pesos finales.
- Reproduccion de semillas: las ejecuciones `s0`, `s1` y `s2` permiten estimar la varianza entre semillas de un mismo configuracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo denso de 3B en fp16 requiere aproximadamente 6-7 GB de VRAM solo para pesos, mas memoria para el contexto y el runtime.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; por tamano, un modelo de 3B en cuantizacion de 4 bits es compatible con GPUs de consumo con 8 GB o mas, pero no se confirma en la documentacion.
- Opciones de despliegue: `transformers` (formato Hugging Face); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota: el repositorio completo ocupa 242,8 GB, por lo que conviene descargar solo la carpeta de la ejecucion de interes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ovi-distill/ministral3-distillation-students | 3B (estudiante) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Ministral 3 3B base (Mistral AI) | 3B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Ministral 3 14B instruct (Mistral AI) | 14B | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Artefacto de investigacion: el autor advierte explicitamente que los modelos no estan ajustados para ningun uso y se suben solo para reevaluar experimentos.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de artefacto de investigacion desaconseja su uso en produccion.
- Caveat importante: el repositorio agrupa 28 ejecuciones distintas; es necesario seleccionar la carpeta correcta y verificar si los LoRA estan fusionados (`lora_merged.json`) antes de cargar los pesos.
- El estudiante deriva de una copia solo texto de un checkpoint multimodal, por lo que no se garantizan capacidades de vision.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ovi-distill/ministral3-distillation-students
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
