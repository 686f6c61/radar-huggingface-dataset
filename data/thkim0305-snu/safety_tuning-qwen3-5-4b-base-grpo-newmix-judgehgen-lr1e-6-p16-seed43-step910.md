# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step910

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step910 es un checkpoint de investigacion derivado de Qwen/Qwen3.5-4B-Base mediante ajuste fino con GRPO (Group Relative Policy Optimization) online, orientado a alineacion de seguridad. Lo publica el usuario thkim0305-SNU bajo licencia Apache 2.0 y la ficha se enmarca en la revision 1001bb4d del modelo base.

El entrenamiento emplea una mezcla de prompts de seguridad denominada "newmix" (gap-fill + values-as-knowledge) con 15.456 prompts: 6.741 daninos, 5.533 benignos y 3.182 de consejo dificil. La recompensa la asigna un juez Qwen3.8-27B que aplica el prompt H-Gen con Model Spec v2, con notas de 0 a 4 y recompensa 1 cuando la nota es 3 o 4. Los hiperparametros incluyen learning rate 1e-6, coeficiente KL 0.001, 16 prompts x 8 muestras por actualizacion, rollouts de 32.768 tokens (un rollout truncado en el limite recibe recompensa 0) y semilla 43, sobre el stack slime Megatron.

El checkpoint corresponde a la actualizacion 910 (iteracion 909 de Megatron) de un total de 966. Se trata, por tanto, de un artefacto de investigacion muy cercano al final del entrenamiento, no de un modelo listo para produccion: no hay pipeline declarado, cero descargas y cero likes en el momento de recopilar la informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), derivado de Qwen/Qwen3.5-4B-Base, revision 1001bb4d |
| Parametros totales | 4B nominales segun el nombre del modelo base; alcance de parametros no verificado en la informacion disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; los rollouts de entrenamiento se fijaron en 32.768 tokens |
| Tipos de cuantizacion | no disponible (solo pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 9,3 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-4B-Base, un transformer causal de aproximadamente 4.000 millones de parametros segun su nomenclatura. El autor no aporta detalles adicionales de arquitectura en la model card, ni datos sobre el corpus de preentrenamiento original (numero de tokens, composicion o etapas de SFT/RLHF previas). Los tensores ajenos al modelo de texto entrenado se copian directamente del modelo base.

El ajuste se realiza con GRPO online sobre la mezcla de prompts "newmix", que combina prompts de relleno de huecos (gap-fill) y de valores como conocimiento (values-as-knowledge). El conjunto contiene 15.456 prompts: 6.741 daninos, 5.533 benignos y 3.182 de consejo dificil. La funcion de recompensa proviene de un juez Qwen3.8-27B con el prompt H-Gen y Model Spec v2, que asigna una nota de 0 a 4 y otorga recompensa 1 si la nota es 3 o 4. Los hiperparametros publicados son learning rate 1e-6, penalizacion KL de 0.001, 16 prompts y 8 muestras por actualizacion, rollouts de 32.768 tokens con recompensa 0 si se truncan en el limite, semilla 43 y el framework slime sobre Megatron. La model card etiqueta el resultado como razonamiento y seguridad, aunque no detalla innovaciones tecnicas propias mas alla del esquema de GRPO con juez externo.

## Capacidades

- Generacion de texto en el dominio del modelo base Qwen3.5-4B-Base, tras el ajuste con GRPO orientado a seguridad.
- Respuesta a prompts benignos, daninos y de consejo dificil con el criterio del Model Spec v2 empleado por el juez.
- Razonamiento segun las etiquetas de la model card (`reasoning`), aunque no se especifica si el checkpoint emite etiquetas think.
- Modo de entrenamiento con rollouts de hasta 32.768 tokens, lo que sugiere manejo de contextos largos en inferencia, sin garantia documentada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingues: no disponibles.
- Capacidad multimodal (vision, audio): no disponible.

## Casos de uso

- Evaluacion de alineacion en investigacion: el checkpoint es un punto de control de un barrido de GRPO sobre prompts de seguridad, util para comparar curvas de recompensa del juez Qwen3.8-27B frente a otros pasos de la misma ejecucion (por ejemplo, el paso 966 final).
- Clasificacion y filtrado de prompts daninos: con 6.741 prompts daninos en el entrenamiento, el modelo puede emplearse como componente de un pipeline de deteccion de solicitudes peligrosas antes de pasar a un modelo mayor.
- Generacion de respuestas de rechazo matizadas: el uso de un juez con Model Spec v2 (notas 0-4) sugiere que el modelo se ha optimizado para rechazos combinados con consejo seguro en los prompts de "difficult advice", util para asistentes con politicas de uso estrictas.
- Investigacion sobre recompensas con LLM-as-a-judge: el checkpoint documenta un esquema completo (juez Qwen3.8-27B, H-Gen, KL 0.001, lr 1e-6) reproducible para estudiar como la recompensa de un juez externo moldea el comportamiento del modelo.
- Base para ajuste fino posterior en dominio especifico: al partir de un modelo de 4B y licencia Apache 2.0, sirve como inicializacion para tareas de seguridad en sectores regulados antes de desplegar en produccion, siempre tras evaluacion propia.
- Estudio de degradacion por sobreajuste a seguridad: comparar el paso 910 con el modelo base permite medir la perdida de capacidades generales que introduce el GRPO sobre prompts de seguridad, un analisis habitual en la literatura de safety tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamano del repositorio (9,3 GB) incluye pesos y posibles estados del optimizador o del maestro de Megatron, por lo que no debe usarse directamente para estimar la VRAM del modelo en fp16/bf16. Para un modelo de 4B en bf16 se requeririan del orden de 8 GB de pesos, pero el alcance de parametros esta sin verificar y no se confirma en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; no se puede confirmar sin el dato verificado de parametros y cuantizaciones.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama, TGI ni similares). Solo se documenta el stack de entrenamiento slime Megatron.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO (paso 910) | 4B nominales (no verificado) | no disponible (rollouts de 32.768 tokens) | Ajuste GRPO para seguridad con juez Qwen3.8-27B | Apache 2.0 | Checkpoint de investigacion, 0 descargas |
| Qwen/Qwen3.5-4B-Base | 4B nominales (no verificado) | no disponible en esta ficha | Modelo base preentrenado | Apache 2.0 (segun la licencia declarada del derivado) | Repositorio publico ampliamente usado |
| Otros checkpoints de la misma ejecucion GRPO | Igual que el base | Igual que el base | Diferentes pasos del mismo entrenamiento | Apache 2.0 | Repositorios del mismo autor (no verificados en esta ficha) |

No se dispone de datos de benchmarks ni de otros modelos de la misma categoria con los que contrastar el rendimiento.

## Limitaciones y advertencias

- Modelo de investigacion: la model card lo declara explicitamente como "research checkpoint", sin evaluacion publicada ni pipeline asignado.
- Sin datos de benchmarks: no se ha publicado ningun resultado que mida utilidad, seguridad efectiva o regresion de capacidades.
- Sesgos: no documentados; al provenir de Qwen3.5-4B-Base y entrenarse con prompts de seguridad sinteticos, puede heredar sesgos del modelo base y sobreajustar al criterio del juez Qwen3.8-27B.
- Riesgo de alucinacion: no cuantificado; el uso de recompensa por juez LLM puede incentivar respuestas plausibles pero no verificadas en los prompts benignos.
- Contexto e idiomas: el contexto maximo de inferencia no esta declarado; los idiomas no aparecen en la informacion disponible.
- Licencia Apache 2.0: no se senalan restricciones adicionales para uso comercial, aunque el autor no acompana una tarjeta que detalle condiciones de responsabilidad.
- Uso en produccion: no recomendable sin evaluacion independiente de seguridad y de capacidades, ya que el esquema de entrenamiento (recompensa 0 en rollouts truncados, notas 3-4 del juez) puede inducir comportamientos no bien caracterizados.
- Rollouts de 32.768 tokens: el entrenamiento con contextos largos y recompensa 0 al truncar puede sesgar las respuestas hacia formatos cortos, detalle que no se ha medido.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step910
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han proporcionado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
