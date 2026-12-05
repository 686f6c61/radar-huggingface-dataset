# wesjos/Llama-3.1-8B-Thinking-SFT

## Resumen

Llama-3.1-8B-Thinking-SFT es un ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario wesjos en Hugging Face. El objetivo es dotar a un Llama 3.1 de 8B de un modo de razonamiento explícito tipo cadena de pensamiento: el modelo abre los turnos del asistente con un bloque de razonamiento delimitado por etiquetas think y a continuación emite la respuesta final. La innovación principal es que el autor reutiliza dos tokens reservados del tokenizador original de Llama 3.1 (ids 128002 y 128003) renombrándolos como etiquetas think de apertura y cierre, sin modificar el vocabulario ni redimensionar los embeddings.

El modelo tiene 8.030.261.248 parámetros en BF16, se distribuye en un único archivo safetensors de aproximadamente 16 GB y mantiene intacta la arquitectura, el config.json y el tamaño de vocabulario (128.256) del Llama 3.1 original. Por tanto, es un reemplazo directo para cualquier runtime que ya sirva Llama 3.1, siempre que se carguen los ficheros de tokenizador y la plantilla de chat de este repositorio.

El entrenamiento se basa únicamente en SFT, sin etapa de RL, sobre una limpieza conversacional del dataset saidutta69/qwen-glm-kimi-distillation-clean, es decir, trazas de destilación procedentes de modelos como Qwen, GLM y Kimi. El modelo está pensado para inglés y su relevancia actual es la de servir como experimento reproducible de bajo coste para añadir razonamiento explícito a un modelo abierto de 8B con licencia Llama 3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), sin modificaciones estructurales |
| Parametros totales | 8.030.261.248 (8,03B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Llama 3.1 Instruct: 128.000 tokens segun el modelo base, no confirmado en esta ficha) |
| Tipos de cuantizacion | No especificados por el autor; al ser compatible con Llama 3.1 se pueden aplicar cuantizaciones estandar (GGUF, AWQ, GPTQ) siempre que se conserven los ficheros de tokenizador de este repo |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Llama 3.1 (license: llama3.1) |
| Formato de pesos | safetensors (BF16, un unico archivo de ~16 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct sin cambios: transformer decoder-only denso con atención por cabezas agrupadas (GQA), RoPE y un vocabulario de 128.256 tokens. El autor no redimensiona embeddings ni altera el config.json; lo único que cambia es el nombre de dos tokens reservados del tokenizador (`<|reserved_special_token_0|>` y `<|reserved_special_token_1|>`, ids 128002 y 128003) que pasan a llamarse etiquetas think de apertura y cierre. El token EOS sigue siendo `<|eot_id|>` (128009) y el PAD `<|finetune_right_pad_id|>` (128004), de modo que el cierre de pensamiento no termina la generación.

El entrenamiento es exclusivamente SFT, sin etapa posterior de RLHF ni DPO. El corpus es una versión limpia y solo conversacional del dataset saidutta69/qwen-glm-kimi-distillation-clean, que contiene trazas de destilación de modelos Qwen, GLM y Kimi. La plantilla de chat incluida es la de Llama 3.1 con tres añadidos: el pensamiento está activado por defecto (se prellena la etiqueta de apertura tras la cabecera del asistente), el parámetro `enable_thinking=False` elimina ese prellenado para que el modelo decida por sí mismo, y se admite el campo `reasoning_content` estilo OpenAI para envolver trazas del profesor en etiquetas think durante conversaciones multiturno. Para desactivar el razonamiento en inferencia se puede enmascarar el logit del token 128002 con `-inf`.

## Capacidades

- Generación de texto conversacional multiturno en inglés, heredada del Llama 3.1 8B Instruct.
- Razonamiento explícito tipo cadena de pensamiento: el modelo emite un bloque de razonamiento delimitado por etiquetas think antes de la respuesta final.
- Control del modo de pensamiento mediante la plantilla de chat (`enable_thinking=False`) o enmascarando el logit del token de apertura.
- Soporte de `reasoning_content` en mensajes del asistente para reproducir trazas del profesor en conversaciones multiturno.
- Razonamiento aritmético y lógico básico (el ejemplo de la model card muestra una multiplicación simple).
- Redacción y explicación de conceptos, resúmenes y respuestas abiertas sobre conocimiento general.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking nativo más allá del bloque de razonamiento descrito.
- Capacidades multilingües no confirmadas: la model card declara solo inglés.

## Casos de uso

- Experimentación académica sobre razonamiento explícito: sirve para estudiar cómo un SFT ligero sobre trazas de destilación induce cadenas de pensamiento en un modelo de 8B, comparando la calidad del bloque de razonamiento con la respuesta final.
- Investigación en destilación de modelos grandes a pequeños: el corpus procede de Qwen, GLM y Kimi, por lo que el modelo es un banco de pruebas para medir cuánto razonamiento se transfiere a un Llama 3.1 de 8B.
- Asistente conversacional en inglés con trazabilidad del razonamiento: al separar el bloque de pensamiento de la respuesta, es posible registrar y auditar la cadena de razonamiento en aplicaciones de soporte o educación.
- Generación de datos sintéticos de razonamiento: el modelo puede producir trazas etiquetadas con etiquetas think que luego se filtren y reutilicen para entrenar otros modelos.
- Evaluación de plantillas de chat y tokenizadores personalizados: útil para probar cómo distintos runtimes (vLLM, SGLang, llama.cpp) manejan tokens especiales renombrados y plantillas Jinja con prellenado condicional.
- Prototipado de bajo coste en una sola GPU: al ocupar unos 16 GB en BF16, se puede servir en una GPU consumer de gama alta o en una GPU de datacenter pequeña para demos y pruebas internas.
- Reproducción de pipelines SFT con Unsloth: el autor etiqueta el modelo con `unsloth`, por lo que sirve de referencia para flujos de ajuste fino eficiente en memoria sobre Llama 3.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 20-24 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB de pesos, con margen adicional para el contexto.
- VRAM estimada en cuantización de 4 bits: en torno a 4,5-5,5 GB de pesos, apta para GPUs consumer de 8 GB o más, siempre que la cuantización se genere a partir de este repositorio y conserve su tokenizador.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 6000 Ada para producción en BF16; RTX 4090 (24 GB) para BF16 en contexto corto o para cuantizaciones de 8 bits; RTX 3090, 4080 o 4070 Ti para cuantizaciones de 4-8 bits.
- Cabe en GPU consumer: sí, en BF16 en una RTX 4090 con contexto limitado, y en cuantizaciones de 4-8 bits en GPUs de 8-16 GB.
- Opciones de despliegue: transformers, vLLM, SGLang, llama.cpp, TGI y Ollama, siempre sirviendo desde este repositorio para que el runtime cargue su `tokenizer.json`, `tokenizer_config.json` y `chat_template.jinja`.
- Advertencia de despliegue: con los ficheros de tokenizador estándar de Llama 3.1 el modelo emite etiquetas think como texto literal en lugar de como tokens especiales, degradando la calidad.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento explicito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wesjos/Llama-3.1-8B-Thinking-SFT | 8,03B | No disponible (heredado de Llama 3.1) | Si, via tokens renombrados y plantilla de chat | Llama 3.1 | Hugging Face, 196 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128.000 tokens | No | Llama 3.1 | Hugging Face, ampliamente soportado |
| Qwen2.5-7B-Instruct | 7,6B | 131.072 tokens | No (el razonamiento explicito llega con QwQ y Qwen3) | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Llama-8B | 8,03B | 128.000 tokens | Si, con etiquetas think | Llama 3.1 (con condiciones MIT para el destilado) | Hugging Face |

La comparación con DeepSeek-R1-Distill-Llama-8B es la más directa: ambos parten de Llama 3.1 8B y añaden razonamiento explícito mediante destilación, pero el modelo de DeepSeek cuenta con un pipeline de destilación a mayor escala y evaluación pública, mientras que este modelo es un experimento personal con SFT únicamente y sin benchmarks publicados.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad ni benchmarks; el propio autor reconoce que el modelo "no es tan bueno como los modelos modernos".
- El entrenamiento es solo SFT, sin RLHF ni DPO, por lo que no hay garantía de alineación ni de robustez ante prompts adversarios.
- El corpus de entrenamiento son trazas de destilación de otros modelos (Qwen, GLM, Kimi), lo que puede introducir sesgos y estilos heredados de esos profesores.
- Riesgo de alucinación inherente a un modelo de 8B; el bloque de razonamiento no garantiza la veracidad de la respuesta final.
- El modelo está declarado solo para inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- El bloque de razonamiento consume tokens de la ventana de generación; hay que presupuestar `max_new_tokens` para el pensamiento y la respuesta.
- Si se sirve con los ficheros de tokenizador estándar de Llama 3.1, el modelo emite etiquetas think como texto literal, lo que degrada la salida.
- La licencia Llama 3.1 impone restricciones de uso comercial (política de uso aceptable de Meta, obligación de atribución y límite de 700 millones de usuarios mensuales para ciertos supuestos); revisar los términos antes de un despliegue en producción.
- El modelo se creó en noviembre de 2026 según los metadatos del repositorio y tiene un historial de uso muy limitado (196 descargas, 0 likes), por lo que no hay validación comunitaria.
- No se documenta soporte de tool calling, agentes, visión ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/Llama-3.1-8B-Thinking-SFT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/saidutta69/qwen-glm-kimi-distillation-clean
- Referencia de DeepSeek-R1-Distill-Llama-8B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Referencia de Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
