# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step520

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step520 es un checkpoint experimental de ajuste fino orientado a seguridad, derivado del modelo base Qwen3.5-4B-Base de Qwen, desarrollado por el usuario thkim0305-SNU. El modelo se ha entrenado mediante GRPO (Group Relative Policy Optimization) en un regimen online sobre una mezcla de 15.456 prompts de seguridad que incluye 6.741 prompts daninos, 5.533 benignos y 3.182 de consejo dificil, evaluados por un juez Qwen3.8-27B con prompt de juicio H-Gen y Model Spec v2.

La relevancia de este checkpoint es metodologica: documenta con precision el proceso de RL (learning rate 1e-6, KL 0.001, 16 prompts x 8 muestras por actualizacion, rollouts de hasta 32.768 tokens, semilla 43, framework slime sobre Megatron) y se publica como checkpoint de investigacion en la iteracion 520 de un total de 966. No se trata de un modelo pensado para produccion, sino de material reproducible para estudiar tecnicas de safety tuning con refuerzo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles especificos no disponibles |
| Parametros totales | No disponible (el identificador del modelo refiere a 4B, dato sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los rollouts de entrenamiento alcanzan 32.768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B-Base (revision 1001bb4d) |
| Metodo de entrenamiento | GRPO online |
| Juez de recompensa | Qwen3.8-27B con prompt H-Gen y Model Spec v2 |
| Paso de entrenamiento | 520 de 966 (iteracion Megatron 519) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-4B-Base (revision 1001bb4d) y se ajusta con GRPO en modalidad online. La senal de recompensa la produce un juez de la familia Qwen3.8 de 27.000 millones de parametros que aplica un prompt de evaluacion H-Gen con Model Spec v2 y una escala de nota de 0 a 4; el modelo recibe recompensa 1 si la nota es 3 o 4. El entrenamiento utiliza un learning rate de 1e-6, coeficiente KL de 0.001, 16 prompts con 8 muestras cada uno por actualizacion y rollouts de hasta 32.768 tokens, con recompensa 0 para los rollouts que se cortan al alcanzar el limite. La semilla es 43 y el stack de entrenamiento es slime sobre Megatron.

Los tensores ajenos al modelo de texto entrenado se copian del modelo base sin modificacion. Este es el paso 520 (iteracion Megatron 519) de una carrera de 966 pasos. La mezcla de prompts combina tres categorias: prompts daninos (6.741), benignos (5.533) y de consejo dificil (3.182). La model card etiqueta el checkpoint como "research checkpoint".

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Qwen3.5-4B-Base.
- Ajuste especifico de seguridad: el entrenamiento penaliza respuestas a prompts daninos y de consejo dificil segun la evaluacion del juez.
- Capacidad de seguir el formato de juicio H-Gen y Model Spec v2 durante el entrenamiento, aunque el alcance de estas conductas en inferencia no esta evaluado en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo "thinking": la model card menciona reasoning en las etiquetas y el entrenamiento usa rollouts largos, pero no se documenta un modo explicito ni etiquetas think concretas.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion reproduceble de safety tuning con RL: el checkpoint permite contrastar los hyperparametros publicados (lr 1e-6, KL 0.001, batch 16x8, semilla 43) frente a otros pasos de la misma carrera para analizar la evolucion de la alineacion con el juez.
- Analisis de la eficacia de jueces de recompensa en GRPO: al usar un juez Qwen3.8-27B con prompt H-Gen y escala 0-4, el checkpoint sirve para estudiar como la rubrica influye en el comportamiento del modelo entrenado.
- Estudio de prompts de consejo dificil: la mezcla incluye 3.182 prompts de consejo dificil, un caso de frontera entre utilidad y seguridad; el modelo permite analizar como se comporta ante peticiones ambiguas en las que se espera contenido util pero sensible.
- Evaluacion de coste computacional de rollouts largos: los rollouts de hasta 32.768 tokens y la penalizacion por corte permiten comparar la relacion entre limite de contexto y eficacia del aprendizaje.
- Baseline para comparar politicas de alineacion: el checkpoint puede emplearse como punto de partida o referencia frente a variantes con distintos mixes de prompts, distintas tasas de aprendizaje o distintos jueces.
- Analisis de reproduccion de semillas: el identificador incluye la semilla 43, lo que facilita comprobar la estabilidad del entrenamiento GRPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 9,3 GB en safetensors, dato que no permite confirmar la huella exacta en memoria sin la arquitectura y el numero real de parametros.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el identificador sugiere un tamano de 4B parametros sin verificar, pero no se documenta la viabilidad en tarjetas de consumo.
- Herramientas de despliegue: no disponible en la informacion proporcionada (tags de safetensors, sin GGUF ni cuantizaciones documentadas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se describen modelos comparables, ni resultados de benchmarks del modelo o de posibles alternativas, en la informacion proporcionada. La unica referencia es el modelo base Qwen/Qwen3.5-4B-Base, del que este checkpoint deriva y del que no se aportan metricas comparativas.

## Limitaciones y advertencias

- Checkpoint de investigacion: la model card lo describe explicitamente como "research checkpoint", no como un modelo listo para produccion.
- Entrenamiento parcial: el paso 520 de 966 significa que la carrera no ha finalizado y el estado del modelo no representa el punto final del proceso.
- Datos de evaluacion ausentes: no hay benchmarks ni pruebas de seguridad independientes en la informacion disponible.
- Riesgo de sesgo y alucinacion: no documentado; al ser un ajuste sobre un modelo base sin evaluacion publica, no se puede garantizar el comportamiento en dominios sensibles.
- Idioma y contexto: no se especifican idiomas ni longitud de contexto efectiva, por lo que no se recomienda su uso en entornos multilingues o conversaciones extensas sin validacion previa.
- Entrenamiento cortado a 32.768 tokens: los rollouts que alcanzaban el limite recibian recompensa 0, lo que puede inducir sesgos de conducta en respuestas largas.
- Licencia: Apache 2.0, que permite uso comercial con obligaciones de atribucion, aunque las limitaciones tecnicas y la ausencia de evaluacion desaconsejan su uso productivo.
- Dependencia del juez: el comportamiento del modelo esta condicionado a la rubrica H-Gen y Model Spec v2 de un juez Qwen3.8-27B, con posibles artefactos de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step520
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
