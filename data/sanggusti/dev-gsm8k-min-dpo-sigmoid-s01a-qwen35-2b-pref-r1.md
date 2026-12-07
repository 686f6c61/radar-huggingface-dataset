# sanggusti/dev-gsm8k-min-dpo-sigmoid-s01a-qwen35-2b-pref-r1

## Resumen
`sanggusti/dev-gsm8k-min-dpo-sigmoid-s01a-qwen35-2b-pref-r1` es un checkpoint de lenguaje de aproximadamente 1.880 millones de parámetros (1,88 B) publicado por el usuario sanggusti en Hugging Face. El nombre del repositorio sugiere un ajuste fino mediante DPO (Direct Preference Optimization) con una variante de pérdida sigmoide sobre una base de la familia Qwen (etiquetada como `qwen3_5_text` en los tags), orientado a tareas de razonamiento matemático del tipo GSM8K. La model card es la plantilla automática de transformers y no contiene descripción sustantiva del modelo.

El modelo se distribuye en formato safetensors con pesos en precisión completa o media (el repositorio ocupa 3,9 GB para 1,88 B de parámetros, lo que corresponde a pesos en fp16/bf16). Los tags indican compatibilidad con la librería transformers, pipeline de `text-generation` y arquitectura `qwen3_5_text`, lo que implica que se carga mediante clases de la familia Qwen 3.5 text-only.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigación (0 descargas, 0 likes en el momento de la consulta) que ejemplifica el flujo de alineamiento por preferencias aplicado a un modelo pequeño de razonamiento. No hay información publicada sobre datos de entrenamiento, hiperparámetros, licencia ni evaluación, por lo que cualquier uso en producción debe considerarse experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen 3.5 (tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (≈1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo (pesos safetensors; cuantización a GGUF/AWQ no publicada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 3,9 GB, compatible con transformers) |

## Arquitectura y entrenamiento
La arquitectura es un transformer decoder-only de la familia Qwen 3.5 en su variante text-only, según el tag `qwen3_5_text` y la clase de modelo asociada. El tamaño de 1,88 B de parámetros y un repositorio de 3,9 GB son coherentes con pesos almacenados en bf16/fp16. No se dispone de información sobre número de capas, dimensión oculta, cabezas de atención ni longitud de contexto nativa, ya que la model card no los documenta y no se han publicado configuraciones detalladas en la información proporcionada.

El nombre del repositorio (`dev-gsm8k-min-dpo-sigmoid-s01a-qwen35-2b-pref-r1`) indica un ajuste con DPO usando una variante de pérdida sigmoide sobre un subconjunto "min" de GSM8K, probablemente como experimento de alineamiento de preferencias para razonamiento matemático. Los tags confirman el uso de TRL y DPO. No hay datos sobre el número de tokens de entrenamiento, la composición del dataset de preferencias, la existencia de RLHF previo ni innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). Toda esta información debe considerarse no disponible.

## Capacidades
- Generación de texto conversacional en formato chat (tag `conversational`).
- Razonamiento matemático de tipo GSM8K, presumiblemente mejorado por el ajuste DPO indicado en el nombre.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible; el tag `qwen3_5_text` sugiere que es solo texto.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en tags).

## Casos de uso
- Experimentación académica con DPO: el checkpoint sirve como referencia para reproducir o comparar variantes de pérdida sigmoide en DPO sobre modelos pequeños; su tamaño de 1,88 B permite iterar en una sola GPU consumer.
- Evaluación de alineamiento en razonamiento matemático: útil para medir cómo afecta el DPO a la precisión en GSM8K frente al modelo base Qwen 3.5 de 2 B, siempre que se disponga de la base original para comparar.
- Prototipado de asistentes conversacionales ligeros: al ser un modelo de ~2 B, puede desplegarse en entornos con recursos limitados para pruebas de concepto de chat multi-turno, aunque sin garantías de calidad en producción.
- Generación de explicaciones paso a paso en problemas aritméticos escolares: el ajuste sobre GSM8K sugiere que el modelo puede producir cadenas de razonamiento para problemas de primaria/secundaria, útil en herramientas educativas experimentales.
- Fine-tuning posterior como base: al ser un checkpoint pequeño y en safetensors, puede servir como punto de partida para ajustes específicos de dominio con LoRA/QLoRA en una RTX 4090.
- Investigación sobre sesgos de preferencia: permite estudiar cómo el DPO con pérdida sigmoide modifica la distribución de respuestas en un modelo pequeño, comparándolo con variantes con pérdida estándar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~4 GB en bf16/fp16 (1,88 B × 2 bytes + overhead de activaciones y KV cache); ~1,1 GB en cuantización de 4 bits (no publicada, pero realizable con herramientas externas).
- GPU recomendadas: cualquier GPU con ≥6 GB de VRAM para fp16; RTX 3060/4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 8/16 GB, RTX 4070, RTX 4090, entre otras.
- Opciones de despliegue: transformers (librería indicada en la model card), vLLM y TGI si la arquitectura Qwen 3.5 está soportada por esas herramientas; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles; a modo orientativo, un modelo de 1,88 B en una RTX 4090 puede superar varios cientos de tokens por segundo en fp16, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/dev-gsm8k-min-dpo-sigmoid-s01a-qwen35-2b-pref-r1 | 1,88 B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen 2.5 1.5B Instruct | 1,54 B | 32.768 tokens (versión base) | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen 2.5 3B Instruct | 3,09 B | 32.768 tokens (versión base) | Qwen Research License / Apache 2.0 según variante | Hugging Face |
| SmolLM2 1.7B Instruct | 1,71 B | 8.192 tokens | Apache 2.0 | Hugging Face |

La comparación con Qwen 2.5 y SmolLM2 es orientativa: se trata de modelos pequeños de propósito general con documentación completa, mientras que el checkpoint de sanggusti carece de especificaciones publicadas. No se dispone de datos de rendimiento comparables para el modelo evaluado.

## Limitaciones y advertencias
- La model card es la plantilla automática y no documenta sesgos, datos de entrenamiento ni evaluación; no hay garantías sobre el comportamiento del modelo.
- Riesgo elevado de alucinación: es un modelo de ~2 B sin evaluación publicada, por lo que puede generar razonamientos matemáticos plausibles pero incorrectos.
- Licencia no disponible: no se puede asumir uso comercial permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- Idiomas soportados no documentados: probablemente herede el multilingüismo de Qwen 3.5, pero no está confirmado.
- Longitud de contexto no disponible: no se puede planificar su uso en conversaciones largas o documentos extensos sin verificar la configuración del modelo.
- 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.
- El ajuste DPO sobre GSM8K puede sobreajustar el estilo de respuesta a problemas aritméticos y degradar el rendimiento en otras tareas.
- No se han publicado pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de bajos recursos sin trabajo adicional.

## Enlaces
- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-sigmoid-s01a-qwen35-2b-pref-r1
- Paper de referencia citado en la model card (Machine Learning Impact calculator, Lacoste et al. 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
- Repositorio TRL (mencionado en tags): https://github.com/huggingface/trl
- Documentación de transformers: https://huggingface.co/docs/transformers
