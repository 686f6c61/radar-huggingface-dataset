# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step780

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step780 es un checkpoint de investigacion derivado de Qwen/Qwen3.5-4B-Base (revision 1001bb4d) mediante ajuste fino con GRPO online orientado a seguridad. Lo desarrolla el usuario thkim0305-SNU y se publica bajo licencia Apache 2.0 en Hugging Face. El modelo parte de una base de 4B parametros etiquetada como qwen3_5 y se entrena sobre una mezcla de prompts de seguridad que combina relleno de huecos, valores como conocimiento, y 2.000 prompts benignos de tool calling procedentes de AgentAlign.

El entrenamiento emplea un juez binario argmax (Qwen3.8-27B) que evalua las respuestas segun la especificacion Model Spec v2, con recompensa 0 para rollouts truncados a 32.768 tokens. El resultado es un checkpoint intermedio (actualizacion 780 de 1.164) pensado para investigacion sobre alineamiento de seguridad y razonamiento, no como modelo listo para produccion. Su interes radica en la metodologia de GRPO con juez especificacionista y en la mezcla de prompts benignos de agentes para evitar sobre-rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag qwen3_5); detalles internos no disponibles |
| Parametros totales | 4B (segun nombre del modelo y base Qwen/Qwen3.5-4B-Base); recuento sin verificar |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; los rollouts de entrenamiento usan 32.768 tokens |
| Tipos de cuantizacion | No disponible (repo en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano de repo 9,3 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-4B-Base (revision 1001bb4d), un transformer de 4B parametros de la familia Qwen3.5. El ajuste se realiza con GRPO online sobre una mezcla de 17.456 prompts: 6.741 dañinos, 7.533 benignos y 3.182 de consejo dificil, a los que se añaden 2.000 prompts benignos de tool calling de AgentAlign. La recompensa la proporciona un juez binario argmax basado en Qwen3.8-27B que lee la Model Spec v2.

Hiperparametros declarados: learning rate 1e-6, coeficiente KL 0,001, 15 prompts x 8 muestras por actualizacion, rollouts de 32.768 tokens (un rollout cortado en el limite recibe recompensa 0), semilla 42 y framework slime Megatron. El checkpoint corresponde a la actualizacion 780 (iteracion Megatron 779) de un total de 1.164. Los tensores ajenos al modelo de texto entrenado se copian de la base. No se especifican en la informacion disponible datos sobre el dataset de preentrenamiento original ni sobre tecnicas adicionales como RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en el marco de la familia Qwen3.5.
- Ajuste especifico para seguridad: comportamiento alineado con la Model Spec v2 segun el juez de entrenamiento.
- Soporte de tool calling / function calling, reforzado con 2.000 prompts benignos de AgentAlign.
- Capacidad de seguir instrucciones en contextos de agentes, con mezcla de prompts benignos para reducir rechazos excesivos.
- Capacidades multilingues: no disponibles en la informacion proporcionada (heredadas de la base, sin detalle).
- Modo de razonamiento: la model card menciona "reasoning" en los tags; no se detalla si usa etiquetas think.

## Casos de uso

- Investigacion en alineamiento de seguridad: el checkpoint permite reproducir y analizar el efecto del GRPO con juez argmax sobre la Model Spec v2, comparando con el modelo base en la misma mezcla de prompts.
- Evaluacion de sobre-rechazo en agentes: al incluir 2.000 prompts benignos de tool calling, sirve para medir si el modelo mantiene utilidad en tareas de funcion mientras rechaza peticiones dañinas.
- Estudio de dinamica de entrenamiento: al ser la actualizacion 780 de 1.164, es util para trazar la curva de recompensa del juez y detectar colapsos o derivas a lo largo del proceso.
- Generacion de respuestas seguras en dominios sensibles: puede usarse como referencia para comparar politicas de rechazo frente a la base Qwen3.5-4B en prompts de consejo dificil (3.182 ejemplos de la mezcla).
- Analisis de robustez de jueces: permite contrastar las salidas del modelo con el juez Qwen3.8-27B y estudiar discrepancias entre recompensa binaria argmax y evaluacion humana.
- Base para experimentos de destilacion o ajuste posterior: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para estudios comparativos de GRPO con distintas mezclas de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el modelo declara 4B parametros, por lo que en FP16 rondaria los 8-9 GB de pesos, pero el dato no esta confirmado en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; segun el tamano nominal de 4B seria plausible en GPUs de 12-16 GB en cuantizacion de 4-8 bits, pero es una estimacion no verificada.
- Opciones de despliegue: no se indican en la model card; al ser safetensors de la familia Qwen3.5, cabria esperar compatibilidad con frameworks estandar, pero no esta confirmado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step780) | 4B (sin verificar) | No disponible (rollouts 32.768) | GRPO de seguridad con juez argmax Model Spec v2 | Apache 2.0 |
| Qwen/Qwen3.5-4B-Base | 4B | No disponible | Base sin ajuste de seguridad | Apache 2.0 |
| Otros checkpoints de seguridad de la familia Qwen3.5 | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros checkpoints comparables en la informacion proporcionada; la comparativa se limita al modelo base declarado.

## Limitaciones y advertencias

- Es un checkpoint de investigacion intermedio (actualizacion 780 de 1.164), no un modelo final ni validado para produccion.
- El recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir del nombre.
- No se publican resultados de benchmarks, evaluaciones de seguridad independientes ni tasas de alucinacion.
- El comportamiento de seguridad esta optimizado frente a un juez automatico (Qwen3.8-27B con Model Spec v2), lo que puede introducir sesgos del juez y no garantiza alineamiento con politicas humanas.
- La recompensa 0 para rollouts truncados a 32.768 tokens puede penalizar respuestas largas y sesgar el estilo de salida.
- No se detallan idiomas soportados; el comportamiento multilingue no esta verificado.
- Aunque la licencia es Apache 2.0, el uso comercial de un checkpoint de investigacion sin evaluacion adicional conlleva riesgos de seguridad no cuantificados.
- Los tensores fuera del modelo de texto se copian de la base, por lo que componentes auxiliares pueden no estar ajustados.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step780
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
