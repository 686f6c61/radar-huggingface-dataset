# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step585

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step585 es un checkpoint de investigación publicado por el usuario thkim0305-SNU (Universidad Nacional de Seúl) que consiste en un ajuste fino con GRPO en línea del modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) para alineamiento de seguridad. El entrenamiento se realizó sobre una mezcla nueva de 15.456 instrucciones de seguridad (6.741 dañinas, 5.533 benignas y 3.182 de consejo difícil), recompensadas por un juez Qwen3.8-27B que aplica un prompt de evaluación H-Gen con Model Spec v2 y una escala de notas de 0 a 4.

La relevancia de esta publicación es metodológica: documenta un pipeline de RL en línea con rollouts de 32.768 tokens, recompensa binaria (1 si la nota del juez es 3 o 4) y KL de 0,001, ejecutado con slime Megatron. El checkpoint corresponde a la actualización 585 (iteración 584 de Megatron) de un total de 966 previstas, por lo que es un punto intermedio de entrenamiento y no un modelo final.

Se trata, por tanto, de un artefacto experimental con fines de investigación en seguridad y razonamiento, con licencia Apache 2.0 heredada del modelo base, pero sin publicación de evaluaciones comparativas ni de la configuración completa de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer), heredada del base Qwen/Qwen3.5-4B-Base; detalles internos no disponibles |
| Parametros totales | 4B segun el identificador del modelo (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; rollouts de entrenamiento configurados a 32.768 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Revision del modelo base | 1001bb4d (Qwen/Qwen3.5-4B-Base) |
| Metodo de ajuste | GRPO en linea (slime Megatron) |
| Checkpoint | actualizacion 585 de 966 (iteracion Megatron 584) |
| Hiperparametros documentados | lr 1e-6, KL 0,001, 16 prompts x 8 muestras por update, seed 43 |

## Arquitectura y entrenamiento

El modelo es un transformer Qwen3.5 de aproximadamente 4B parámetros, inicializado desde Qwen/Qwen3.5-4B-Base en la revisión 1001bb4d y ajustado mediante GRPO (Group Relative Policy Optimization) en línea con el framework slime sobre Megatron. Los tensores ajenos al modelo de texto entrenado se copian directamente del modelo base, de modo que el cambio respecto al original se concentra en los pesos del tronco de texto.

El dataset de entrenamiento es una mezcla nueva de 15.456 prompts de seguridad con tres componentes: 6.741 solicitudes dañinas, 5.533 benignas y 3.182 de consejo difícil, descrita como «gap-fill + values-as-knowledge». La recompensa la produce un juez Qwen3.8-27B con el prompt de evaluación H-Gen y Model Spec v2, que asigna notas de 0 a 4 y otorga recompensa 1 cuando la nota es 3 o 4. Cada actualización consume 16 prompts con 8 muestras por prompt, con rollouts limitados a 32.768 tokens; un rollout truncado en el límite recibe recompensa 0. El coeficiente de penalización KL es 0,001 y el aprendizaje se fijó con lr 1e-6 y semilla 43. No se documenta el número de tokens totales de entrenamiento ni la composición lingüística del dataset.

## Capacidades

- Generación de texto en el dominio de seguridad y moderación, orientada a contestar de forma alineada ante solicitudes dañinas, benignas y de consejo difícil.
- Razonamiento en modo explícito: los tags del repositorio incluyen «reasoning» y los rollouts de entrenamiento alcanzan 32.768 tokens, lo que indica que el modelo se optimizó en escenarios de cadena de razonamiento larga.
- Comportamiento de rechazo selectivo: al entrenarse con ejemplos benignos (5.533) junto a dañinos (6.741), persigue distinguir la negativa legítima de la sobre-rechazo.
- Capacidades heredadas del base Qwen3.5-4B-Base (idiomas, tool calling, código, matemáticas): no documentadas en la model card de este checkpoint.
- Soporte de agentes y multi-step reasoning: no disponible en la documentación proporcionada.
- Capacidades multimodales o de audio: no disponibles.

## Casos de uso

- Evaluación de pipelines de seguridad: el checkpoint permite medir cómo evolucona la tasa de cumplimiento de especímenes dañinos frente a benignos a lo largo de un entrenamiento GRPO, usando la misma mezcla y el mismo juez como banco de pruebas reproducible.
- Investigación en RLHF/GRPO: sirve como caso de estudio de un setup concreto (16x8 muestras, KL 0,001, rollouts de 32.768 tokens) para comparar estabilidad y recompensas frente a otras configuraciones de entrenamiento de seguridad.
- Destilación de jueces de seguridad: las respuestas etiquetadas generadas por el modelo bajo el prompt H-Gen (notas 0-4) pueden usarse para entrenar clasificadores o modelos de recompensa más pequeños.
- Ajuste de modelos de moderación en producción: al estar basado en un modelo de 4B con licencia Apache 2.0, puede integrarse en servicios de filtrado de contenido con requisitos de presupuesto moderado, tras validación propia.
- Estudio de compromisos entre seguridad y capacidad: el checkpoint intermedio permite analizar la degradación o mejora de tareas generales durante el alineamiento de seguridad.
- Fines académicos de reproducibilidad: el nombre del repositorio codifica semilla, learning rate, tamaño de batch y número de pasos, lo que facilita reproducir o extender los experimentos desde slime Megatron.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe únicamente la recompensa del juez (nota 3 o 4 = recompensa 1) y la configuración de entrenamiento, pero no incluye métricas agregadas como Accuracy, MMLU, HumanEval o tasas de rechazo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; según el tamaño del repo (9,3 GB) y los parámetros indicados (~4B), la inferencia en FP16 requiere aproximadamente 8-9 GB de VRAM de forma orientativa, dato no verificado.
- GPU recomendadas: no disponibles; por el tamaño del modelo, cabría en GPUs consumer de gama alta (p. ej. RTX 4090, 24 GB) en cuantizacion de 8 bits o inferiores, pero no hay guía del autor.
- Opciones de despliegue: no disponibles (no se publican scripts de vLLM, llama.cpp, Ollama ni TGI; el formato safetensors permite usar frameworks de transformadores estándar).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO... (step 585) | ~4B (sin verificar) | no disponible | Apache 2.0 | Checkpoint intermedio de GRPO, paso 585/966, sin benchmarks |
| Qwen/Qwen3.5-4B-Base | ~4B (sin verificar) | no disponible | Apache 2.0 | Modelo base sin ajuste de seguridad; origen directo del checkpoint |
| Otros modelos de seguridad de 4B | no disponible | no disponible | no disponible | No se dispone de información de modelos comparables en la documentación |

No se han encontrado en la información proporcionada modelos comparables con datos verificables; la comparación más directa es con su propio modelo base Qwen/Qwen3.5-4B-Base.

## Limitaciones y advertencias

- Es un checkpoint de investigación a mitad de entrenamiento (paso 585 de 966), por lo que no debe tratarse como un modelo finalizado ni listo para producción.
- El número de parámetros (4B) está tomado del identificador y no ha sido verificado; no se debe inferir VRAM a partir de él.
- La alineación depende de un juez Qwen3.8-27B y de un prompt concreto (H-Gen, Model Spec v2), que introduce sesgos y errores del propio juez.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0, lo que puede penalizar respuestas correctas pero largas y sesgar el comportamiento hacia respuestas más cortas.
- El entrenamiento cubre únicamente inglés (el dataset se describe con números y no se indican idiomas); el rendimiento multilingüe no está documentado.
- No hay evaluación pública de sobre-rechazo ni de utilidad en tareas generales; no se puede asegurar que las capacidades del modelo base se conserven intactas.
- Licencia Apache 2.0 heredada del modelo base, pero conviene revisar los términos del modelo base Qwen/Qwen3.5-4B-Base antes de uso comercial.
- Riesgo de alucinación no evaluado y no documentado.
- Descargas y likes del repositorio son 0 en el momento de la publicación; no hay evidencia externa de uso o validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step585
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
