# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step585

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step585 es un checkpoint de investigación publicado por thkim0305-SNU, resultado de un ajuste fino con refuerzo por política (GRPO, Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d). El objetivo del entrenamiento es el alineamiento de seguridad: se optimiza el comportamiento del modelo frente a peticiones dañinas, benignas y de consejo difícil, usando como señal de recompensa un juez automático basado en Qwen3.8-27B con el prompt de evaluación H-Gen y Model Spec v2.

El entrenamiento se realizó en línea con una mezcla de 17.456 prompts (6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil), a la que se añadieron 2.000 prompts benignos de tool calling procedentes de AgentAlign. La recompensa se asigna con una escala de 0 a 4, otorgando recompensa 1 cuando la nota del juez es 3 o 4. Este checkpoint corresponde a la actualización 585 de un total de 1.091 (iteración Megatron 584).

Es relevante porque documenta una receta reproducible de safety tuning con RL aplicada a un modelo de 4B parámetros, un tamaño que permite experimentación académica y despliegue en hardware moderado, y porque incorpora ejemplos de tool calling benigno para evitar que el ajuste de seguridad degrade la capacidad de uso de herramientas. Se trata explícitamente de un checkpoint de investigación, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según el modelo base Qwen/Qwen3.5-4B-Base) |
| Parametros totales | No disponible (el nombre del checkpoint indica 4B; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (longitud de los rollouts de entrenamiento; no se confirma como contexto máximo de inferencia) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer de la familia Qwen3.5, y se ajusta mediante GRPO en línea (online RL). El algoritmo muestrea 16 prompts con 8 respuestas cada uno por actualización, con rollouts de hasta 32.768 tokens; un rollout que se corta al alcanzar el límite recibe recompensa 0. Los hiperparámetros documentados son learning rate 1e-6, coeficiente KL 0.001 y semilla 42, y el entrenamiento se ejecutó con el framework slime sobre Megatron.

La señal de recompensa proviene de un juez Qwen3.8-27B que evalúa cada respuesta con el prompt H-Gen y Model Spec v2 en una escala de 0 a 4, asignando recompensa 1 si la nota es 3 o 4. El conjunto de prompts mezcla 6.741 casos dañinos, 7.533 benignos y 3.182 de consejo difícil, más 2.000 prompts benignos de tool calling de AgentAlign, con el propósito declarado de cubrir huecos (gap-fill) y tratar los valores como conocimiento. Los tensores ajenos al modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generación de texto y razonamiento en el dominio de seguridad y consejo, orientada por el ajuste con GRPO.
- Manejo de peticiones dañinas, benignas y de consejo difícil, según la composición del dataset de entrenamiento.
- Tool calling / function calling: el entrenamiento incluye 2.000 prompts benignos de AgentAlign para preservar esta capacidad.
- Capacidades multilingües: no disponible.
- Modo de razonamiento: el checkpoint se etiqueta con "reasoning" y el entrenamiento usa rollouts largos; no se detalla si emplea etiquetas think.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Evaluación académica de recetas de safety tuning: el checkpoint permite reproducir y comparar el efecto de GRPO con juez automático sobre un modelo de 4B, usando los hiperparámetros documentados (lr 1e-6, KL 0.001, 16x8 muestras).
- Investigación sobre trade-off seguridad-utilidad: al incluir prompts benignos de tool calling, sirve para medir si el ajuste de seguridad degrada la capacidad de invocar herramientas.
- Clasificación y filtrado de respuestas en pipelines de datos: el modelo puede usarse como generador candidato en experimentos de anotación de seguridad, siempre que se valide su calidad frente al juez de referencia.
- Base para ablaciones de mezcla de datos: la composición 6.741/7.533/3.182 permite estudiar el impacto de cada subconjunto en el comportamiento final.
- Pruebas de robustez frente a jailbreaks en entornos de laboratorio: el ajuste con recompensa basada en Model Spec v2 lo hace adecuado para medir resistencia a peticiones dañinas.
- Prototipado de asistentes con tool calling en entornos controlados: el tamaño de 4B y la licencia Apache 2.0 facilitan experimentos locales antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El nombre del checkpoint indica 4B parámetros y el repo ocupa 9,3 GB en safetensors; una estimación orientativa sería de aproximadamente 8-10 GB en fp16/bf16 y de 3-5 GB con cuantización de 4 bits, pero no está confirmada por el autor.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar ejecución en GPUs consumer de gama alta (por ejemplo, RTX 4090) y en GPUs de datacenter (A100, H100), pero no hay datos publicados.
- Cabe en GPU consumer: probablemente sí en tarjetas con 8 GB o más en cuantización de 4 bits, sin confirmación del autor.
- Opciones de despliegue: no disponibles (no se publican pesos GGUF; vLLM, TGI, llama.cpp u Ollama requerirían conversión previa).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO (este) | ~4B (según nombre, no verificado) | 32.768 en rollouts | GRPO con juez Qwen3.8-27B, 17.456 prompts | Apache 2.0 | Checkpoint de investigación, 0 descargas |
| Qwen/Qwen3.5-4B-Base | ~4B | no disponible | Preentrenamiento base | Apache 2.0 | Modelo base público en HF |
| Alternativas de safety tuning de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos de la misma categoría no está disponible en la información proporcionada; el único punto de referencia documentado es el propio modelo base Qwen/Qwen3.5-4B-Base.

## Limitaciones y advertencias

- Es un checkpoint de investigación (update 585 de 1.091), no un modelo final ni validado para producción.
- Sesgos conocidos: no disponibles; el ajuste con un juez automático puede heredar los sesgos de Qwen3.8-27B y de Model Spec v2.
- Riesgo de alucinación: no cuantificado; no hay benchmarks publicados.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados; el contexto de 32.768 tokens corresponde a los rollouts de entrenamiento y no se confirma como ventana de inferencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación sin evaluación publicada, su uso en producción conlleva riesgo no medido.
- Caveat de entrenamiento: un rollout cortado al límite de 32.768 tokens recibe recompensa 0, lo que puede penalizar respuestas largas legítimas.
- Los tensores fuera del modelo de texto entrenado se copian del base, por lo que componentes no textuales no han sido ajustados.
- El recuento de parámetros del repo no está verificado; no deben inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step585
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
