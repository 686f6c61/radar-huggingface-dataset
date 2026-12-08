# richardyoung/Qwen2.5-Coder-7B-Instruct-heretic1x-general-GGUF

## Resumen

Qwen2.5-Coder-7B-Instruct-heretic1x-general-GGUF es una cuantización en formato GGUF del modelo richardyoung/Qwen2.5-Coder-7B-Instruct-heretic1x-general, un derivado "abliterated" (también etiquetado como heretic) del Qwen2.5-Coder-7B-Instruct de Alibaba. El autor, richardyoung, publica esta variante orientada a investigación con el objetivo de ofrecer un modelo de código de 7B parámetros con las capas de rechazo y censura atenuadas, de modo que pueda estudiarse el comportamiento del modelo base sin las restricciones alineadas originales. El paquete GGUF está pensado para su ejecución en llama.cpp y Ollama, lo que facilita el despliegue en hardware de consumo.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-7B, con 7.615.616.512 parámetros totales (aproximadamente 7,6 mil millones) y una ventana de contexto de 32.768 tokens en la familia Qwen2.5 (dato de la familia base, no verificado en esta ficha concreta). La relevancia actual radica en que combina un modelo de código ampliamente utilizado con una modificación de alineación que lo hace útil para estudiar sesgos, robustez y comportamiento en escenarios de red teaming, además de ofrecer cuantizaciones imatrix listas para usar.

Es importante señalar que el repositorio está restringido (gated) y que la información publicada en la model card es limitada; muchos detalles técnicos del proceso de abliteration y del dataset de entrenamiento no están disponibles en la información proporcionada, por lo que se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5-Coder), derivado abliterated/heretic |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la familia Qwen2.5-Coder-7B-Instruct soporta 32.768 tokens; no confirmado para este derivado) |
| Tipos de cuantizacion | GGUF (multiples niveles; el repo ocupa 32,3 GB, lo que sugiere varias cuantizaciones, incluida imatrix) |
| Idiomas soportados | Ingles (segun la model card; el modelo base Qwen2.5 es multilingue, pero la ficha declara solo en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base no cuantizado) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de aproximadamente 7,6 mil millones de parámetros, derivado de Qwen2.5-Coder-7B-Instruct. Sobre esa base, el autor aplica una técnica de "abliteration" (etiquetada como heretic), que consiste en identificar y modificar las direcciones de activación asociadas al rechazo de peticiones para reducir la probabilidad de respuestas de negativa. El resultado se etiqueta como "general" y "uncensored", orientado a investigación. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se aplicó RLHF o DPO en esta variante concreta; estos datos no están disponibles en la información proporcionada.

La innovación principal es la modificación de alineación y la publicación de cuantizaciones GGUF con imatrix, que preservan mejor la calidad en niveles bajos de bits. El modelo base Qwen2.5-Coder-7B-Instruct fue entrenado por Alibaba con un corpus centrado en código y texto, e incluye capacidades de instrucción y tool calling; sin embargo, el proceso de abliteration puede degradar parcialmente algunas capacidades de razonamiento o coherencia, algo que el autor no documenta cuantitativamente en la información disponible.

## Capacidades

- Generación de texto y código: hereda la capacidad de Qwen2.5-Coder-7B-Instruct para completar, explicar y refactorizar código en múltiples lenguajes de programación.
- Razonamiento y matemáticas: capacidad de resolución de problemas de nivel medio, propia de un modelo de 7B.
- Instrucciones multi-turno: soporta conversaciones con formato chat (etiqueta conversational).
- Tool calling / function calling: el modelo base lo soporta; no se confirma que la abliteration lo preserve íntegramente.
- Modo "uncensored": reduce las negativas a peticiones que el modelo base rechazaría, lo que lo hace útil para investigación de alineación y red teaming.
- Multilingüismo: la ficha declara solo inglés; el modelo base es multilingüe, pero no se garantiza en este derivado.
- Capacidades de visión o audio: no disponibles.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación de alineación y seguridad: permite estudiar cómo cambia el comportamiento de un modelo de código cuando se atenúan las capas de rechazo, comparando respuestas con el modelo base original en experimentos controlados.
- Red teaming y evaluación de robustez: sirve para generar prompts y respuestas adversarias que ayuden a identificar fallos en filtros de seguridad de otros sistemas.
- Generación de código en entornos locales: al estar en GGUF, puede ejecutarse en llama.cpp u Ollama en estaciones de trabajo sin GPU dedicada, útil para autocompletado y refactorización offline.
- Análisis de sesgos en modelos de código: al eliminar parte de la censura, expone sesgos latentes que en el modelo alineado quedan enmascarados, facilitando su auditoría.
- Prototipado de asistentes de programación sin restricciones de contenido: para entornos de investigación donde se necesita que el modelo no rechace peticiones legítimas sobre seguridad ofensiva o análisis de malware.
- Educación y docencia en seguridad: permite demostrar en un aula cómo funcionan las técnicas de abliteration y qué efectos tienen sobre la calidad y la coherencia del modelo.
- Evaluación comparativa de cuantizaciones: el repo incluye varias cuantizaciones GGUF, lo que permite medir la degradación de calidad entre niveles de bits en tareas de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 7,6 B en GGUF Q4_K_M ocupa aproximadamente 4,5-5 GB; en Q8_0 ronda los 8 GB; en FP16 requiere unos 15-16 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100 o H100 para FP16 y serving de alta concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores con cuantizaciones Q4/Q5; en GPUs de 8 GB con Q4 y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio; para serving con mayor throughput, vLLM o TGI si se dispone de los pesos safetensors del modelo base (no incluidos en este repo GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct-heretic1x-general-GGUF (este) | ~7,6 B | No disponible | Apache 2.0 | GGUF | Derivado abliterated, solo inglés declarado, repo gated |
| Qwen2.5-Coder-7B-Instruct (original) | ~7,6 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alineado, multilingüe, benchmarks públicos |
| DeepSeek-Coder-6.7B-Instruct | ~6,7 B | 16.384 tokens | DeepSeek License | safetensors, GGUF | Orientado a código, requiere aceptar licencia |
| CodeLlama-7B-Instruct | ~6,7 B | 16.384 tokens | Llama 2 Community License | safetensors, GGUF | Restricciones de uso comercial |

## Limitaciones y advertencias

- La abliteration puede degradar la coherencia, el razonamiento y la calidad del código en comparación con el modelo base alineado; no hay benchmarks publicados que cuantifiquen esta pérdida.
- Riesgo elevado de generar contenido dañino, ofensivo o inseguro al haberse atenuado las capas de rechazo; no es apto para producción sin filtros adicionales.
- Sesgos conocidos: hereda los sesgos del corpus de entrenamiento de Qwen2.5-Coder, que no están documentados en esta ficha.
- Riesgo de alucinación en código y en afirmaciones factuales, propio de un modelo de 7B.
- Idiomas: la ficha declara solo inglés; el uso en castellano puede ser deficiente.
- Licencia Apache 2.0 permite uso comercial, pero el autor no garantiza idoneidad para producción y el repositorio está restringido (requiere aceptar condiciones).
- El acceso gated implica que no puede descargarse de forma anónima ni integrarse en pipelines automatizados sin credenciales.
- No se dispone de información sobre el dataset de abliteration ni sobre posibles contaminaciones.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-Coder-7B-Instruct-heretic1x-general-GGUF
- Modelo base (no cuantizado): https://huggingface.co/richardyoung/Qwen2.5-Coder-7B-Instruct-heretic1x-general
- Referencia arXiv citada en tags: arxiv:2612.06691 (no verificable en la información proporcionada)
- Qwen2.5-Coder-7B-Instruct original: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
