# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step1091

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step1091 es un checkpoint de investigacion publicado por thkim0305-SNU que aplica un ajuste fino de seguridad mediante GRPO en linea sobre el modelo base Qwen/Qwen3.5-4B-Base (revision 1001bb4d). El entrenamiento utiliza una mezcla nueva de prompts de seguridad (relleno de huecos y valores como conocimiento) a la que se anaden 2.000 prompts benignos de tool calling de AgentAlign, hasta un total de 17.456 prompts. La recompensa la proporciona un juez Qwen3.8-27B con prompt de evaluacion H-Gen y Model Spec v2, otorgando recompensa 1 cuando la calificacion alcanza 3 o 4 en una escala de 0 a 4.

El checkpoint corresponde a la actualizacion 1091 de 1091 (iteracion 1090 de Megatron) de un ciclo de RL en linea con lr 1e-6, KL 0.001, 16 prompts x 8 muestras por actualizacion, rollouts de 32.768 tokens y semilla 42, ejecutado con slime Megatron. Los tensores ajenos al modelo de texto entrenado se copian del modelo base. Es un artefacto de investigacion, no un modelo de produccion, con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | no disponible (el identificador indica 4B; el recuento no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (rollouts de entrenamiento de 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y se somete a un ajuste fino con GRPO en linea. La mezcla de prompts suma 17.456 ejemplos: 6.741 daninos, 7.533 benignos y 3.182 de consejo dificil, repartidos en dos componentes de disenno (relleno de huecos y valores como conocimiento) mas 2.000 prompts benignos de tool calling procedentes de AgentAlign para reducir el sesgo de sobre-rechazo en escenarios de agente.

La sennal de recompensa es binaria y la emite un juez Qwen3.8-27B con prompt H-Gen y Model Spec v2: se asigna 1 si la calificacion es 3 o 4 y 0 en caso contrario; los rollouts truncados al limite de 32.768 tokens reciben recompensa 0. Los hiperparametros del ciclo son lr 1e-6, coeficiente KL 0.001, 16 prompts con 8 muestras por actualizacion y semilla 42, con infraestructura slime Megatron. El estado publicado es la actualizacion 1091 de 1091. La model card no detalla la composicion del dataset base previo, el volumen de tokens de preentrenamiento ni la existencia de fases de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y razonamiento en el dominio de seguridad y moderacion.
- Soporte de tool calling y function calling, reforzado con prompts benignos de AgentAlign.
- Respuesta a prompts de consejo dificil con el marco Model Spec v2 del juez.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision, audio o thinking mode: no disponibles.
- Uso como checkpoint de investigacion para analizar el efecto del GRPO sobre el equilibrio entre rechazo de contenido danino y utilidad en tareas de agente.

## Casos de uso

- Evaluacion de investigacion sobre seguridad: comparar este checkpoint con el Qwen3.5-4B-Base y con otras iteraciones para medir el desplazamiento de la tasa de rechazo en prompts daninos y benignos.
- Filtrado de prompts en pipelines de datos: usarlo como modelo de referencia de bajo coste para clasificar solicitudes de consejo dificil antes de enviarlas a un modelo mayor.
- Pruebas de regresion de tool calling: verificar que el ajuste de seguridad no degrada la emision de llamadas a herramientas en escenarios benignos, gracias a los 2.000 prompts AgentAlign incluidos.
- Investigacion sobre recompensas basadas en jueces: reproducir el esquema H-Gen y Model Spec v2 con un juez Qwen3.8-27B para estudiar sensibilidad al umbral de calificacion 3-4.
- Base para ablaciones de hiperparametros: usar el checkpoint como punto de partida para variar lr, KL o el numero de prompts por actualizacion.
- Analisis de rollouts largos: estudiar el efecto del limite de 32.768 tokens con recompensa 0 en los truncados sobre el comportamiento de razonamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El identificador indica 4B parametros, pero el recuento no esta verificado y no se ofrecen datos de cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: solo se documenta el formato safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step1091 | no disponible (indica 4B) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | no disponible | no disponible en la informacion | modelo base referenciado |
| Qwen3.8-27B (juez) | no disponible | no disponible | no disponible | no disponible en la informacion | utilizado solo como juez |

## Limitaciones y advertencias

- Es un checkpoint de investigacion (actualizacion 1091 de 1091) sin benchmarks publicados ni validacion externa; no debe asumirse calidad de produccion.
- La recompensa depende de un juez Qwen3.8-27B con prompt especifico: el comportamiento puede estar sobreajustado a ese evaluador y al umbral 3-4.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0, lo que puede introducir sesgos de longitud en el ajuste.
- Riesgo de sobre-rechazo o de rechazo insuficiente segun como generalice la mezcla de prompts; sin datos de evaluacion de falsos positivos.
- Sesgos conocidos: no disponibles.
- Idiomas y cobertura linguistica: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion, pero el artefacto se presenta como checkpoint de investigacion.
- El numero de descargas y likes es 0 al momento del registro; no hay evidencia de uso comunitario.
- Los tensores ajenos al modelo de texto se copian del base, por lo que cualquier limitacion del base persiste.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step1091
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Otros enlaces (paper, blog, repositorio, demo): no disponibles en la informacion proporcionada.
