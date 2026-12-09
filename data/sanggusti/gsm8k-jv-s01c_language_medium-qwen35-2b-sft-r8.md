# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

Este modelo es un ajuste fino supervisado (SFT) publicado por el usuario sanggusti en Hugging Face, derivado de un modelo base de la familia Qwen 3.5 de 2B parámetros (según el identificador `qwen35-2b` y la arquitectura `qwen3_5_text`). El nombre del repositorio sugiere que ha sido entrenado sobre el conjunto de datos GSM8K en javanés (`gsm8k-jv`), probablemente para evaluar el razonamiento matemático en dicho idioma, y con una configuración de entrenamiento identificada como `s01c_language_medium` y rango LoRA `r8`. El número real de parámetros almacenados en los pesos safetensors es de 1.881.825.088 (aproximadamente 1,88 mil millones).

La relevancia de este modelo es limitada y fundamentalmente experimental: se trata de un artefacto de investigación con cero descargas y cero "likes" en el momento de la consulta, y su model card ha sido generada automáticamente por la plataforma sin que el autor haya completado ninguno de los campos (desarrollador, licencia, idiomas, datos de entrenamiento, evaluación). No hay información pública sobre el procedimiento de entrenamiento, los hiperparámetros, el dataset exacto ni los resultados obtenidos.

Por tanto, esta ficha debe interpretarse como una descripción de las características observables del repositorio (arquitectura declarada, tamaño de pesos, formato y herramientas de entrenamiento) más que como una evaluación de capacidades. Cualquier uso en producción requeriría una validación independiente por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, tipo `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible (el nombre sugiere javanés para la tarea de entrenamiento, sin confirmación) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Herramientas de entrenamiento | TRL (SFT), segun tags |
| Tamano del repositorio | 3,9 GB |
| Pipeline | text-generation |
| Compatibilidad | endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `qwen3_5_text`, lo que indica un transformer decoder-only de la familia Qwen 3.5, en su variante exclusivamente de texto (sin torre de visión). El tamaño real de los pesos (1,88 B de parámetros) es coherente con un modelo base de aproximadamente 2B, aunque el identificador del repositorio menciona "2b". No se dispone de información sobre el número de capas, dimensión oculta, número de cabezas de atención ni longitud de contexto nativa del modelo base, ya que la model card no los detalla.

En cuanto al entrenamiento, los tags confirman el uso de TRL con ajuste fino supervisado (SFT) y el nombre del repositorio incluye el sufijo `r8`, que habitualmente denota un rango LoRA de 8. Sin embargo, no se especifica si el resultado es un merge de adaptadores LoRA sobre el modelo base o un entrenamiento completo, ni se documentan hiperparámetros (learning rate, épocas, batch size, precisión mixta). El nombre `gsm8k-jv-s01c_language_medium` sugiere un experimento sobre GSM8K traducido al javanés, posiblemente dentro de una campaña de experimentos con distintas condiciones de idioma (`language_medium`). No hay información sobre RLHF, DPO ni sobre la composición del dataset de entrenamiento.

## Capacidades

- Generación de texto conversacional (el tag `conversational` está presente y el pipeline es `text-generation`).
- Razonamiento matemático de nivel escolar, presumiblemente orientado a problemas tipo GSM8K, aunque sin evaluación publicada que lo confirme.
- Ajuste específico para el idioma javanés según el identificador del repositorio, aunque no hay confirmación en la model card.
- Soporte de chat multi-turno mediante plantilla de conversación de la familia Qwen (no verificable en la información disponible).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- Tool calling, function calling, agentes, visión, audio y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre razonamiento matemático multilingüe: el modelo puede emplearse como punto de comparación en experimentos que evalúen la transferencia de capacidades matemáticas del inglés al javanés, dado su entrenamiento declarado sobre GSM8K en ese idioma.
- Reproducción de experimentos de SFT con TRL: sirve como referencia para estudiar el efecto de un ajuste LoRA de rango 8 sobre un modelo base de ~2B en una tarea concreta.
- Evaluación de la degradación de capacidades generales tras un ajuste fino especializado: al ser un modelo pequeño y altamente especializado, permite medir el olvido catastrófico en tareas fuera de dominio.
- Prototipado de asistentes conversacionales en javanés: si el ajuste ha funcionado, podría emplearse para generar respuestas en dicho idioma en entornos de bajo recurso computacional, aunque requiere validación previa.
- Docencia y formación: adecuado como ejemplo práctico de pipeline de ajuste fino con TRL y despliegue con transformers en hardware modesto.
- Pruebas de integración en pipelines de Hugging Face Endpoints: al estar marcado como `endpoints_compatible`, puede utilizarse para validar flujos de despliegue en la infraestructura de Hugging Face.
- Generación de datos sintéticos para aumento de corpus en javanés: podría emplearse, con supervisión humana, para producir problemas matemáticos adicionales en dicho idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y KV cache (estimación orientativa de 5-6 GB para contextos moderados).
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB para pesos.
- VRAM estimada en cuantización de 4 bits (si se generan pesos GGUF/AWQ): alrededor de 1,2 GB para pesos.
- GPU consumer compatibles: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090; también tarjetas con 8 GB en cuantización de 8 o 4 bits.
- GPU de datacenter: A100, H100, L40S, A10G; sobredimensionadas para este tamaño, útiles para servir muchas réplicas concurrentes.
- Opciones de despliegue: transformers (nativo), vLLM, TGI, llama.cpp y Ollama previa conversión a GGUF (no se publican pesos GGUF en el repositorio).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r8 | 1,88 B | no disponible | no disponible | Hugging Face | Ajuste SFT experimental, sin evaluación publicada |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32 768 tokens | Apache 2.0 | Hugging Face, Ollama, vLLM | Modelo base instructivo de referencia de tamano similar |
| Qwen2.5-Math-1.5B-Instruct | 1,54 B | 4 096 tokens | Apache 2.0 | Hugging Face | Especializado en matemáticas, con benchmarks públicos |
| SmolLM2-1.7B-Instruct | 1,71 B | 8 192 tokens | Apache 2.0 | Hugging Face, Ollama | Alternativa pequena con licencia permisiva |

La comparación es aproximada: no se dispone de datos de rendimiento del modelo evaluado, por lo que la comparativa se limita a parámetros, contexto y licencia. El modelo base exacto (Qwen 3.5 2B) no está confirmado en la información disponible, por lo que las cifras de contexto del modelo evaluado no pueden verificarse.

## Limitaciones y advertencias

- Model card generada automáticamente y sin completar: no hay información sobre sesgos, datos de entrenamiento, evaluación ni uso previsto.
- Licencia no especificada: no se puede garantizar el uso comercial; debe contactarse con el autor o verificar la licencia del modelo base Qwen 3.5 antes de cualquier despliegue.
- Riesgo elevado de alucinación y de degradación fuera del dominio de entrenamiento (GSM8K en javanés), dado el ajuste fino especializado sobre un modelo pequeño.
- Idiomas soportados no confirmados: aunque el nombre sugiere javanés, no hay evidencia de calidad en otros idiomas.
- Longitud de contexto desconocida: no se puede planificar su uso en conversaciones largas o documentos extensos sin verificación empírica.
- Cero descargas y cero interacciones: no hay señal de validación por parte de la comunidad.
- El sufijo `r8` sugiere LoRA de rango 8, pero no se confirma si los adaptadores están fusionados en los pesos publicados; en caso contrario, el uso requeriría cargar el adaptador por separado.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ) ni scripts de conversión.
- Fecha de creación futura (2026-12-09) en los metadatos: posible artefacto de la plataforma, a verificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r8
- Paper de TRL (referenciado en tags): no disponible
- Paper de Qwen 3.5: no disponible
- Dataset GSM8K original: https://huggingface.co/datasets/openai/gsm8k
- Documentación de TRL: https://huggingface.co/docs/trl
- Documentación de transformers: https://huggingface.co/docs/transformers
- Calculadora de impacto ambiental (Lacoste et al., 2019): https://mlco2.github.io/impact
- Paper citado en la model card: https://arxiv.org/abs/1910.09700
