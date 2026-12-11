# richmondsin/Qwen3-VL-4B-Thinking-RLVB-Ablation-Belief-Term-No-Action-Reward

## Resumen

Qwen3-VL-4B-Thinking-RLVB-Ablation-Belief-Term-No-Action-Reward es un ajuste fino del modelo multimodal Qwen3-VL-4B-Thinking de Alibaba Qwen, publicado por el usuario richmondsin en Hugging Face. Se trata de la fusión completa (no un adaptador separado) de un LoRA de rango 16 sobre el modelo base, con 252 módulos LoRA fusionados en fp32 y almacenados en bf16. El nombre del repositorio indica que forma parte de un barrido de ablación (RLVB, presumiblemente refuerzo con verificación de creencias) en el que se elimina la recompensa por acción, aunque la model card no documenta la metodología de entrenamiento por refuerzo.

El modelo resuelve el mismo problema que su base: comprensión conjunta de imagen y texto con modo de razonamiento explícito (thinking), en un tamaño de 4.400 millones de parámetros que cabe en GPUs de consumo. Su relevancia es fundamentalmente experimental: sirve para estudiar el efecto de ablaciones concretas en el entrenamiento con recompensas sobre un modelo Qwen3-VL pequeño, no como un modelo de producción validado.

La información publicada es mínima: la model card solo describe la configuración del LoRA y la regla de fusión, sin detallar datos de entrenamiento, licencia, idiomas ni resultados de evaluación. Cualquier uso en producción debería tratar estos aspectos como no verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), visión + lenguaje, con modo thinking; detalles internos no disponibles |
| Parametros totales | 4.437.815.808 (4,44 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Qwen3-VL-4B-Thinking, valor no confirmado) |
| Tipos de cuantizacion | No disponible en la model card; al estar en safetensors bf16 es convertible a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16), repo de 8,9 GB |
| LoRA fusionado | r 16, lora_alpha 32, 252 módulos, escala 2, fusión en fp32 |
| SHA256 del adaptador | 06ef03a69b9a8d0db5566402e6047ec23e9cf9029e3b2a51d7b6b491d9ca4250 |
| Pipeline | image-text-to-text |
| Librería | transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-VL-4B-Thinking: un transformer multimodal que procesa imágenes y texto y que incorpora un modo de razonamiento con etiquetas think antes de emitir la respuesta. El repositorio no aporta detalles sobre el número de capas, dimensión oculta, mecanismo de atención o codificador visual; esos datos deben consultarse en la model card del modelo base.

El entrenamiento documentado se limita al procedimiento de fusión: se parte del modelo base Qwen/Qwen3-VL-4B-Thinking, se aplica un adaptador LoRA con r=16, alpha=32 y 252 módulos, y se fusiona con la regla W <- W + (lora_alpha / r) * B @ A, es decir, con escala 2, calculada en fp32 y almacenada en bf16. El nombre sugiere un entrenamiento de refuerzo con ablación de la recompensa por acción y un término de creencia, pero no se publican hiperparámetros de RL, composición del dataset, número de tokens ni si hubo RLHF o DPO. No se documenta ninguna innovación técnica adicional más allá de la propia ablación.

## Capacidades

- Generación de texto e imagen-a-texto: el pipeline declarado es image-text-to-text, por lo que acepta entradas multimodales y produce respuestas en lenguaje natural.
- Razonamiento explícito: hereda el modo thinking del modelo base, con etiquetas think para separar el razonamiento de la respuesta final.
- Comprensión visual: descripción de imágenes, respuesta a preguntas sobre contenido visual y tareas que combinan texto e imagen.
- Razonamiento multi-paso: el modo thinking permite cadenas de razonamiento antes de responder.
- Tool calling / function calling: no confirmado en la información disponible; el modelo base Qwen3-VL lo soporta, pero no se verifica en este ajuste.
- Capacidades de agente: no confirmadas para este ajuste concreto.
- Multilingüismo: no disponible; no se documentan idiomas.
- Capacidades especiales: no se documentan visión de vídeo, audio ni otras modalidades más allá de imagen.

## Casos de uso

- Investigación de ablaciones en RL: el modelo sirve como punto de comparación frente a otras variantes del mismo barrido para medir el efecto de eliminar la recompensa por acción, usando el mismo base y la misma configuración de LoRA.
- Análisis de imágenes con razonamiento trazable: en tareas de laboratorio donde se quiera inspeccionar la cadena de razonamiento (etiquetas think) antes de la respuesta sobre una imagen.
- Evaluación de la degradación por fusión de LoRA: al ser un modelo fusionado en bf16, permite comprobar en condiciones controladas si la fusión introduce regresiones respecto al adaptador original.
- Prototipado de asistentes visuales en local: con 4,44 B de parámetros en bf16 (unos 8,9 GB de pesos) puede ejecutarse en una GPU de consumo de 24 GB, útil para demos internas de image-text-to-text.
- Generación de descripciones y respuestas sobre documentos escaneados: preguntas y respuestas sobre capturas o páginas digitalizadas, siempre que se valide antes la calidad del ajuste.
- Base para nuevos ajustes: al estar publicado como modelo completo en safetensors, puede reutilizarse como punto de partida para fine-tuning adicional con transformers y PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K, MMMU ni ninguna otra métrica, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada en bf16: unos 8,9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 12 y 16 GB para contextos moderados.
- VRAM en cuantización de 8 bits: aproximadamente 5-6 GB de pesos; en 4 bits, alrededor de 3 GB, más overhead.
- GPU recomendadas: A100 40/80 GB o H100 para lotes grandes y contextos largos; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bf16 con comodidad.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB, justo en bf16) y en GPUs de 12 GB si se cuantiza a 8 o 4 bits.
- Despliegue: transformers es la librería declarada; para servir en producción se puede convertir a vLLM o TGI, y a llama.cpp/Ollama si se genera una versión GGUF (no publicada en el repo).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-VL-4B-Thinking + LoRA fusionado) | 4,44 B | No disponible | Imagen + texto, thinking | No disponible | Hugging Face, safetensors |
| Qwen/Qwen3-VL-4B-Thinking (base) | ~4 B | No disponible en esta ficha | Imagen + texto, thinking | La del modelo Qwen original (consultar su model card) | Hugging Face |
| Qwen2.5-VL-3B-Instruct | ~3 B | No disponible en esta ficha | Imagen + texto | La del modelo Qwen original (consultar su model card) | Hugging Face |
| SmolVLM2-2.2B | ~2,2 B | No disponible en esta ficha | Imagen + texto (+ vídeo en algunas variantes) | Apache 2.0 según su model card | Hugging Face |

La comparación de rendimiento no es posible: este ajuste no publica métricas y los modelos alternativos no se han evaluado aquí con los mismos benchmarks.

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay benchmarks ni comparación con el modelo base, por lo que se desconoce si el ajuste mejora o degrada las capacidades originales.
- Licencia no declarada: no se especifica la licencia del repositorio; antes de cualquier uso comercial hay que verificar la licencia del modelo base Qwen y la del ajuste, que aquí no consta.
- Idiomas no documentados: no se puede asumir cobertura multilingüe más allá de la del modelo base.
- Riesgo de alucinación: inherente a los modelos generativos multimodales; sin evaluación específica no hay garantías sobre la fidelidad a la imagen.
- Procedencia experimental: el nombre indica una ablación dentro de un barrido de investigación; no es un modelo validado para producción.
- Trazabilidad limitada del entrenamiento: no se publican datos, hiperparámetros de RL ni criterios de selección de checkpoints.
- Contexto no confirmado: la longitud de contexto efectiva de este ajuste no está documentada y debe verificarse empíricamente.
- Repositorio de bajo uso (46 descargas, 2 likes): poca validación comunitaria y escaso soporte ante problemas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/Qwen3-VL-4B-Thinking-RLVB-Ablation-Belief-Term-No-Action-Reward
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
