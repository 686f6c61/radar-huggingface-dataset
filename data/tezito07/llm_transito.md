# Tezito07/LLM_TRANSITO

## Resumen

LLM_TRANSITO es un modelo de lenguaje de tipo GPT-2 pequeño (13,6 millones de parámetros) desarrollado por el usuario Tezito07 como trabajo final del proyecto LLM_Transito. Se trata de un ajuste fino (SFT) sobre una arquitectura GPT-2 estándar, entrenado con material sobre trámites de tránsito colombianos, y empaquetado para usarse con la clase `GPT2LMHeadModel` de la librería Transformers. El checkpoint publicado corresponde a la época 6 del directorio `sft_practical_v2/best`.

El modelo resuelve un problema muy acotado: responder de forma orientativa a preguntas sobre licencias de conducción, trámites y normativa de tránsito en Colombia. No es un modelo de propósito general ni compite con los LLM actuales; su interés es didáctico y de dominio, ya que demuestra cómo un transformer pequeño puede ajustarse a un corpus vertical con un tokenizer propio.

Por su tamaño (13,6 M de parámetros) y su naturaleza de modelo GPT-2 entrenado desde cero o ajustado, la ventana de contexto, el vocabulario y la calidad de generación quedan muy limitados en comparación con modelos actuales. Es relevante ahora únicamente como ejemplo de proyecto educativo de ajuste fino en un dominio concreto y en español de Colombia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), compatible con `GPT2LMHeadModel` |
| Parametros totales | 13.639.168 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no declarada en la model card; típica de GPT-2 pequeño, no confirmada) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (entrenado presumiblemente en español de Colombia, no declarado) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), más `config.json`, `tokenizer.json`, `vocab.json`, `merges.txt` y `meta.json` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia GPT-2, cargable con `AutoModelForCausalLM` y `GPT2LMHeadModel`. El repositorio incluye un tokenizer entrenado específicamente por el proyecto (`tokenizer.json`, `vocab.json`, `merges.txt`), lo que sugiere un vocabulario BPE adaptado al corpus de tránsito colombiano en lugar del tokenizer original de GPT-2.

El entrenamiento consistió en un ajuste fino supervisado (SFT) cuyo mejor checkpoint es `sft_practical_v2/best`, correspondiente a la época 6. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales. El archivo `meta.json` incluido en el repo contiene métricas y metadatos del entrenamiento, pero su contenido no se ha proporcionado en la información disponible.

El prompt de uso emplea marcadores especiales con formato `<|user|>` y `<|assistant|>`, lo que indica que el ajuste se realizó con una plantilla de conversación de un solo turno o multi-turno simple.

## Capacidades

- Generación de texto autoregresiva orientada a preguntas y respuestas sobre tránsito colombiano.
- Respuesta a consultas sobre trámites como pérdida de licencia de conducción, según el ejemplo de la model card.
- Formato de conversación con marcadores `<|user|>` y `<|assistant|>`.
- Tokenizer propio entrenado por el proyecto.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declara capacidad multilingüe; el dominio es el español de Colombia.
- No se declaran capacidades de visión, audio ni modo de razonamiento (thinking).

## Casos de uso

- Asistente de consultas frecuentes sobre tránsito: responder a preguntas concretas como la pérdida de licencia o la renovación de trámites, usando el formato de conversación de la model card y verificando siempre la respuesta con la fuente institucional.
- Prototipo educativo de ajuste fino: servir como ejemplo reproducible de SFT sobre un corpus vertical con tokenizer propio para cursos y talleres.
- Demo de chatbot de dominio en entornos con recursos mínimos: al ocupar unos 0,1 GB en safetensors, puede ejecutarse en CPU o en GPU de gama baja para pruebas.
- Generación de borradores de respuestas orientativas: producir textos preliminares que un humano revise antes de publicarlos en un portal de atención al ciudadano.
- Pruebas de plantillas de prompt: validar el formato `<|user|>`/`<|assistant|>` en pipelines de evaluación de modelos pequeños.
- Base para experimentos de destilación o comparación: usarse como línea base de modelos GPT-2 pequeños frente a modelos mayores en tareas de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (13,6 M de parámetros, aproximadamente 55 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; funciona también en CPU sin problema.
- Cabe en GPU consumer: sí, en cualquier RTX, GTX o incluso en iGPU.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se proporcionan pesos en ese formato.
- Latencia y throughput: no disponibles; por el tamaño del modelo se espera baja latencia, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LLM_TRANSITO (Tezito07) | 13,6 M | no disponible | no disponible | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 tokens | Apache 2.0 | Hugging Face |
| GPT-2 medium | 355 M | 1024 tokens | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo para LLM_TRANSITO. Frente a GPT-2 small, el modelo es aproximadamente nueve veces menor en parámetros y está especializado en un dominio concreto, mientras que los modelos de OpenAI son de propósito general y con licencia conocida.

## Limitaciones y advertencias

- Tamaño muy reducido (13,6 M de parámetros), lo que limita la coherencia, la profundidad de razonamiento y la calidad general de las respuestas.
- Riesgo elevado de alucinación en materia legal y administrativa; la propia model card advierte de que las respuestas son orientativas y deben verificarse con la fuente institucional.
- No se declara licencia, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- No se declaran idiomas soportados; probablemente el rendimiento fuera del español de Colombia sea deficiente.
- Longitud de contexto no declarada; no se recomienda usar prompts largos sin verificar el comportamiento.
- Sesgos conocidos: no documentados.
- No apto para producción sin revisión humana, especialmente en contextos legales o administrativos.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Tezito07/LLM_TRANSITO
