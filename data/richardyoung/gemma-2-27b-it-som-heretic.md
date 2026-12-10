# richardyoung/gemma-2-27b-it-SOM-heretic

## Resumen

`richardyoung/gemma-2-27b-it-SOM-heretic` es una variante "abliterated" (también etiquetada como decensored o uncensored) del modelo `google/gemma-2-27b-it`. Lo publica el usuario richardyoung en Hugging Face y no procede de Google: se trata de un fine-tune derivado del modelo instructivo oficial de Gemma 2, al que se le han aplicado técnicas de modificación de pesos para reducir los comportamientos de rechazo y la censura aprendida durante el alineamiento. El resultado es un modelo de 27.227.128.320 parámetros (unos 27,2 mil millones) que conserva la arquitectura original de Gemma 2 y el contexto de 8.192 tokens, pero con un perfil de respuesta mucho menos restrictivo.

La relevancia de este tipo de modelos es doble. Por un lado, interesa a investigadores que estudian alineamiento, seguridad y los efectos de las intervenciones sobre los pesos (abliteration, steering, edición de direcciones de activación). Por otro lado, atrae a desarrolladores que necesitan un modelo instructivo de gran tamaño sin los filtros de rechazo del modelo base para tareas de generación creativa, role-play o investigación sobre contenido sensible. El sufijo "SOM" en el nombre no está documentado en la información disponible.

Es importante señalar que el repositorio está restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargarlo, y hereda la licencia Gemma de Google, que impone restricciones de uso comercial y de redistribución. A fecha de la información disponible acumula 2 descargas y 0 likes, lo que indica que es un modelo de nicho, reciente y con muy poca validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), con atención local/global alternada y soft-capping; no disponible el detalle exacto de capas en la información proporcionada |
| Parametros totales | 27.227.128.320 (27,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredado de Gemma 2 27B IT) |
| Tipos de cuantizacion | no disponible en el repo; al ser safetensors en bf16/fp16 se puede cuantizar a GGUF, AWQ, GPTQ, etc. con herramientas externas |
| Idiomas soportados | no disponible (el modelo base Gemma 2 soporta multilingüe, pero la model card no lo declara) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (transformers) |
| Tamano del repositorio | 54,5 GB |
| Acceso | restringido (gated) |
| Modelo base | google/gemma-2-27b-it |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 2 27B instructiva de Google: un transformer decoder-only con atención por ventanas alternada (capas de atención local y global), normalización RMSNorm con pre y post-norm, y soft-capping en los logits de atención y en la capa final para estabilizar el entrenamiento. El modelo original fue entrenado sobre un corpus multilingüe de billones de tokens (el dato exacto no se detalla en la información disponible) y posteriormente alineado con RLHF y datos de instrucciones.

Sobre ese checkpoint, el autor aplica una intervención de tipo "abliteration": se identifican direcciones de activación asociadas a comportamientos de rechazo y se eliminan o proyectan fuera de los pesos, de forma que el modelo deja de activar las respuestas de negativa. No se documenta en la información proporcionada ni el número de tokens de fine-tune adicional, ni la composición del dataset, ni si hubo DPO o SFT posterior. Tampoco se especifica la técnica exacta (por ejemplo, proyección de direcciones de rechazo, LoRA de abliteración o edición directa de matrices). El nombre "SOM" no se explica.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo instructivo de Gemma 2.
- Razonamiento y resolución de problemas de complejidad media-alta, con capacidad de cadena de pensamiento si se le pide explícitamente.
- Generación de código en varios lenguajes y explicación de fragmentos existentes.
- Matemáticas y cálculo simbólico básico-intermedio.
- Reducción drástica de rechazos: responde a peticiones que el modelo base rechazaría, lo que es el objetivo declarado del fine-tune.
- Soporte de tool calling / function calling: no confirmado en la información disponible para esta variante; el modelo base Gemma 2 IT no lo soporta de forma nativa estructurada.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para esta variante.
- Capacidades multilingües: no declaradas en la model card; el modelo base es multilingüe pero el alcance real tras el fine-tune no está verificado.
- No se documentan capacidades de visión ni audio (Gemma 2 27B IT es solo texto).

## Casos de uso

- Investigación sobre alineamiento y seguridad: comparar las respuestas del modelo base frente a esta variante permite medir cuantitativamente el efecto de la abliteración sobre las tasas de rechazo, la utilidad y la toxicidad en un mismo checkpoint de 27B.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa con temáticas adultas o controvertidas donde el modelo base se negaría; el contexto de 8.192 tokens permite mantener coherencia en escenas largas.
- Role-play y simulación de personajes: el modelo mantiene conversaciones multi-turno y, al no rechazar sistemáticamente, puede interpretar personajes con puntos de vista moralmente ambiguos sin romper el personaje.
- Red teaming de productos: usar el modelo como generador adversarial para probar clasificadores de contenido, filtros de moderación o sistemas de detección de prompts dañinos antes de desplegar un producto.
- Análisis de contenido sensible para moderación: procesar y resumir textos que contienen lenguaje ofensivo o temas delicados sin que el modelo se bloquee, útil en pipelines de moderación asistida.
- Investigación en ciencias sociales y humanidades: análisis de discursos de odio, propaganda o textos extremistas donde el modelo base se niega a procesar el material, con la advertencia de que el investigador asume la responsabilidad ética.
- Generación de datos sintéticos para entrenamiento: producir ejemplos de conversación sobre temas que el modelo base evita, útiles para aumentar la cobertura de datasets de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: unos 54-56 GB solo para los pesos, más overhead de KV cache; se recomienda al menos 80 GB para contexto completo.
- Cuantización a 8 bits (GPTQ/AWQ): aproximadamente 28-30 GB de VRAM, viable en una RTX 4090 de 24 GB solo con cuantización a 4 bits.
- Cuantización a 4 bits (GGUF Q4_K_M, AWQ 4-bit): alrededor de 15-17 GB, cabe en RTX 4090 (24 GB), RTX 3090 (24 GB) y en GPU de 16 GB con contexto reducido.
- GPU recomendadas: A100 80 GB o H100 80 GB para bf16 sin cuantizar; L40S 48 GB para 8 bits; RTX 4090/3090 para 4 bits.
- Despliegue: compatible con transformers, text-generation-inference (TGI) y endpoints de Hugging Face según los tags; también con vLLM (si se genera un checkpoint compatible), llama.cpp/Ollama tras convertir a GGUF.
- Latencia y throughput: no disponibles; dependerán fuertemente de la cuantización y del hardware. En A100 80 GB con bf16 se puede esperar un throughput del orden de decenas de tokens por segundo por petición, pero no hay medición publicada para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| richardyoung/gemma-2-27b-it-SOM-heretic | 27,2 B | 8.192 | Gemma | Restringido (gated) | Abliterated, sin benchmarks publicados |
| google/gemma-2-27b-it | 27,2 B | 8.192 | Gemma | Gated | Modelo base oficial, alineado y con rechazos |
| Mistral Small 24B Instruct | ~24 B | 32.768 | Apache 2.0 | Abierto | Alternativa de tamaño similar, licencia permisiva, contexto mayor |
| Qwen2.5 32B Instruct | ~32 B | 32.768 | Apache 2.0 (mayoría de variantes) | Abierto | Mayor contexto y ecosistema de cuantizaciones maduro |

## Limitaciones y advertencias

- La abliteración no elimina los sesgos del dataset de entrenamiento original; puede aumentar la probabilidad de generar contenido tóxico, ilegal o dañino.
- Riesgo de alucinación comparable o superior al del modelo base, ya que el fine-tune puede degradar ligeramente la calibración.
- No hay evaluación publicada de calidad, seguridad ni rendimiento para esta variante concreta; el autor no documenta metodología.
- Licencia Gemma: impone restricciones de uso comercial, obligaciones de atribución y cláusulas de uso aceptable que pueden entrar en conflicto con el propósito "uncensored" del modelo. Revisar los términos antes de cualquier despliegue.
- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es descargable de forma anónima.
- Idiomas y multilingüismo no verificados tras el fine-tune.
- Uso en producción desaconsejado sin una capa de moderación externa y sin evaluación propia, dado el perfil de riesgo y la ausencia de benchmarks.
- El sufijo "SOM" y la técnica exacta de abliteración no están documentados, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/gemma-2-27b-it-SOM-heretic
- Modelo base: https://huggingface.co/google/gemma-2-27b-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Documentación de Gemma 2: https://ai.google.dev/gemma/docs
- Repositorio de transformers: https://github.com/huggingface/transformers
- vLLM: https://github.com/vllm-project/vllm
- llama.cpp: https://github.com/ggerganov/llama.cpp
