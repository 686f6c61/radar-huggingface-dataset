# Neurobrix/granite-3.1-1b-a400m-instruct-nbx

## Resumen

`Neurobrix/granite-3.1-1b-a400m-instruct-nbx` es una conversión del modelo IBM Granite 3.1 1B A400M Instruct al formato y runtime propietarios de Neurobrix (etiquetas `nbx`, `triton`, `local-inference`). Se trata de un fine-tune del checkpoint oficial `ibm-granite/granite-3.1-1b-a400m-instruct`, empaquetado para ejecutarse mediante la librería `neurobrix` en lugar de las herramientas estándar del ecosistema (transformers, llama.cpp, vLLM).

El modelo base es un transformer denso de 1.000 millones de parámetros con 400 millones de parámetros activos según la nomenclatura de IBM (A400M), orientado a instrucciones y despliegue en entornos con recursos limitados. La relevancia de esta ficha radica en que ofrece una alternativa de inferencia local con kernels Triton, pero con acceso restringido (gated) y sin documentación pública de idiomas, cuantizaciones ni benchmarks en la información disponible.

El repositorio ocupa 2,8 GB, lo que sugiere pesos en precisión completa o semi-precisa junto con artefactos del runtime. No se dispone de información sobre el proceso de conversión, la fidelidad numérica respecto al original ni el soporte multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de IBM Granite 3.1 1B A400M) |
| Parametros totales | 1B (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE; la nomenclatura A400M de IBM no implica mezcla de expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario Neurobrix (`.nbx`), librería `neurobrix`; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base `ibm-granite/granite-3.1-1b-a400m-instruct`, un transformer denso de 1B parámetros afinado para instrucciones por IBM. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

La innovación de esta variante es el empaquetado para el runtime Neurobrix con kernels Triton, orientado a inferencia local. No se documenta si la conversión introduce cambios en la arquitectura, en la tokenización o en el comportamiento respecto al checkpoint original, ni si se ha validado la equivalencia numérica entre ambos.

## Capacidades

- Generación de texto condicionada a instrucciones, heredada del modelo base Instruct.
- Razonamiento y respuesta a preguntas de propósito general (capacidad inferida del modelo base; no verificada en esta variante).
- Generación de código y matemáticas básicas (capacidad típica de Granite 3.1 1B Instruct; no documentada específicamente aquí).
- Soporte de tool calling / function calling: no disponible en la información de esta variante.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo sin GPU de datacenter: el tamaño de 1B parámetros permite ejecutar el modelo en CPU o en GPUs consumer mediante el runtime Neurobrix con kernels Triton, adecuado para prototipos y pruebas de concepto.
- Clasificación y extracción de información en pipelines internos: un modelo Instruct de 1B puede etiquetar textos, resumir documentos cortos o extraer campos estructurados en entornos con requisitos de privacidad donde no se permite enviar datos a APIs externas.
- Asistente de código en editores locales: el modelo base Granite 3.1 1B Instruct está orientado a tareas de programación; esta variante permitiría autocompletado y explicación de fragmentos si el runtime Neurobrix expone una API compatible.
- Generación de borradores y reescritura de textos: útil para tareas de redacción asistida de baja latencia en aplicaciones de escritorio o servidores modestos.
- Evaluación de la cadena de herramientas Neurobrix: este checkpoint sirve como banco de pruebas para medir el rendimiento de los kernels Triton frente a implementaciones estándar (llama.cpp, transformers) en el mismo modelo base.
- Chatbot de soporte de alcance limitado: con contexto corto y tareas acotadas, un modelo de 1B puede gestionar diálogos simples de FAQ o triaje de tickets, siempre que se valide su calidad frente al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repo (2,8 GB) y los 1B parámetros, se estima en torno a 2-4 GB en fp16/bf16 y menos con cuantización, aunque no se documentan formatos cuantizados.
- GPU recomendadas: no disponible; el uso de Triton sugiere compatibilidad con GPUs NVIDIA (A100, H100, RTX serie 30/40) y posiblemente AMD ROCm, sin confirmación.
- GPU consumer: previsiblemente cabe en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares por el tamaño del modelo, pero no está verificado.
- Opciones de despliegue: únicamente la librería `neurobrix` según la metadata; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neurobrix/granite-3.1-1b-a400m-instruct-nbx | 1B | no disponible | Apache 2.0 | Gated en Hugging Face |
| ibm-granite/granite-3.1-1b-a400m-instruct | 1B | no disponible en esta ficha | Apache 2.0 | Público en Hugging Face |
| Llama 3.2 1B Instruct | 1,24B | 128K (según documentación pública de Meta) | Llama 3.2 Community License | Público con aceptación |
| Qwen2.5-1.5B-Instruct | 1,54B | 32K (según documentación pública de Alibaba) | Apache 2.0 | Público en Hugging Face |

La comparativa se limita a datos públicos de los modelos alternativos; no hay benchmarks de esta variante que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que complica la automatización en CI/CD.
- Formato propietario: los pesos no están en safetensors ni GGUF, por lo que no se pueden cargar con herramientas estándar del ecosistema; dependencia total de la librería `neurobrix`.
- Sin documentación de idiomas: no se puede asumir soporte multilingüe más allá de lo que ofrezca el modelo base.
- Sin benchmarks publicados: no hay evidencia de que la conversión preserve la calidad del checkpoint original.
- Riesgo de alucinación: inherente a modelos de 1B parámetros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Sesgos: no documentados en esta variante; se heredan los del modelo base IBM Granite 3.1 1B Instruct.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del runtime Neurobrix por separado.
- Contexto no especificado: no se conoce la ventana máxima efectiva tras la conversión.
- Repositorio con 0 likes y 717 descargas: adopción limitada, lo que reduce la probabilidad de soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/granite-3.1-1b-a400m-instruct-nbx
- Modelo base: https://huggingface.co/ibm-granite/granite-3.1-1b-a400m-instruct
