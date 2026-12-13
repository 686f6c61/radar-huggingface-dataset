# sodan/system-one-extraction-qwen2.5-7b

## Resumen

sodan/system-one-extraction-qwen2.5-7b es un ajuste fino (fine-tune) del modelo Qwen2.5-7B-Instruct de Alibaba, publicado por el usuario sodan en Hugging Face. El modelo está especializado en una única tarea: la extracción de información estructurada en formato JSON a partir de texto libre, siguiendo un esquema (schema) proporcionado en el prompt. Forma parte de lo que el autor denomina "System One Extraction Challenge", un marco de evaluación de extracción rápida y determinista.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con 7.615.616.512 parámetros totales en pesos bf16. No se trata de un modelo de propósito general: su comportamiento está deliberadamente restringido para devolver un único objeto JSON minificado, sin prosa adicional, y detenerse en el token especial `<|im_end|>`. Esto lo hace adecuado para pipelines de extracción donde la salida debe ser parseable de forma fiable.

La relevancia actual del modelo radica en su enfoque de "system one": respuestas rápidas, directas y sin razonamiento intermedio extenso, orientadas a tareas de extracción de alta frecuencia y baja latencia. Se distribuye con licencia Apache 2.0, pesos safetensors en bf16 fragmentados en shards de 4 GB, y es compatible tanto con `transformers` como con vLLM sin necesidad de `trust_remote_code`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2.5-7B-Instruct; no confirmada por el autor) |
| Tipos de cuantización | Pesos publicados en bf16; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, shards de 4 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Qwen2.5-7B-Instruct, que emplea una arquitectura transformer decoder-only con atención causal estándar. El autor no documenta en la model card el proceso de entrenamiento: no se especifica el número de tokens de ajuste, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o SFT supervisado. Tampoco se detalla si el ajuste se realizó con LoRA y posterior fusión, o con entrenamiento completo de parámetros.

La innovación técnica destacable no está en la arquitectura, sino en la restricción del comportamiento: el modelo sobreescribe la plantilla de chat del modelo base con una plantilla ChatML propia (`chat_template.jinja`), se detiene en `<|im_end|>` y está entrenado para emitir exclusivamente un objeto JSON minificado que cumple el esquema indicado en el prompt. Esto elimina la necesidad de post-procesado para eliminar prosa y reduce la tasa de fallos de parseo en pipelines de extracción. El autor menciona evaluación mediante un arnés propio denominado SOB (`sob/providers/vllm.py`) sobre el conjunto de práctica, pero no se aportan cifras en la información disponible.

## Capacidades

- Extracción de información estructurada: genera un único objeto JSON minificado que se ajusta a un esquema proporcionado en el prompt.
- Salida determinista: la model card recomienda `do_sample=False`, lo que favorece la reproducibilidad en producción.
- Sin prosa: el modelo está entrenado para no emitir texto explicativo fuera del JSON.
- Compatibilidad con vLLM y `transformers` sin `trust_remote_code`.
- Plantilla de chat ChatML propia que sustituye a la del modelo base.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido; el ajuste parece orientado exclusivamente a la tarea de extracción.
- Capacidades multilingües: no disponibles (no documentadas por el autor).

## Casos de uso

- Extracción de entidades en pipelines de datos: dado un texto libre y un esquema JSON, el modelo devuelve las entidades solicitadas (personas, organizaciones, fechas) en un formato directamente parseable, sin necesidad de limpieza posterior.
- Procesamiento de documentos en lote: integrado en un pipeline con vLLM, permite procesar grandes volúmenes de documentos con baja latencia gracias a la generación determinista y a la ausencia de razonamiento intermedio.
- Normalización de formularios y correos: el modelo puede convertir correos o formularios semiestructurados en registros JSON con campos fijos, adecuado para sistemas de gestión documental.
- Enriquecimiento de bases de datos: extracción de campos concretos (importes, direcciones, identificadores) de descripciones textuales para poblar tablas estructuradas.
- Preprocesado para RAG: extracción de metadatos estructurados (título, autor, fecha, temas) de fragmentos de texto antes de indexarlos en un sistema de recuperación.
- Clasificación con esquema: dado un esquema con un campo categórico, el modelo puede actuar como clasificador restringido devolviendo la categoría en JSON, útil en moderación o triaje.
- Integración en APIs de extracción: al ser compatible con TGI y vLLM, puede desplegarse como endpoint compatible con la API de OpenAI para servir extracciones bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación con el arnés SOB sobre el conjunto de práctica, pero no incluye cifras concretas (ni MMLU, ni HumanEval, ni métricas de exactitud de esquema).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 18-24 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB para pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 4,5-5 GB para pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción con vLLM; RTX 4090 (24 GB) para bf16 en una sola GPU.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16; en RTX 3090 (24 GB) también; en GPUs de 16 GB requeriría cuantización a 8 bits o inferior.
- Opciones de despliegue: `transformers`, vLLM (soporte confirmado por el autor), TGI (tag `text-generation-inference` presente), endpoints compatibles con la API de OpenAI. No se documenta soporte oficial de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sodan/system-one-extraction-qwen2.5-7b | 7,6 B | No disponible | Extracción JSON con esquema | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (según el modelo base) | Propósito general, instrucciones | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct | 7,2 B | 32.000 tokens | Propósito general, instrucciones | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8,0 B | 128.000 tokens | Propósito general, instrucciones | Llama 3.1 Community License | Hugging Face |

El modelo de sodan se diferencia de los anteriores por su especialización en extracción JSON con esquema y por su comportamiento restringido (sin prosa, determinista). Frente al Qwen2.5-7B-Instruct base, sacrifica generalidad a cambio de mayor fiabilidad en la tarea de extracción, aunque no se dispone de métricas que cuantifiquen esa mejora.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para extracción JSON; su rendimiento en tareas generales de conversación, código o matemáticas puede degradarse respecto al modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede inventar valores para campos del esquema cuando la información no está presente en el texto; no se documenta ningún mecanismo de abstención.
- Sin datos de entrenamiento ni evaluación pública: no se puede verificar la calidad del ajuste ni el grado de sobreajuste al conjunto de práctica del autor.
- Contexto no confirmado: aunque el modelo base soporta ventanas largas, el autor no documenta la longitud de contexto efectiva tras el ajuste.
- Idiomas no documentados: no se especifica si el ajuste conserva el multilingüismo del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las obligaciones heredadas del modelo base Qwen2.5-7B-Instruct (también Apache 2.0).
- Advertencia de producción: al ser un modelo con 0 descargas y 0 likes en el momento de la ficha, no hay evidencia de uso en producción ni validación externa; se recomienda evaluar exhaustivamente antes de desplegarlo.
- La plantilla de chat propia sustituye a la del modelo base; usar la plantilla original puede producir salidas incorrectas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sodan/system-one-extraction-qwen2.5-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
