# ronke21/rlcl-gemma-2-9b-it-cyber-s125

## Resumen

`ronke21/rlcl-gemma-2-9b-it-cyber-s125` es un ajuste fino (fine-tune) del modelo `google/gemma-2-9b-it` de Google, publicado por el usuario ronke21 en Hugging Face. El nombre del repositorio y las etiquetas (`rlcl`, `forgetting`, `lora-merged`) indican que se trata de un experimento de investigación sobre aprendizaje continuo con regularización (Replay-LoRA / RLCL, según la nomenclatura) orientado a mitigar el olvido catastrófico al adaptar el modelo a un dominio concreto, en este caso aparentemente ciberseguridad (`cyber`) con un paso o escala `s125`.

El modelo conserva la arquitectura Gemma 2 de 9.241.705.984 parámetros (9,24 B) y el pipeline de generación de texto conversacional del modelo base, con los pesos LoRA ya fusionados en el checkpoint final (`lora-merged`). El repositorio ocupa 18,5 GB en formato `safetensors` y es compatible con `transformers` y con endpoints compatibles con Text Generation Inference.

Su relevancia es principalmente metodológica: sirve como artefacto reproducible para estudiar cómo un fine-tune ligero sobre un modelo instruct de 9 B afecta al rendimiento general frente al rendimiento en el dominio objetivo, y qué compromiso entre adaptación y retención se alcanza en la configuración `s125`. No es un modelo listo para producción: no declara licencia, no documenta idiomas ni benchmarks, y el acceso está restringido (gated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2, con atención local/global alternada y logit soft-capping; heredada del modelo base) |
| Parametros totales | 9.241.705.984 (9,24 B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Gemma 2 9B soporta hasta 8.192 tokens; dato no verificado en esta ficha) |
| Tipos de cuantizacion | No disponible (el repo publica pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 18,5 GB |
| Modelo base | google/gemma-2-9b-it |
| Metodo de ajuste | LoRA fusionado (lora-merged); etiquetas rlcl y forgetting |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Pipeline | text-generation (conversational) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 2 9B instruct: un transformer decoder-only con normalización RMSNorm, atención con ventanas locales y globales alternadas, y soft-capping de logits para estabilizar el entrenamiento. El checkpoint publicado mantiene el mismo número de parámetros que el modelo base (9,24 B), lo que confirma que la adaptación se realizó mediante LoRA y posteriormente se fusionó en los pesos, sin cambios estructurales en el grafo del modelo.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados, la composición del corpus ni si hubo etapas de RLHF o DPO adicionales. Las etiquetas `rlcl`, `forgetting` y el sufijo `cyber-s125` sugieren un experimento de ajuste continuo con regularización (posiblemente Replay-LoRA o un esquema de consolidación de conocimiento) sobre datos de ciberseguridad, con un hiperparámetro o paso `s125`. No hay detalles públicos sobre la función de pérdida, el coeficiente de regularización ni la proporción de datos de replay.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada de `google/gemma-2-9b-it`.
- Razonamiento y respuesta a instrucciones multi-turno (capacidad del modelo base; no se ha verificado su preservación tras el fine-tune).
- Generación de código y matemáticas (capacidad del modelo base; no verificada en este checkpoint).
- Posible especialización en tareas de ciberseguridad, inferida del sufijo `cyber` del nombre del repositorio; no documentada en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Investigación sobre olvido catastrófico: el checkpoint sirve como punto de comparación en experimentos que miden la degradación de capacidades generales tras un fine-tune LoRA en un dominio concreto. Se evaluaría con benchmarks generales (MMLU, GSM8K) antes y después del ajuste.
- Estudio de métodos de regularización en aprendizaje continuo: útil para reproducir y comparar configuraciones RLCL frente a fine-tune estándar o LoRA sin replay, usando el sufijo `s125` como referencia de hiperparámetro.
- Análisis de adaptación a dominio de ciberseguridad: permite inspeccionar cualitativamente si el modelo adquiere vocabulario y patrones propios de seguridad (CVEs, análisis de vulnerabilidades, configuración de sistemas) frente al modelo base.
- Evaluación de la fusión de LoRA: al estar los adaptadores fusionados en safetensors, se puede comparar el comportamiento de inferencia con el modelo base sin cargar adaptadores adicionales, útil para validar pipelines de merge.
- Docencia y formación en ajuste fino: ejemplo práctico de un fine-tune de 9 B con LoRA fusionado, útil para demostrar el flujo completo desde adaptadores hasta checkpoint desplegable.
- Pruebas de compatibilidad con TGI y endpoints: el tag `endpoints_compatible` permite usarlo como banco de pruebas para validar despliegues de Gemma 2 9B en infraestructura compatible con Text Generation Inference.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 18,5 GB de pesos, por lo que se necesitan alrededor de 20-22 GB de VRAM considerando caché KV y overhead.
- VRAM estimada en cuantización de 8 bits: aproximadamente 10-11 GB; en 4 bits, aproximadamente 6-7 GB (estimaciones basadas en el tamaño de parámetros, no verificadas para este checkpoint).
- GPU recomendadas para fp16: A100 40 GB, H100, L40S o dos RTX 4090 en configuración multi-GPU; una sola RTX 4090 (24 GB) es ajustada pero viable en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en bf16 con contexto limitado, o en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: `transformers` (librería declarada), Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible`). No se declaran variantes GGUF, por lo que llama.cpp u Ollama requerirían conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-gemma-2-9b-it-cyber-s125 | 9,24 B | No disponible | No disponible | Gated | Fine-tune LoRA fusionado de Gemma 2 9B it, orientado a investigación sobre forgetting |
| google/gemma-2-9b-it | 9,24 B | 8.192 tokens (modelo base) | Gemma Terms of Use | Gated | Modelo base instruct original; referencia directa |
| Mistral 7B Instruct | 7,24 B | 32.768 tokens | Apache 2.0 | Abierto | Alternativa de tamano similar con licencia permisiva |
| Llama 3.1 8B Instruct | 8,03 B | 131.072 tokens | Llama 3.1 Community License | Gated | Alternativa de tamano similar con contexto mucho mayor |

La comparativa se basa en características conocidas de los modelos alternativos; no hay datos de rendimiento del checkpoint `rlcl-gemma-2-9b-it-cyber-s125` para comparar empíricamente.

## Limitaciones y advertencias

- No se declara licencia en el repositorio; el uso comercial queda en un limbo legal y, además, el modelo base Gemma 2 está sujeto a los Gemma Terms of Use, que imponen obligaciones adicionales.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- No se documentan idiomas soportados; se desconoce si el fine-tune degradó el multilingüismo del modelo base.
- No hay benchmarks publicados, por lo que no se puede verificar si el ajuste en ciberseguridad mejoró el dominio objetivo ni cuánto empeoró el rendimiento general (el tag `forgetting` sugiere precisamente que el olvido es un fenómeno relevante en este experimento).
- Riesgo de alucinación: heredado del modelo base y potencialmente incrementado por el fine-tune en un dominio técnico donde las respuestas incorrectas pueden ser peligrosas (por ejemplo, en ciberseguridad).
- El sufijo `cyber` y las etiquetas `forgetting`/`rlcl` no están documentados en una model card detallada; cualquier uso en producción requeriría evaluación propia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se ofrecen variantes cuantizadas oficiales; el despliegue en hardware limitado exige cuantización manual.
- Al ser un fine-tune de investigación, no se garantiza la estabilidad de la generación ni la adherencia al formato conversacional del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-2-9b-it-cyber-s125
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
