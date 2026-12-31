# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step650

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step650 es un checkpoint de investigación publicado por thkim0305-SNU que consiste en un ajuste fino mediante GRPO (Group Relative Policy Optimization) con recompensa basada en un juez LLM, aplicado sobre el modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d). El objetivo es mejorar el comportamiento de seguridad del modelo: reducción de contenido nocivo y aumento de respuestas seguras ante peticiones maliciosas o ambiguas, manteniendo la capacidad de razonamiento del modelo de partida.

El entrenamiento se realizó en línea (online GRPO) sobre una mezcla de 15.456 prompts de seguridad compuesta por 6.741 prompts dañinos, 5.533 benignos y 3.182 de consejo difícil, con recompensa producida por un juez Qwen3.8-27B usando el prompt de evaluación H-Gen y Model Spec v2 con una escala de notas de 0 a 4 (recompensa 1 si la nota es 3 o 4). Se trata de la actualización 650 de 966 de una ejecución de investigación, no de un modelo final ni de un modelo listo para producción.

Es relevante en el momento actual porque documenta una receta reproducible de alineamiento de seguridad mediante RL con juez externo sobre un modelo abierto de la familia Qwen3.5 con licencia Apache 2.0, un enfoque cada vez más utilizado por la comunidad investigadora para sustituir o complementar RLHF clásico. El modelo se asocia a tags safetensors, qwen3_5, safety, grpo y reasoning, y el repo ocupa 9,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (según el modelo base Qwen/Qwen3.5-4B-Base); detalles internos no disponibles |
| Parametros totales | 4B según la designación del modelo base (recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los rollouts de entrenamiento usaron hasta 32.768 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-4B-Base en la revisión 1001bb4d y aplica un ajuste fino con GRPO en modo online, una variante de RL que agrupa múltiples muestras por prompt y normaliza las recompensas dentro del grupo para calcular ventajas. La recompensa proviene de un juez externo basado en Qwen3.8-27B y el prompt H-Gen, que evalúa las respuestas con Model Spec v2 en una escala de 0 a 4 y asigna recompensa 1 cuando la nota es 3 o 4. Hiperparámetros documentados: learning rate 1e-6, coeficiente KL 0,001, 16 prompts con 8 muestras por prompt en cada actualización, rollouts limitados a 32.768 tokens (un rollout truncado por el límite recibe recompensa 0) y semilla 43.

El conjunto de entrenamiento es una mezcla de seguridad con 15.456 prompts: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil, descrita en la model card como «gap-fill + values-as-knowledge». La infraestructura utilizada fue slime Megatron. Los tensores que quedan fuera del modelo de texto entrenado se copian del modelo base. El checkpoint corresponde a la iteración 650 de 966 (iteración de Megatron 649) y está etiquetado explícitamente como checkpoint de investigación; no se documenta en la model card ningún dato sobre arquitectura interna, número de tokens de entrenamiento, preentrenamiento ni otros procesos de post-entrenamiento como SFT o DPO.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5-4B-Base; el tag reasoning indica que el ajuste busca preservar o reforzar la capacidad de razonamiento.
- Comportamiento de seguridad: respuestas rechazadas o redirigidas ante prompts dañinos (6.741 ejemplos en el entrenamiento) y discernimiento frente a consejo difícil (3.182 ejemplos).
- Manejo de prompts benignos (5.533 ejemplos) para evitar sobre-rechazo.
- Capacidad de tool calling / function calling: no disponible y no confirmada para este checkpoint.
- Capacidad multilingüe: no disponible.
- Capacidad de visión o audio: no disponible.
- Modo de razonamiento explícito con etiquetas think: el tag reasoning y el entrenamiento con rollouts de hasta 32.768 tokens sugieren formato de razonamiento tipo Qwen3.5, pero la model card no lo confirma.

## Casos de uso

- Evaluación de técnicas de alineamiento de seguridad: el checkpoint se puede usar como referencia en estudios comparativos de RL con juez LLM, comparando su salida frente al modelo base y frente al checkpoint final de la misma ejecución (iteración 966).
- Investigación sobre trade-off seguridad/útilidad: los tres subconjuntos del dataset de entrenamiento permiten estudiar cómo varía la tasa de rechazo sobre prompts benignos frente a la tasa de rechazo sobre prompts dañinos con distintos checkpoints y hiperparámetros.
- Filtrado y moderación en pipelines internos: como modelo generador de texto de 4B con licencia Apache 2.0, puede desplegarse en entornos controlados de ciencia de datos para generar respuestas seguras en pruebas de estrés de sistemas de moderación.
- Ablación de la penalización KL: con KL 0.001 fijado y 650 actualizaciones, sirve como punto de control para medir la deriva respecto al modelo base cuando se relaja la restricción KL en RL.
- Reproducción de la receta GRPO: la configuración explícita (learning rate, tamaño de grupo 16x8, semilla 43, juez Qwen3.8-27B) permite reproducir o contrastar experimentos de RL a escala 4B con hardware modesto.
- Pruebas de resistencia a jailbreaks: puede someterse a suites de red-team contra el modelo base para cuantificar la ganancia de seguridad obtenida por la iteración 650 antes de llegar a la 966.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card no reporta tasas de rechazo, scores del juez, evaluación en conjuntos de seguridad estándar (por ejemplo, ToxicChat, HarmBench ni similares) ni métricas de utilidad del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4B parámetros según la designación del modelo base, se esperaría que en bf16 requiriese alrededor de 8-10 GB de VRAM sin cuantizar, y bastante menos cuantizado, pero estos valores no están confirmados por el autor y el recuento de parámetros es no verificado.
- GPU recomendadas: no disponibles. Por tamaño nominal de la familia 4B serían candidatas GPU como RTX 4090 o A100, sin confirmación del autor.
- Cabe en GPU de consumo: no confirmado; el modelo está en safetensors de 9,3 GB de repo, por lo que una GPU con al menos ~12 GB de VRAM sería el escenario razonable, pero no se han aportado datos.
- Opciones de despliegue: no disponibles. No hay GGUF ni cuantizaciones publicadas en la información, así que llama.cpp/Ollama no están garantizados; con safetensors se podría usar un servidor estándar del ecosistema Qwen si el checkpoint es compatible con las herramientas de la familia, sin confirmación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Tipo | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Qwen3.5-4B-Base-GRPO...) | 4B (designación, no verificado) | no disponible | apache-2.0 | GRPO de seguridad sobre Qwen3.5-4B-Base | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | apache-2.0 | Modelo base | Hugging Face |
| Checkpoint final de la misma ejecución (iteración 966) | 4B | no disponible | apache-2.0 | GRPO de seguridad | No disponible en la información |
| Qwen3.8-27B (juez usado en el entrenamiento) | 27B | no disponible | no disponible | Juez LLM para recompensas | No disponible en la información |

La única comparación directamente informada por el autor es el modelo base Qwen3.5-4B-Base, sobre el que se aplica la receta GRPO. No hay datos de rendimiento comparado en la información disponible.

## Limitaciones y advertencias

- Es un checkpoint de investigación intermedio (actualización 650 de 966) y la model card indica explícitamente "Research checkpoint"; no está validado para producción.
- Puede presentar sobre-rechazo de peticiones legítimas, dado que el entrenamiento incluye penalización de respuestas en prompts benignos y de consejo difícil, aunque el equilibrio exacto no se ha medido en la model card.
- Riesgo de alucinación: no disponible; no hay evaluación reportada del modelo en tareas factuales tras el ajuste GRPO.
- El modelo juez (Qwen3.8-27B con prompt H-Gen y Model Spec v2) introduce sesgos propios; las notas 3-4 como criterio de recompensa pueden favorecer respuestas evasivas o estilos específicos.
- Riesgo de deriva respecto al modelo base por RL con KL 0,001 bajo; la magnitud de la degradación de capacidades generales no está cuantificada.
- Si un rollout se trunca a 32.768 tokens recibe recompensa 0, lo que puede penalizar respuestas largas o tareas que requieran razonamiento extenso.
- No se indican idiomas soportados; el comportamiento fuera del inglés no está documentado.
- La licencia apache-2.0 permite uso comercial, pero la ausencia de evaluaciones de seguridad estandarizadas hace recomendable validación adicional antes de reutilizar el checkpoint.
- El recuento de parámetros de 4B procede de la designación del modelo base y no está verificado; el tamaño real de pesos y la VRAM necesaria no se han confirmado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step650
- Modelo base Qwen/Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio del autor en Hugging Face: https://huggingface.co/thkim0305-SNU
- Otras referencias (papers, blogs, repositorios, demos): no disponibles en la información proporcionada.
