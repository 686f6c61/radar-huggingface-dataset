# vwdvaan/Mistral-7B-Instruct-v0.3-Q5_K_M-GGUF

## Resumen

`vwdvaan/Mistral-7B-Instruct-v0.3-Q5_K_M-GGUF` es una cuantización en formato GGUF del modelo `mistralai/Mistral-7B-Instruct-v0.3`, generada automáticamente mediante el espacio `gguf-my-repo` de ggml.ai y el conversor de llama.cpp. El modelo original lo desarrolla Mistral AI y pertenece a la familia Mistral 7B, un transformer decoder-only de 7.248.023.552 parámetros con licencia Apache 2.0 y una ventana de contexto de 32.768 tokens en su versión v0.3.

La relevancia de esta variante concreta es práctica: al estar cuantizada en Q5_K_M, reduce el peso del repositorio a unos 5,1 GB, lo que permite ejecutar el modelo en GPUs de consumo y en CPU con llama.cpp, manteniendo una calidad muy cercana al modelo en precisión completa. Es una opción habitual para prototipado local, despliegue en entornos sin GPU dedicada y aplicaciones conversacionales con requisitos de privacidad.

Esta ficha se centra en la variante GGUF publicada por el usuario `vwdvaan`, que tiene 161 descargas y 0 likes en el momento de la consulta, y referencia los datos del modelo base cuando la información de la cuantización no los detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral 7B) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base v0.3) |
| Tipos de cuantizacion | Q5_K_M (GGUF); el repo contiene esta única cuantización |
| Idiomas soportados | no disponible en la ficha; el modelo base está orientado a inglés y lenguajes de programación |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base `Mistral-7B-Instruct-v0.3` es un transformer decoder-only de 7.248 millones de parámetros con atención de ventana deslizante (sliding window attention) y attention de consultas agrupadas (GQA), lo que reduce el coste de memoria de la caché KV. La versión v0.3 amplía la longitud de contexto hasta 32.768 tokens y añade soporte para la API de function calling de Mistral, además de un tokenizador v3 con vocabulario ampliado.

El entrenamiento del modelo base combina preentrenamiento sobre datos de texto y código, seguido de ajuste fino supervisado y optimización con preferencias (DPO) para alinearlo como modelo instructivo. La variante publicada por `vwdvaan` no añade entrenamiento: es una conversión directa a GGUF con cuantización Q5_K_M realizada con llama.cpp y el espacio `gguf-my-repo` de ggml.ai. Q5_K_M emplea cuantización de bloques con mezcla de precisión (5 bits en la mayoría de tensores y mayor precisión en capas sensibles), lo que suele ofrecer un equilibrio entre tamaño y fidelidad respecto al modelo original.

## Capacidades

- Generación de texto conversacional multi-turno con formato de chat instructivo.
- Razonamiento general y resolución de problemas de complejidad media.
- Generación y explicación de código en lenguajes habituales (Python, JavaScript, C++, etc.).
- Matemáticas básicas y de nivel intermedio.
- Soporte de tool calling / function calling, heredado de la versión v0.3 del modelo base.
- Capacidad de seguir instrucciones estructuradas y plantillas de chat.
- Multilingüismo limitado: el modelo base está principalmente orientado a inglés; el rendimiento en castellano es funcional pero inferior.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno con hasta 32.768 tokens de contexto, adecuado para chatbots de soporte en entornos donde no se quiere enviar datos a la nube.
- Generación de código en estaciones de trabajo: con Q5_K_M y llama.cpp se puede integrar en editores o pipelines locales para autocompletado y explicación de código sin GPU de gama alta.
- Procesamiento de documentos largos: la ventana de 32.768 tokens permite resumir informes, contratos o artículos extensos en una sola pasada.
- Prototipado de agentes con tool calling: la API de function calling de Mistral permite conectar el modelo a herramientas externas (búsqueda, cálculo, APIs) en pruebas de concepto.
- Clasificación y extracción de información: generación de resúmenes estructurados, extracción de entidades o etiquetado de textos en lotes mediante llama-server.
- Educación y tutoría: explicaciones paso a paso de conceptos técnicos o matemáticos en un entorno offline.
- Evaluación comparativa de cuantizaciones: útil como referencia Q5_K_M para medir la pérdida de calidad frente al modelo en fp16 en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta cuantización concreta. El modelo base `Mistral-7B-Instruct-v0.3` cuenta con evaluaciones publicadas por Mistral AI en su model card original, pero no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6 GB con Q5_K_M y contexto moderado (2.048-4.096 tokens); el peso del fichero GGUF es de unos 5,1 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10, L4; también funciona en A100/H100 aunque está sobredimensionado para ellas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (con contexto reducido) y cómodamente en 12 GB o más.
- Opciones de despliegue: llama.cpp (CLI y llama-server), Ollama, LM Studio, text-generation-webui; el tag `vllm` aparece en los metadatos, pero vLLM no ejecuta GGUF de forma nativa sin conversión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-Q5_K_M-GGUF (este) | 7,25 B | 32.768 | Apache 2.0 | GGUF | Cuantización Q5_K_M, ~5,1 GB |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25 B | 32.768 | Apache 2.0 | safetensors | Modelo base en precisión completa |
| Mistral-7B-Instruct-v0.2 (GGUF Q5_K_M) | 7,24 B | 32.768 | Apache 2.0 | GGUF | Versión anterior, sin function calling nativo |
| Llama 3.1 8B Instruct (GGUF Q5_K_M) | 8,03 B | 131.072 | Llama 3.1 Community | GGUF | Contexto mayor, licencia más restrictiva |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo base hereda sesgos de sus datos de entrenamiento; no se documentan mitigaciones específicas en esta cuantización.
- Riesgo de alucinación: presente, como en todos los modelos de 7B; conviene validar salidas en aplicaciones críticas.
- Limitaciones de contexto e idioma: aunque el contexto es de 32.768 tokens, el rendimiento en castellano es inferior al inglés y el modelo no está optimizado para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base incluye un `extra_gated_description` en su model card que remite a la política de privacidad de Mistral AI; conviene revisar los términos del modelo original antes de desplegarlo.
- Caveat de producción: esta cuantización la ha generado un tercero (`vwdvaan`) de forma automática con `gguf-my-repo`; no hay garantía de validación por parte de Mistral AI ni benchmarks específicos de esta versión.
- El tag `vllm` en los metadatos puede inducir a error: el formato GGUF requiere llama.cpp u otro runtime compatible, no vLLM directamente.
- La cuantización Q5_K_M introduce una pérdida pequeña pero no nula de calidad frente al modelo en fp16.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/vwdvaan/Mistral-7B-Instruct-v0.3-Q5_K_M-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Espacio gguf-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Política de privacidad de Mistral AI: https://mistral.ai/terms/
