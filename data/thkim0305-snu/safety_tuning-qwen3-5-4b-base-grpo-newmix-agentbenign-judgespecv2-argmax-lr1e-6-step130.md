# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step130

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step130 es un checkpoint de investigacion derivado de Qwen/Qwen3.5-4B-Base (revision 1001bb4d), publicado por el usuario thkim0305-SNU. Consiste en un ajuste fino de seguridad mediante GRPO (Group Relative Policy Optimization) en linea, entrenado sobre una mezcla de prompts de seguridad (gap-fill y values-as-knowledge) a la que se anadieron 2.000 prompts de tool calling benigno procedentes de AgentAlign, sumando 17.456 prompts en total. El modelo se presenta como un checkpoint intermedio: la actualizacion 130 de un total de 1.164.

El objetivo del entrenamiento es dotar al modelo base de 4B parametros de comportamientos de seguridad alineados con una especificacion de modelo (Model Spec v2), manteniendo al mismo tiempo la capacidad de invocar herramientas en escenarios benignos. La recompensa la proporciona un juez binario argmax basado en Qwen3.8-27B que evalua las respuestas segun dicha especificacion. Es relevante como ejemplo de pipeline de safety tuning con RL a escala moderada y como artefacto reproducible (seed 42, hiperparametros documentados) para investigacion en alineacion.

Se trata de un checkpoint de investigacion, no de un modelo listo para produccion, y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B-Base); no se detalla en la model card |
| Parametros totales | 4B (segun el nombre del modelo y el modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los rollouts de entrenamiento usan 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 9,3 GB |
| Modelo base | Qwen/Qwen3.5-4B-Base (revision 1001bb4d) |
| Metodo de entrenamiento | GRPO en linea con juez binario argmax (Qwen3.8-27B, Model Spec v2) |
| Hiperparametros | lr 1e-6, KL 0.001, 15 prompts x 8 muestras por actualizacion, seed 42, slime Megatron |
| Checkpoint | Actualizacion 130 (iteracion Megatron 129) de 1.164 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y conserva su arquitectura transformer; los tensores ajenos al modelo de texto entrenado se copian del modelo base. El ajuste se realiza mediante GRPO en linea sobre una mezcla de prompts de seguridad nueva (gap-fill y values-as-knowledge) con 2.000 prompts adicionales de tool calling benigno de AgentAlign. El conjunto total contiene 17.456 prompts: 6.741 daninos, 7.533 benignos y 3.182 de consejo dificil.

La recompensa proviene de un juez binario argmax basado en Qwen3.8-27B que lee la Model Spec v2. Se emplean rollouts de hasta 32.768 tokens; un rollout que se corta al alcanzar el limite recibe recompensa 0. El entrenamiento usa el framework slime sobre Megatron, con 15 prompts y 8 muestras por actualizacion, learning rate 1e-6 y coeficiente KL de 0.001. Este checkpoint corresponde a la actualizacion 130 de 1.164, por lo que es un punto intermedio del proceso de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Qwen3.5-4B-Base.
- Comportamiento de seguridad alineado con la Model Spec v2, entrenado con recompensa de un juez binario.
- Tool calling / function calling en escenarios benignos, reforzado con 2.000 prompts de AgentAlign.
- Manejo de prompts de consejo dificil (3.182 ejemplos en el dataset de entrenamiento).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento (thinking): los tags incluyen "reasoning", pero no se detalla el mecanismo en la model card.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion en alineacion de seguridad: el checkpoint permite analizar la evolucion de las politicas de seguridad a lo largo de las 1.164 actualizaciones de GRPO, comparando este paso 130 con checkpoints posteriores.
- Evaluacion de jueces automaticos: sirve para estudiar como un juez binario argmax basado en Qwen3.8-27B moldea el comportamiento del modelo en prompts daninos, benignos y de consejo dificil.
- Desarrollo de agentes con tool calling seguro: los 2.000 prompts de AgentAlign permiten evaluar si el modelo mantiene la capacidad de invocar herramientas sin degradar sus politicas de seguridad.
- Generacion de respuestas en dominios sensibles: el entrenamiento con 6.741 prompts daninos busca reducir respuestas inseguras en consultas de consejo dificil, util en prototipos de asistentes con filtros de contenido.
- Base para experimentos de safety tuning reproducible: los hiperparametros documentados (seed 42, lr 1e-6, KL 0.001) permiten replicar o extender el pipeline con slime y Megatron.
- Analisis de compromisos seguridad-utilidad: al mezclar prompts benignos y daninos, el modelo es adecuado para medir la perdida de utilidad en tool calling tras el ajuste de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia general para un modelo de 4B parametros en safetensors (9,3 GB de repo), la inferencia en fp16 requiere aproximadamente 8-10 GB de VRAM, pero es una estimacion no confirmada por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 4B en cuantizacion de 4 bits podria caber en GPUs de consumo, pero no hay datos del autor.
- Opciones de despliegue: no se indican en la model card; al ser safetensors, seria compatible con frameworks estandar como vLLM o TGI, pero no esta confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step130 | 4B | no disponible | apache-2.0 | Checkpoint de investigacion, paso 130 de 1.164 |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | apache-2.0 | Modelo base sin ajuste de seguridad |
| Qwen3.8-27B | 27B | no disponible | no disponible | Usado como juez en el entrenamiento, no como modelo comparable directo |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint de investigacion intermedio (paso 130 de 1.164), no un modelo final ni validado para produccion.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento en seguridad ni en utilidad.
- El entrenamiento con recompensa de un juez binario puede introducir sesgos hacia los criterios de la Model Spec v2 y del juez Qwen3.8-27B.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero al ser un checkpoint de investigacion sin validacion, su uso en produccion conlleva riesgos no cuantificados.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0, lo que puede sesgar el comportamiento en contextos muy largos.
- No se detallan cuantizaciones disponibles ni requisitos de hardware confirmados.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step130
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
