# prithivMLmods/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-GGUF es una conversión a formato GGUF del modelo Huihui-Qwen4-35B-A3B-abliterated, una variante "abliterated" (con las direcciones de rechazo ortogonalizadas) del Qwen4-35B-A3B de Alibaba. La conversión la publica prithivMLmods en Hugging Face y el modelo base lo genera huihui-ai mediante técnicas de abliteration sobre los pesos del modelo original, sin emplear TransformerLens. El resultado es un modelo multimodal de tipo image-text-to-text con arquitectura Mixture-of-Experts que acepta entradas de imagen y texto y genera texto.

El modelo conserva la arquitectura del Qwen4-35B-A3B: 35B parámetros en el núcleo con 3B activos por token, 20B de embeddings n-gram, una capa MTP (Multi-Token Prediction) de 2B y una ventana de contexto nativa de 1M tokens. La variante GGUF añade decodificación especulativa integrada en los propios pesos mediante la capa MTP, lo que acelera la inferencia local sin necesidad de un modelo borrador separado. El checkpoint safetensors declara 56.376.690.560 parámetros reales, coherente con la suma de núcleo, embeddings y capa MTP.

Es relevante para investigadores que necesitan evaluar el comportamiento de un modelo sin filtros de rechazo en entornos controlados, y para desarrolladores que quieren desplegar un MoE multimodal de contexto muy largo en llama.cpp, vLLM o SGLang. La licencia Apache 2.0 facilita su uso, aunque la naturaleza "uncensored" del modelo exige precaución en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal image-text-to-text, con capa MTP (Multi-Token Prediction) |
| Parametros totales | 56.376.690.560 (nucleo 35B + embeddings n-gram 20B + capa MTP 2B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | GGUF (multiples niveles; el repo ocupa 612,9 GB, incluye BF16 safetensors y conversiones GGUF) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, 33 shards) y GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con capacidades multimodales (entrada de imagen y texto, salida de texto). El núcleo tiene 35B parámetros con 3B activos por token, a los que se suman 20B de embeddings n-gram y una capa MTP de 2B que habilita decodificación especulativa integrada. La ventana de contexto nativa es de 1M tokens. La variante abliterated se obtiene ortogonalizando las direcciones de rechazo en las capas de índice 0-based de la 3 a la 31, preservando la arquitectura multimodal original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La innovación técnica destacable es la capa MTP para decodificación especulativa sin modelo borrador, y el soporte de niveles de `reasoning_effort` controlables (desde `xhigh` hasta `low`/`off`) con generación en streaming vía Transformers usando `trust_remote_code=True`.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`reasoning_effort` de `xhigh` a `off`).
- Entrada multimodal image-text-to-text: procesa imágenes junto con texto.
- Decodificación especulativa integrada mediante capa MTP (sin modelo borrador externo).
- Generación en streaming a través de Transformers.
- Comportamiento "uncensored": reducción de rechazos respecto al modelo base.
- Compatibilidad con llama.cpp, vLLM, SGLang y Docker Model Runner.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM sin filtros de rechazo en entornos controlados, comparando sus respuestas con las del Qwen4-35B-A3B original para analizar el efecto de la abliteration en las capas 3 a 31.
- Procesamiento de documentos largos con imágenes: gracias a su contexto de 1M tokens y su entrada image-text-to-text, puede analizar informes extensos con figuras, tablas escaneadas o capturas integradas en una sola pasada.
- Despliegue local en llama.cpp: la conversión GGUF con MTP permite ejecutar un MoE multimodal de 35B (3B activos) en hardware de gama alta con decodificación especulativa integrada, útil para prototipos y pruebas offline.
- Evaluación de decodificación especulativa: la capa MTP de 2B sirve para medir la aceleración de throughput frente a decodificación autoregresiva estándar en distintos niveles de cuantización.
- Generación de texto controlada por esfuerzo de razonamiento: los niveles `reasoning_effort` permiten ajustar el coste computacional entre tareas simples (`off`) y análisis complejos (`xhigh`) en un mismo endpoint.
- Integración en pipelines de investigación con vLLM o SGLang: el formato GGUF y la compatibilidad con estos motores permiten servir el modelo en clústeres con GPUs de datacenter para experimentos de evaluación a escala.
- Análisis de imágenes en entornos de investigación: el pipeline image-text-to-text habilita tareas de descripción, extracción de información y respuesta a preguntas sobre imágenes sin restricciones de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 56,4B parámetros totales, en BF16 se requieren aproximadamente 113 GB; en cuantizaciones GGUF de 4 bits, del orden de 30-35 GB, aunque la cifra exacta depende del nivel de cuantización elegido.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, un MoE de 35B con 3B activos encaja en GPUs de datacenter (A100, H100) y, en cuantizaciones bajas, en GPUs consumer de gama alta con suficiente VRAM.
- ¿Cabe en GPU consumer?: probablemente en cuantizaciones de 4 bits o inferiores en GPUs con 24 GB o más, aunque no se confirma en la información disponible.
- Opciones de despliegue: llama.cpp (llama-cli), vLLM, SGLang, Docker Model Runner, Transformers con `trust_remote_code=True`.
- Latencia y throughput: no disponible. La capa MTP está diseñada para acelerar la inferencia local mediante decodificación especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF | 56,4B | 3B | 1M | Apache 2.0 | Safetensors, GGUF |
| Qwen4-35B-A3B (base original) | 35B nucleo | 3B | 1M | no disponible | no disponible |
| Huihui-Qwen4-35B-A3B-abliterated (safetensors) | 56,4B | 3B | 1M | Apache 2.0 | Safetensors BF16 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la abliteration elimina parte de los filtros de rechazo, por lo que puede generar contenido inapropiado, peligroso u ofensivo. No apto para producción sin capas de moderación externas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; al ser un derivado modificado, el comportamiento puede desviarse del modelo original.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza del modelo exige revisión legal y ética antes de desplegarlo.
- El repo ocupa 612,9 GB, lo que implica requisitos de almacenamiento considerables para descargar todos los formatos.
- Uso previsto estrictamente en entornos de investigación y experimentación controlados según la model card.
- No se documentan capacidades de tool calling ni de agente; no asumirlas en producción.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/prithivMLmods/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/prithivMLmods
