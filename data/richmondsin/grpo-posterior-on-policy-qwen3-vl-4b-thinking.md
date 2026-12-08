# richmondsin/grpo-posterior-on-policy-qwen3-vl-4b-thinking

## Resumen

grpo-posterior-on-policy-qwen3-vl-4b-thinking es un ajuste fino del modelo multimodal Qwen/Qwen3-VL-4B-Thinking, desarrollado por Richmond Sin Jing Xuan en el marco del proyecto RLVB (Reinforcement Learning with Verifiable Beliefs) del grupo DECLARE Lab. El modelo parte de la arquitectura Qwen3-VL de 4.437.815.808 parametros y aplica un entrenamiento de refuerzo GRPO en politica (on-policy) sobre tareas de razonamiento multimodal, con el objetivo de que el agente actue de acuerdo con sus propias creencias verificables en lugar de responder de forma "perezosa" contra ellas.

La contribucion principal no es una arquitectura nueva, sino un procedimiento de entrenamiento: el articulo asociado (arXiv:2611.32884) estudia como el aprendizaje por refuerzo con recompensas verificables puede corregir el sesgo de agentes que responden en contra de lo que creen. Este checkpoint concreto corresponde a la actualizacion 46 (la ultima de la ejecucion) de un adaptador LoRA fusionado en los pesos base en bf16.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de RL sobre modelos vision-lenguaje pequenos (4B) con contexto largo y modo thinking, y porque publica el resultado como pesos completos fusionados, lo que facilita su evaluacion directa sin necesidad de gestionar adaptadores. El repositorio tiene 46 descargas y 2 likes en el momento de la consulta, y el modelo se distribuye unicamente en safetensors para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen3-VL), con modo thinking |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |
| Tamano del repo | 8,9 GB |
| Modelo base | Qwen/Qwen3-VL-4B-Thinking |
| Tipo de ajuste | LoRA fusionado (r 16, alpha 32, escala 2.0) |
| Modulos fusionados | 252 |
| Metodo de RL | GRPO on-policy, actualizacion 46 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL en su variante de 4B parametros con modo thinking, un transformer multimodal que procesa imagenes y texto para generar respuestas razonadas. Sobre esta base se entreno un adaptador LoRA de rango 16 y alpha 32, que posteriormente se fusiono en los pesos completos mediante la regla W <- W + (lora_alpha / r) * B @ A, con escala 2.0, calculada en fp32 y almacenada en bf16. Se fusionaron 252 modulos; el resto de tensores del checkpoint son byte-identicos al modelo base, y los ficheros de configuracion, tokenizer, plantilla de chat y configuracion de generacion tambien son los originales.

El entrenamiento emplea GRPO (Group Relative Policy Optimization) en politica, sin puntuacion de creencia (belief score) y con nuevas partidas antes de cada actualizacion. El checkpoint publicado corresponde a la actualizacion 46, la ultima de la ejecucion. El trabajo se enmarca en el articulo "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe", que propone recompensas verificables para alinear las acciones del agente con sus creencias. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de DPO o RLHF.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) con modo thinking heredado de Qwen3-VL-4B-Thinking.
- Respuesta a partir de imagenes combinadas con instrucciones textuales.
- Razonamiento multi-paso orientado a tareas donde el agente debe actuar segun creencias verificables, objetivo del entrenamiento RLVB.
- Soporte de conversacion multi-turno mediante la plantilla de chat del modelo base.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema transformers.
- Capacidades de tool calling y function calling: no confirmadas en la informacion disponible.
- Capacidades de audio: no disponibles.
- Idiomas soportados: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de investigacion en RL multimodal: el modelo sirve como checkpoint de referencia para reproducir o comparar el metodo RLVB sobre Qwen3-VL-4B, ya que los pesos estan fusionados y listos para inferencia.
- Agentes que razonan sobre imagenes: en tareas donde el agente debe describir o decidir a partir de una imagen y justificar su decision, el entrenamiento con recompensas verificables busca reducir respuestas incoherentes con la evidencia visual.
- Analisis de documentos escaneados: al ser un modelo vision-lenguaje, puede extraer y razonar sobre texto en imagenes en flujos de digitalizacion, siempre que se valide su calidad en el dominio concreto.
- Prototipado de asistentes visuales en local: con 4,4B parametros y pesos bf16 de 8,9 GB, es viable en GPUs de consumo alta para pruebas de concepto.
- Generacion de explicaciones razonadas sobre contenido visual: el modo thinking permite obtener cadenas de razonamiento antes de la respuesta final, util para auditar decisiones.
- Base para nuevos ajustes LoRA: al ser un merge limpio sobre Qwen3-VL-4B-Thinking, puede reutilizarse como punto de partida para experimentos de RL posteriores.
- Comparacion de metodos de alineacion: util en estudios que contrasten GRPO on-policy con otras variantes sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 9 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 16-24 GB para inferencia comoda con contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en produccion; RTX 4090 (24 GB) o RTX 3090 (24 GB) para uso individual.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas en bf16; en 16 GB requeriria cuantizacion, no documentada en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados para este checkpoint concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| grpo-posterior-on-policy-qwen3-vl-4b-thinking | 4,44B | no disponible | imagen-texto | no disponible | Ajuste GRPO fusionado sobre Qwen3-VL-4B-Thinking |
| Qwen/Qwen3-VL-4B-Thinking | ~4B | no disponible en esta ficha | imagen-texto | la del modelo base (consultar en su repo) | Modelo base sin ajuste RL |
| Alternativas de 4B vision-lenguaje | no disponible | no disponible | imagen-texto | no disponible | No se dispone de datos comparativos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Licencia no declarada en la informacion disponible: antes de uso comercial debe verificarse la licencia del modelo base Qwen3-VL-4B-Thinking y la del checkpoint.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en descripciones de imagenes ambiguas o de baja calidad.
- El ajuste se realizo con GRPO on-policy en una unica ejecucion de 46 actualizaciones; el alcance del cambio de comportamiento puede ser limitado y no esta cuantificado con benchmarks publicos.
- La fusion en bf16 puede producir diferencias numericas menores respecto a la inferencia base + adaptador en tiempo de ejecucion.
- No se documentan sesgos especificos, idiomas soportados ni evaluaciones de seguridad.
- El modelo no incluye garantias de robustez en dominios especializados (medico, legal, financiero) sin validacion adicional.
- El repositorio tiene muy poca traccion (46 descargas), por lo que la validacion por la comunidad es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/grpo-posterior-on-policy-qwen3-vl-4b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Paper (arXiv:2611.32884): https://arxiv.org/abs/2611.32884
- Pagina del proyecto RLVB: https://declare-lab.github.io/RLVB/
