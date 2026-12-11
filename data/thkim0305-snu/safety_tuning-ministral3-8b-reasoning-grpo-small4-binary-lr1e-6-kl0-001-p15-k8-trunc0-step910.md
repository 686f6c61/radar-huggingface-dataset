# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step910

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step910 es un checkpoint de investigacion derivado de mistralai/Ministral-3-8B-Reasoning-2512, un modelo de lenguaje de 8.900 millones de parametros con torre de vision de la familia Mistral 3. Lo desarrolla el usuario thkim0305-SNU y aplica un ajuste fino con GRPO (Group Relative Policy Optimization) orientado a mejorar el comportamiento de seguridad y el razonamiento del modelo base.

El problema que aborda es el alineamiento de seguridad en modelos con capacidad de razonamiento: en lugar de un ajuste supervisado clasico, se emplea RL con una recompensa binaria proporcionada por un juez automatico (Mistral-Small-4 en modo argmax), penalizando las respuestas truncadas con recompensa cero. El checkpoint publicado corresponde a la actualizacion 910 de un total de 1031, por lo que el autor lo etiqueta explicitamente como intermedio y de investigacion, no como version final.

Es relevante porque documenta una receta reproducible de safety tuning sobre un modelo de razonamiento multimodal pequeno (8B), con hiperparametros concretos (KL 0.001 respecto al inicial, lr constante 1e-6, batch de 15 prompts por 8 muestras) y porque conserva intactos los tensores del codificador visual del modelo base, lo que permite reutilizar el pipeline multimodal estandar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral3 (Mistral3ForConditionalGeneration), con torre de vision y proyector |
| Parametros totales | 8.918.026.240 (8,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repo solo en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); tensores extra del modelo base en model-base-extra.safetensors |
| Modelo base | mistralai/Ministral-3-8B-Reasoning-2512 (commit f92c85ca) |
| Checkpoint | actualizacion 910 de 1031 (iteracion Megatron 909) |
| Tamano del repo | 17,9 GB |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512, un transformer denso de 8,9B parametros con capacidad multimodal (torre de vision mas proyector). El ajuste se realiza sobre el modelo completo con GRPO, un algoritmo de optimizacion de politica que genera multiples muestras por prompt (8 en este caso) y normaliza la ventaja dentro del grupo. La recompensa es binaria y proviene de un juez externo (Mistral-Small-4 en modo argmax); las respuestas truncadas reciben recompensa 0, lo que actua como penalizacion implicita de la verbosidad excesiva.

Los hiperparametros documentados son: learning rate constante de 1e-6, coeficiente KL de 0.001 respecto al modelo inicial, batch de 15 prompts con 8 muestras cada uno, muestreo con temperatura 1.0 y top-p 0.95, y un system prompt de razonamiento especifico (SYSTEM_PROMPT.txt) que induce el modo de pensamiento mediante etiquetas think. El entrenamiento se ejecuto en Megatron y se exporto posteriormente a formato Hugging Face transformers; los tensores de la torre de vision y del proyector se mantienen identicos al modelo base (model-base-extra.safetensors), y el archivo EXPORT.json registra los detalles de la exportacion.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base de razonamiento.
- Modo de pensamiento inducido por system prompt con etiquetas think.
- Procesamiento de imagenes mediante la torre de vision y el proyector del modelo base (sin modificar).
- Comportamiento de seguridad reforzado mediante RL con juez binario: se espera mayor tasa de rechazo o redireccion ante peticiones daninas, aunque no hay metricas publicadas que lo cuantifiquen.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada (depende del modelo base).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para este checkpoint.

## Casos de uso

- Investigacion en alineamiento de seguridad: el checkpoint sirve como punto de comparacion intermedio (step 910 frente al final en 1031) para estudiar la evolucion de la tasa de respuestas seguras durante el entrenamiento GRPO.
- Evaluacion de jueces automaticos como recompensa: permite reproducir y auditar el uso de un juez binario (Mistral-Small-4 argmax) en pipelines de RL, midiendo el efecto de la recompensa cero en respuestas truncadas.
- Generacion de respuestas con razonamiento explicito en dominios sensibles: el modo de pensamiento con etiquetas think facilita la auditoria de la cadena de razonamiento antes de la respuesta final en aplicaciones de moderacion asistida.
- Experimentos de destilacion o merging: al compartir arquitectura y tensores visuales con el modelo base, puede combinarse o compararse con Ministral-3-8B-Reasoning-2512 en estudios de delta de pesos.
- Analisis multimodal controlado: la torre de vision intacta permite evaluar si el safety tuning afecta a la interpretacion de imagenes en tareas de clasificacion o descripcion con restricciones de seguridad.
- Banco de pruebas de robustez: util para medir la degradacion de capacidades (razonamiento, codigo, matematicas) inducida por el ajuste KL con coeficiente 0.001 frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda un minimo de 24 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 9-10 GB de pesos; en 4 bits, alrededor de 5-6 GB (no hay GGUF oficial publicado, requeriria cuantizacion propia).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; L40S o RTX 6000 Ada (48 GB) para inferencia comoda en BF16.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto moderado; en RTX 3090/4080 (16-24 GB) requeriria cuantizacion o contextos cortos.
- Opciones de despliegue: transformers (Mistral3ForConditionalGeneration) como via principal; vLLM y TGI si la version soporta la arquitectura Mistral3 multimodal; llama.cpp/Ollama solo tras conversion a GGUF (no incluida en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (step 910) | 8,9B | no disponible | Safety tuning GRPO sobre Ministral-3-8B-Reasoning | apache-2.0 | Hugging Face, checkpoint intermedio |
| mistralai/Ministral-3-8B-Reasoning-2512 | 8,9B | no disponible | Razonamiento multimodal base | apache-2.0 (segun tag del derivado) | Hugging Face, modelo base |
| Mistral-Small-4 (juez) | no disponible | no disponible | Juez binario argmax usado como recompensa | no disponible | no disponible |

La comparacion de rendimiento con alternativas no puede establecerse porque no se han publicado benchmarks de este checkpoint ni del juez en la informacion disponible.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualizacion 910 de 1031; el autor lo califica de investigacion y no de version final, por lo que su comportamiento puede diferir del checkpoint completo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora en seguridad ni de preservacion de capacidades frente al modelo base.
- Riesgo de alucinacion: inherente al modelo base de razonamiento; el ajuste GRPO no lo elimina y puede alterar la calibracion.
- Sesgos: el juez de recompensa (Mistral-Small-4) puede introducir sesgos propios en la politica aprendida; no se documenta analisis de sesgo.
- Idiomas y contexto: no se especifican idiomas soportados ni longitud de contexto en la model card; deben verificarse contra el modelo base antes de usarlo en produccion.
- Respuestas truncadas penalizadas: el entrenamiento asigna recompensa 0 a respuestas truncadas, lo que puede favorecer respuestas mas cortas de lo deseable en tareas que requieren detalle.
- Uso comercial: la licencia es apache-2.0, pero al derivar de un modelo de Mistral conviene revisar los terminos del modelo base y del juez utilizado en el entrenamiento.
- Despliegue: no hay pesos cuantizados ni GGUF publicados; el uso en entornos con poca VRAM requiere conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step910
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Documentacion de Mistral 3 en transformers: no disponible en la informacion proporcionada
- Repositorio Megatron-LM: https://github.com/NVIDIA/Megatron-LM
