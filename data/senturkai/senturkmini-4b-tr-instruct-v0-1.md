# SenturkAI/SenturkMini-4B-TR-Instruct-v0.1

## Resumen

SenturkMini-4B-TR-Instruct-v0.1 es un modelo de lenguaje compacto de 4.047 millones de parámetros, desarrollado por SenturkAI sobre la base de Qwen/Qwen3-4B-Base. Está especializado en tareas empresariales en turco y se distribuye con licencia Apache-2.0. El modelo nace de un proceso de investigación y desarrollo interno de la compañía y se publica como candidato depurado tras pruebas comparativas, no como un producto final pulido.

La propuesta diferencial es un enfoque en tareas corporativas concretas (RAG, resumen de documentos, extracción de JSON estructurado, Text-to-SQL, NER, clasificación, análisis de sentimiento y extracción de palabras clave) en lugar de conversación generalista. Para ello se amplió el vocabulario original con 10.000 tokens turcos hasta los 161.600, se aplicó un entrenamiento continuado (CPT) sobre corpus turco y un ajuste supervisado (SFT) multietapa con datos destilados de modelos de referencia.

La arquitectura es un transformer causal Qwen3ForCausalLM de 36 capas y dimensión oculta 2560, con una ventana de contexto recomendada de 16.384 tokens (aunque el `max_position_embeddings` heredado es 32.768). El modelo se entrenó con el modo de razonamiento desactivado: no genera bloques de etiquetas think y responde directamente. Se ofrece en safetensors BF16 y en tres cuantizaciones GGUF, lo que facilita su despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, 36 capas, hidden size 2560) |
| Parametros totales | 4.047.207.936 (~4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens recomendados; `max_position_embeddings` heredado de 32.768 |
| Tipos de cuantizacion | BF16 (safetensors y GGUF), Q8_0, Q4_K_M |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF (BF16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer causal denso de 36 capas con dimensión oculta de 2560. Sobre esa base, SenturkAI aplicó un entrenamiento continuado (CPT) multietapa con un corpus amplio de texto turco, seguido de un ajuste supervisado (SFT) también multietapa cuyos datos se obtuvieron por destilación a partir de modelos de referencia por tarea. El vocabulario se expandió en 10.000 tokens turcos, pasando de la cifra original a 161.600, con el objetivo de reducir la fragmentación de raíces y sufijos del turco, un idioma aglutinante con alta carga morfológica.

Una decisión técnica destacable es la ausencia total de alineamiento de preferencias: no se aplicó DPO, RPO ni RLHF. Asimismo, el modelo se entrenó con el modo de razonamiento desactivado en todas las etapas, de modo que no produce bloques de etiquetas think ni requiere un parámetro de activación; la plantilla de chat no incluye esa ruta y el modelo emite la respuesta final directamente. El formato de conversación es ChatML, con tokens especiales `<|im_start|>` (151644) y `<|im_end|>` (151645, eos) y `<|endoftext|>` (151643, pad/bos). El autor advierte que durante el desarrollo se probaron enfoques experimentales, en ocasiones alejados de la literatura, y que el modelo puede producir errores puntuales.

## Capacidades

- Generación de texto en turco orientada a tareas, no a conversación generalista.
- Extracción de JSON estructurado y salida con formato controlado (structured output).
- Generación de SQL a partir de lenguaje natural (Text-to-SQL).
- Reconocimiento de entidades nombradas (NER) y extracción de entidades.
- Clasificación de texto, filtrado lógico y análisis de sentimiento.
- Extracción de palabras clave y resumen de documentos.
- Soporte de RAG sobre contextos de hasta 16.384 tokens.
- Tokens de tool calling definidos en el vocabulario (`<tool_call>`, `</tool_call>`, `<tool_response>`, `</tool_response>`), heredados del modelo base.
- Respuesta directa sin modo de razonamiento (non-thinking): no genera bloques de etiquetas think.
- Capacidad multilingüe limitada al turco según la model card; no se declaran otros idiomas.

## Casos de uso

- Extracción de JSON estructurado en pipelines de ingesta: el modelo convierte texto libre turco en objetos JSON con un esquema predefinido, adecuado para alimentar bases de datos o sistemas de gestión documental sin postprocesado complejo.
- Generación de SQL para analítica interna: a partir de preguntas en turco sobre un esquema conocido, produce consultas SQL que pueden integrarse en herramientas de BI o asistentes de datos para equipos no técnicos.
- RAG sobre documentación corporativa: con 16.384 tokens de contexto puede recibir varios fragmentos recuperados y responder con citas o resúmenes, lo que encaja en asistentes internos de conocimiento.
- Resumen de documentos empresariales: contratos, informes o actas en turco pueden condensarse en resúmenes breves, aprovechando la ventana de contexto para documentos de extensión media.
- NER y anonimización: detección de nombres, organizaciones, fechas e importes en textos turcos para tareas de cumplimiento, enmascarado de datos o extracción de metadatos.
- Clasificación y enrutado de tickets: categorización automática de solicitudes de soporte o correos entrantes por área, con salida etiquetada y temperatura baja (0.30) para maximizar la consistencia.
- Análisis de sentimiento en reseñas o encuestas: clasificación de opiniones en turco para paneles de voz del cliente, con la ventaja de un modelo pequeño que puede desplegarse en infraestructura propia.
- Asistente de atención al cliente con contexto largo: gestión de conversaciones multi-turno con historial e instrucciones de negocio dentro de la ventana de 16K tokens, sin necesidad de GPU de gran tamaño.

## Benchmarks y rendimiento

La model card describe una evaluación mediante prueba ciega con un benchmark corporativo en turco para modelos pequeños, preparado de forma independiente y puntuado por un modelo juez con escala sobre 10. Sin embargo, el texto proporcionado se interrumpe antes de mostrar la tabla de resultados, por lo que no se dispone de las puntuaciones numéricas.

| Benchmark | Resultado |
|---|---|
| Benchmark corporativo turco (prueba ciega, LLM-as-a-Judge) | no disponible (datos truncados en la información proporcionada) |
| MMLU, HumanEval, GSM8K u otros estándar | no disponible |

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: unos 8,1 GB de pesos más overhead de activaciones y caché KV; en la práctica, 10-12 GB para contextos de 16K.
- VRAM estimada en Q8_0: alrededor de 4,3 GB de pesos; 6-8 GB con contexto largo.
- VRAM estimada en Q4_K_M: aproximadamente 2,5 GB de pesos; cabe en GPUs de 6-8 GB con contexto moderado.
- GPU recomendadas: A100 o H100 para despliegue en producción con concurrencia; RTX 4090, RTX 3090 o L40S para desarrollo y servicio de baja concurrencia; RTX 4060 Ti de 16 GB o RTX 3060 de 12 GB para las cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, especialmente en Q4_K_M y Q8_0; en BF16 requiere al menos 12 GB de VRAM.
- Opciones de despliegue: transformers, Text Generation Inference (TGI), vLLM, llama.cpp y Ollama con los ficheros GGUF; el modelo está etiquetado como compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenturkMini-4B-TR-Instruct-v0.1 | ~4,05B | 16K recomendado (32K máx. heredado) | turco | Apache-2.0 | Hugging Face |
| Qwen3-4B-Base | ~4B | 32K | multilingüe | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct | ~4B | 32K | multilingüe | Apache-2.0 | Hugging Face |
| Modelos turcos de ~4B comparables | no disponible | no disponible | turco | no disponible | no disponible |

La comparación directa con alternativas turcas de tamaño similar no está disponible en la información proporcionada. Frente a Qwen3-4B-Base e Instruct, la diferencia principal es la especialización en turco (vocabulario ampliado y CPT/SFT sobre corpus turco) y la ausencia de modo de razonamiento, a costa de un contexto recomendado menor (16K frente a 32K).

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no es perfecto y que puede producir errores o salidas inesperadas, al haberse usado enfoques experimentales durante el desarrollo.
- No se aplicó alineamiento de preferencias (DPO, RPO ni RLHF), por lo que puede mostrar respuestas menos alineadas con expectativas de seguridad o estilo que modelos con esa etapa.
- Riesgo de alucinación inherente a modelos de 4B; en tareas de extracción y SQL conviene validar la salida de forma programática.
- Idioma limitado al turco según la model card; el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto recomendado de 16.384 tokens, aunque el límite técnico heredado sea 32.768; usar más allá de 16K puede degradar la calidad.
- Sin modo de razonamiento: no es adecuada para tareas que requieran cadenas de pensamiento largas o verificación paso a paso.
- Licencia Apache-2.0, que permite uso comercial, pero sin garantías del autor; conviene evaluar el modelo en el dominio concreto antes de producción.
- Repositorio con pocas descargas (104) y sin likes en el momento de la consulta, lo que limita la validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SenturkAI/SenturkMini-4B-TR-Instruct-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio del autor: no disponible
- Paper o blog técnico: no disponible
- Demo: no disponible
