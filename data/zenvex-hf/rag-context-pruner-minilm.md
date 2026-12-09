# zenvex-hf/rag-context-pruner-minilm

## Resumen

El modelo `rag-context-pruner-minilm` es un clasificador de tokens basado en la arquitectura BERT (MiniLM) desarrollado por el usuario `zenvex-hf`. Su propósito es la compresión de prompts en pipelines de generación aumentada por recuperación (RAG): dado un contexto recuperado, el modelo etiqueta cada token para determinar qué fragmentos son relevantes y pueden eliminarse antes de enviar el contexto al modelo generador, reduciendo así el consumo de tokens y el coste de inferencia.

Con 33,2 millones de parámetros y un peso de repositorio de 0,1 GB, es un modelo extremadamente ligero, diseñado para ejecutarse como paso de preprocesamiento en CPU o en GPUs de consumo. Se distribuye bajo licencia Apache 2.0, aunque el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

Su relevancia radica en que ataca un problema operativo concreto de los sistemas RAG en producción: el coste y la latencia derivados de inyectar contextos largos en el prompt del LLM. Al ser un modelo de token-classification, no genera texto, sino que produce una etiqueta por token que permite filtrar o truncar selectivamente el contexto recuperado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM) para token-classification |
| Parametros totales | 33.212.930 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Tamano del repositorio | 0,1 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia BERT, concretamente una variante MiniLM, configurado para la tarea de token-classification. La cabeza de clasificación produce una etiqueta por cada token de entrada, lo que permite identificar los fragmentos del contexto recuperado que deben conservarse frente a los que pueden descartarse en un pipeline RAG.

No se dispone de información publicada sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). La información disponible se limita a los metadatos del repositorio de Hugging Face.

## Capacidades

- Clasificación de tokens para compresión de contexto en pipelines RAG.
- Etiquetado selectivo de fragmentos relevantes frente a irrelevantes dentro de un contexto recuperado.
- Reducción del número de tokens enviados al modelo generador, con el consiguiente ahorro de coste y latencia.
- Ejecución ligera apta para CPU o GPU de consumo por su reducido tamaño (33,2 M de parámetros).
- No genera texto ni realiza razonamiento generativo: es exclusivamente un modelo de clasificación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Compresión de contexto en pipelines RAG de producción: el modelo etiqueta los tokens del contexto recuperado y permite descartar los fragmentos irrelevantes antes de construir el prompt final, reduciendo el número de tokens enviados al LLM generador.
- Reducción de coste en API de LLM de pago: al filtrar contexto redundante, disminuye el consumo de tokens de entrada facturados por proveedores como OpenAI o Anthropic.
- Disminución de latencia en sistemas de atención al cliente: un contexto más corto implica menor tiempo de prefill y respuestas más rápidas en asistentes conversacionales con recuperación documental.
- Preprocesamiento en pipelines de búsqueda aumentada sobre bases documentales extensas: permite seleccionar los pasajes más informativos de un conjunto recuperado antes de la generación.
- Filtrado de ruido en sistemas de preguntas y respuestas sobre documentación técnica: elimina fragmentos de relleno y conserva las secciones relevantes para la consulta.
- Paso ligero en entornos con recursos limitados: al ejecutarse en CPU o GPU de consumo, puede integrarse como etapa previa en despliegues sin GPU dedicada para el generador.
- Moderación de contexto en sistemas multi-tenant: permite recortar selectivamente información no pertinente antes de pasarla al modelo principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (33,2 M de parámetros, ~130 MB en fp32; ~65 MB en fp16).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; también viable en CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: Hugging Face Transformers, vLLM (soporte de token-classification limitado), TGI, ONNX Runtime o llama.cpp no aplica (no es un modelo generativo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Acceso |
|---|---|---|---|---|---|
| rag-context-pruner-minilm | 33,2 M | no disponible | token-classification (RAG) | Apache 2.0 | gated |
| MiniLM-L6-v2 (base) | ~22,7 M | 512 tokens | sentence embeddings | Apache 2.0 | abierto |
| BERT-base-uncased | 110 M | 512 tokens | encoder general | Apache 2.0 | abierto |
| DistilBERT-base | 66 M | 512 tokens | encoder general | Apache 2.0 | abierto |

No se dispone de datos de rendimiento comparativo para este modelo frente a las alternativas indicadas.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatización en CI/CD.
- Idiomas soportados no especificados: se desconoce si el modelo funciona correctamente en castellano u otros idiomas distintos del inglés.
- Longitud de contexto no documentada: no se puede garantizar su comportamiento con contextos muy largos.
- Riesgo de eliminar información relevante: al tratarse de un clasificador de tokens, un umbral de filtrado mal calibrado puede descartar fragmentos necesarios para la respuesta correcta.
- No es un modelo generativo: no puede sustituir al LLM en ninguna etapa de generación.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad en tareas de compresión de contexto.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse.
- Escaso historial de uso (16 descargas, 0 likes): no hay validación comunitaria ni reportes de producción.
- Fecha de creación futura en los metadatos (2026): conviene verificar la autenticidad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/zenvex-hf/rag-context-pruner-minilm
