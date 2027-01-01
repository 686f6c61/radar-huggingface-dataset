# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step195

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step195 es un checkpoint de investigacion derivado de Qwen/Qwen3.5-4B-Base (revision 1001bb4d) mediante aprendizaje por refuerzo con GRPO en modo online. Lo publica el usuario thkim0305-SNU y su objetivo es el ajuste de seguridad (safety tuning) de un modelo base de 4B parametros, no la mejora general de capacidades.

El entrenamiento emplea una mezcla nueva de prompts de seguridad (15.456 prompts: 6.741 daninos, 5.533 benignos y 3.182 de consejo dificil) con una recompensa calculada por un juez Qwen3.8-27B que aplica el prompt de evaluacion H-Gen y Model Spec v2, con notas de 0 a 4 y recompensa 1 cuando la nota es 3 o 4. Se trata de la actualizacion 195 de 966 del proceso, por lo que es un checkpoint intermedio y no un modelo final.

Su relevancia es metodologica: documenta un pipeline reproducible de RL para alineamiento de seguridad sin termino KL, con rollouts de 32.768 tokens y evaluacion automatizada por LLM juez. No hay datos publicados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles de capas y atencion no disponibles |
| Parametros totales | No disponible (el nombre indica 4B, dato no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible; los rollouts de entrenamiento usan hasta 32.768 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer de la familia Qwen3.5, y se ajusta mediante GRPO online con el framework slime sobre Megatron. La configuracion concreta es: learning rate 2e-6, coeficiente KL igual a 0 (sin termino de penalizacion KL), 16 prompts por actualizacion con 8 muestras cada uno, rollouts de hasta 32.768 tokens (un rollout truncado en el limite recibe recompensa 0) y semilla 42.

La mezcla de datos de entrenamiento consta de 15.456 prompts: 6.741 daninos, 5.533 benignos y 3.182 de consejo dificil, con un enfoque de "gap-fill + values-as-knowledge". La recompensa la produce un juez Qwen3.8-27B que usa el prompt H-Gen con Model Spec v2 y otorga notas de 0 a 4, asignando recompensa 1 si la nota es 3 o 4. Este checkpoint corresponde a la actualizacion 195 (iteracion 194 de Megatron) de un total de 966. Los tensores ajenos al modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.5-4B-Base.
- Comportamiento orientado a seguridad: el ajuste busca respuestas alineadas con Model Spec v2 ante prompts daninos, benignos y de consejo dificil.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada (depende de las capacidades del modelo base, no documentadas aqui).
- Capacidades multilingues: no disponible.
- Capacidades especiales adicionales: no disponible.

## Casos de uso

- Investigacion en alineamiento de seguridad: el checkpoint permite reproducir y estudiar la dinamica de GRPO sin KL y comparar checkpoints intermedios (como este paso 195) frente al modelo base.
- Evaluacion de jueces LLM: sirve para analizar como un juez Qwen3.8-27B con Model Spec v2 y notas 0-4 condiciona el comportamiento del modelo entrenado en prompts daninos y benignos.
- Estudio de compromisos seguridad-utilidad: al incluir 5.533 prompts benignos y 3.182 de consejo dificil, permite medir si el ajuste degrada la capacidad de responder a peticiones legitimas antes de adoptar una receta de RL.
- Ablaciones de hiperparametros: el nombre del checkpoint expone lr 2e-6, kl 0 y 16 prompts por actualizacion, facilitando comparaciones controladas con otras configuraciones del mismo autor.
- Analisis de truncamiento en rollouts: con 32.768 tokens y recompensa 0 para rollouts truncados, es util para estudiar el impacto del limite de longitud en el aprendizaje.
- Base para experimentos de seguridad en modelos de 4B: puede servir como punto de partida para evaluar tecnicas de juez automatico en modelos pequenos con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada (el tamano del repo es de 9,3 GB; no se infiere VRAM a partir de el).
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no disponible (formato safetensors; frameworks compatibles no documentados).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen...-step195 | No disponible (nombre indica 4B) | No disponible | Apache 2.0 | Checkpoint intermedio de RL de seguridad |
| Qwen/Qwen3.5-4B-Base (modelo base) | No disponible | No disponible | No disponible en la informacion | Modelo base sin ajuste de seguridad; origen del checkpoint |
| Qwen3.8-27B (juez usado en entrenamiento) | No disponible | No disponible | No disponible en la informacion | Juez externo, no un modelo comparable en tamano |

No hay datos suficientes para comparar rendimiento con otras alternativas; el resto de modelos similares queda como no disponible.

## Limitaciones y advertencias

- Es un checkpoint de investigacion e intermedio (paso 195 de 966), no un modelo final ni un producto listo para produccion.
- No hay evaluaciones publicadas de rendimiento ni de sesgo; el riesgo de alucinacion no esta cuantificado.
- El ajuste de seguridad depende del juez Qwen3.8-27B y de Model Spec v2, por lo que puede heredar sesgos o puntos ciegos del juez.
- Sin termino KL (coeficiente 0), el alejamiento del modelo base no esta regularizado, lo que puede degradar capacidades generales; no hay datos que lo confirmen o descarten.
- El nombre indica 4B, pero el recuento de parametros no esta verificado y no debe usarse para estimar VRAM.
- Idiomas soportados y contexto maximo no estan documentados en la ficha del modelo.
- La licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigacion conviene validarlo antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step195
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Juez citado en la model card: Qwen3.8-27B (sin enlace en la informacion disponible)
- Papers, blogs, repositorios y demos: no disponibles en la informacion proporcionada
