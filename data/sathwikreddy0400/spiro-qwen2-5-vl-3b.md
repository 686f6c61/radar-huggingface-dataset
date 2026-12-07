# sathwikreddy0400/SPIRO-Qwen2.5-VL-3B

## Resumen

SPIRO-Qwen2.5-VL-3B es un adaptador LoRA para el modelo vision-language Qwen2.5-VL-3B-Instruct, desarrollado por sathwikreddy0400. Su proposito es reducir las alucinaciones en la generacion de descripciones detalladas de imagenes. El adaptador se entrena con SPIRO (Mitigating Hallucinations in Vision-Language Models using Probes as Rewards), un metodo de aprendizaje por refuerzo en el que la senal de recompensa proviene exclusivamente de pequenas sondas (probes) entrenadas sobre los estados ocultos del propio modelo base congelado.

La relevancia de este modelo radica en que elimina la dependencia de modelos jueces externos, detectores de objetos o anotaciones de ground-truth durante la fase de RL. En su lugar, tres cabezas MLP sobre la capa 27 del modelo base estiman la probabilidad de que un fragmento de texto nombre un objeto, de que ese objeto este ausente en la imagen y de que el fragmento sea alucinado. Estas senales se combinan en una funcion de recompensa que se optimiza mediante GRPO.

El adaptador mantiene intacto el codificador visual y solo modifica las proyecciones query, key, value y output del modelo de lenguaje. El modelo base, Qwen2.5-VL-3B-Instruct, es un transformer multimodal de aproximadamente 3.000 millones de parametros con soporte de contexto largo y capacidades de razonamiento visual, desarrollado por el equipo Qwen de Alibaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen2.5-VL-3B-Instruct (transformer multimodal con vision encoder) |
| Parametros totales | no disponible (adaptador LoRA de rango 16 sobre modelo base de ~3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles (en) |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors (adapter_model.safetensors) + reward_probe.pt |

## Arquitectura y entrenamiento

El adaptador LoRA tiene rango 16 y alpha 32, y se aplica sobre las proyecciones query, key, value y output del modelo de lenguaje de Qwen2.5-VL-3B-Instruct. El codificador visual permanece congelado. El repositorio incluye ademas `reward_probe.pt`, que contiene las tres sondas (claim, object y hallucination), su calibracion y los parametros de recompensa, cargables mediante `src/rl/grpo_reward.py` del repositorio de codigo.

El entrenamiento con SPIRO funciona en dos fases. Primero, cada caption se divide en tramos de cinco tokens y se representa por la media de sus estados ocultos en la capa 27 del modelo base congelado. Sobre esas representaciones se entrenan offline tres cabezas MLP con 8.000 captions muestreados del modelo base para 1.000 imagenes de COCO train2014: una sonda de claim (si el tramo nombra por primera vez una categoria de objeto COCO), una sonda de objeto (si ese objeto esta ausente en la imagen, con etiquetas de anotaciones COCO) y una sonda de alucinacion (si un juez GPT-5.1 marco el tramo como alucinado). La recompensa combina estas senales con los parametros tau=0.35, theta=0.3, lambda=0.1 y tau_r=0.35, comparando cada caption solo con los demas captions muestreados para la misma imagen y recortados a la misma longitud.

La optimizacion se realiza con GRPO usando TRL 0.29 durante 300 pasos. En cada paso se procesan 4 imagenes con 8 captions muestreados por imagen (temperatura 1.0, top-p 0.95), con un presupuesto de 200 tokens por completion, learning rate de 2e-5 y coeficiente KL de 0.04. Cada ejecucion ve 1.200 imagenes no etiquetadas de COCO train2014 y la semilla de entrenamiento es 42. El adaptador fue probado con transformers 5.5.0 y peft 0.18.1, con imagenes limitadas a 1.003.520 pixeles (max_pixels).

## Capacidades

- Generacion de descripciones detalladas de imagenes en ingles con menor tasa de alucinacion que el modelo base.
- Razonamiento visual y respuesta a preguntas sobre imagenes (heredado de Qwen2.5-VL-3B-Instruct).
- Generacion de texto y conversacion multi-turno multimodal.
- Capacidad de image-text-to-text segun el pipeline declarado.
- Entrenado y evaluado especificamente con el prompt "Describe this image in detail."
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para el adaptador (depende del modelo base).
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada para el adaptador.
- Capacidades multilingues: limitadas al ingles segun la model card (el modelo base soporta mas idiomas, pero el adaptador solo fue entrenado y evaluado en ingles).
- Thinking mode, vision o audio: vision si (heredada del base); thinking mode y audio no disponibles.

## Casos de uso

- Descripcion automatica de imagenes para accesibilidad: el adaptador genera descripciones detalladas en ingles con menos afirmaciones sobre objetos ausentes, lo que mejora la fiabilidad de los textos alternativos generados para personas con discapacidad visual.
- Moderacion y auditoria de contenido visual: al reducir la invencion de objetos, las descripciones generadas sirven como base mas fiable para pipelines de revision que necesitan saber que hay realmente en una imagen.
- Etiquetado y anotacion asistida de datasets: el modelo puede pre-anotar descripciones de imagenes en ingles con menor tasa de objetos fantasma, reduciendo el trabajo de correccion manual en la construccion de datasets de vision.
- Investigacion en mitigacion de alucinaciones: el repositorio incluye las sondas y el codigo de recompensa, lo que permite reproducir el metodo SPIRO y experimentar con otras funciones de recompensa o modelos base.
- Generacion de captions para catalogos de producto: en dominios donde los objetos son bien conocidos (similar a las categorias COCO), el adaptador produce descripciones mas fieles y evita mencionar elementos que no aparecen en la foto.
- Evaluacion comparativa de modelos vision-language: sirve como referencia de un modelo de 3B afinado para reducir alucinaciones, util para comparar con el base y con otros adaptadores en tareas de fidelidad descriptiva.
- Prototipado de asistentes visuales en ingles: integrable via PEFT y transformers en entornos de investigacion con GPUs consumer, gracias al tamano de 3B del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (aun sin publicar, con campos TODO en la cita) para la evaluacion y sus limitaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en bfloat16 requiere aproximadamente 6-7 GB de VRAM para los pesos, mas memoria para activaciones y el procesador de vision; en cuantizacion de 4 bits puede reducirse a unos 2-3 GB (estimacion orientativa, no confirmada en la informacion proporcionada).
- GPU recomendadas: el ejemplo de la model card usa `device_map="auto"` con dtype bfloat16, por lo que cabe en GPUs con 8-16 GB o mas; una RTX 4090 (24 GB) o A100/H100 son suficientes y sobradas para el modelo base.
- Cabe en GPU consumer: si, previsiblemente en RTX 3090, RTX 4090, RTX 4080 y GPUs con 8 GB o mas en cuantizacion (estimacion no confirmada).
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPIRO-Qwen2.5-VL-3B | ~3B (base) + LoRA r16 | no disponible | Reduccion de alucinaciones via RL con probes | qwen-research | Hugging Face (0 descargas) |
| Qwen2.5-VL-3B-Instruct | ~3B | no disponible | Modelo base multimodal generalista | qwen-research | Hugging Face (modelo oficial) |
| Otros adaptadores anti-alucinacion para VLM | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas especificas de mitigacion de alucinaciones no esta disponible en la informacion proporcionada. El unico punto de referencia claro es el modelo base Qwen2.5-VL-3B-Instruct, del que este adaptador es una derivacion.

## Limitaciones y advertencias

- El adaptador reduce las alucinaciones en descripciones detalladas de imagenes, pero no las elimina por completo.
- Fue entrenado y evaluado unicamente en ingles y para la tarea de descripcion de imagenes; su comportamiento en otros idiomas o tareas no esta validado.
- El prompt de entrenamiento y evaluacion es especifico ("Describe this image in detail."); otros prompts pueden degradar el efecto del adaptador.
- Las imagenes se limitaron a 1.003.520 pixeles durante el entrenamiento; resoluciones muy superiores pueden alterar el comportamiento.
- Las sondas de recompensa se entrenaron con categorias de objeto de COCO y con juicios de un modelo GPT-5.1, lo que puede introducir sesgos hacia ese vocabulario y ese criterio de anotacion.
- Riesgo de alucinacion residual: persiste, aunque atenuado, especialmente en escenas con objetos no representados en COCO.
- Licencia qwen-research: es una licencia de investigacion con restricciones; el uso comercial requiere revisar los terminos de la Qwen Research License enlazados en la model card.
- El paper asociado no esta publicado (cita con campos TODO), por lo que no hay evaluacion revisada por pares disponible.
- El repositorio tiene 0 descargas y 0 likes, y el tamano reportado es 0.0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o accesibles.
- No hay datos publicados de benchmarks ni de latencia/throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sathwikreddy0400/SPIRO-Qwen2.5-VL-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
- Codigo de SPIRO: https://github.com/vishnusathwikreddy/SPIRO
- Paper: no disponible (cita con campos TODO en la model card)
