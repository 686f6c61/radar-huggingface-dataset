# Sankar-2910/genz-translator

## Resumen

GenZ Translator es un modelo de lenguaje compacto de 29.653.568 parámetros (~30M) desarrollado por el usuario Sankar-2910 y publicado en Hugging Face. Su tarea es especializada: traducir jerga y abreviaturas de la generación Z (inglés informal de internet) a inglés estándar, preservando el significado, la emoción y el contexto original. No es un asistente generalista, sino un traductor de un solo turno orientado a mensajes cortos de redes sociales.

Arquitectura: transformer decoder-only de estilo Llama, con 7 capas, dimensión oculta de 448, 7 cabezas de atención (7 KV heads), tamaño intermedio de 1.792 y un vocabulario de 8.000 tokens mediante un tokenizador BPE a nivel de byte personalizado. La longitud de contexto es de solo 384 tokens, coherente con su uso previsto para mensajes breves.

Su relevancia radica en ser un ejemplo de modelo ultracompacto ajustado para una tarea concreta, capaz de ejecutarse en dispositivos con recursos muy limitados: el autor muestra una demo móvil con latencia inferior a 50 ms en un dispositivo con 4 GB de RAM ejecutando otras aplicaciones en segundo plano. Está publicado bajo licencia Apache 2.0 y en formato safetensors, compatible con la librería Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 29.653.568 (~30M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Capas | 7 |
| Dimension oculta | 448 |
| Cabezas de atencion | 7 |
| KV heads | 7 |
| Tamano intermedio | 1.792 |
| Vocabulario | 8.000 tokens |
| Tokenizador | BPE a nivel de byte personalizado |
| Framework | PyTorch / Transformers |
| Tarea prevista | Traduccion de jerga en un solo turno |
| Embeddings atados | No (`tie_word_embeddings=False`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de inspiración Llama, con 7 capas, dimensión oculta de 448 y 7 cabezas de atención con 7 KV heads (atención multi-cabeza completa, sin grouped-query attention). El tamaño intermedio es de 1.792 y el vocabulario de 8.000 tokens, gestionado por un tokenizador BPE a nivel de byte personalizado. Los pesos de embeddings de entrada y de la cabeza de salida no están atados (`tie_word_embeddings=False`), lo que explica en parte el recuento de parámetros.

El entrenamiento parte de un ajuste fino sobre el conjunto de datos `Sankar-2910/genz-to-english`, propiedad del mismo autor. La versión actual (v2) incorpora una etapa adicional de ajuste fino continuado orientada a mejorar la traducción de abreviaturas comunes (`WYD`, `tbh`, `omw`, `ty`, `np`) y de preguntas sobre el significado de expresiones de jerga. Durante esa etapa, la pérdida de validación combinada pasó de 0,9301 a 0,3704, y la pérdida de validación curada (82 ejemplos) bajó de 1,3334 a 0,2168, mientras que la pérdida de validación general apenas cambió (de 0,5268 a 0,5241). No se documenta el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Traducción de abreviaturas comunes de internet (`WYD`, `tbh`, `omw`, `ty`, `np`) a inglés estándar.
- Reescritura de mensajes informales y jerga Gen Z a inglés conversacional natural, preservando significado, emoción, actitud y contexto.
- Respuesta a preguntas sobre el significado de expresiones de jerga ("meaning questions"), con una tasa de acierto del 100 % en el benchmark artesanal de la v2.
- Procesamiento de mensajes cortos, leyendas y publicaciones de redes sociales (contexto de 384 tokens).
- Capacidad de "passthrough": devolver la entrada sin cambios cuando no contiene jerga que traducir.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingües: no disponibles; el modelo está entrenado y etiquetado únicamente para inglés.

## Casos de uso

- Moderación y comprensión de contenido en redes sociales: normalizar mensajes escritos en jerga Gen Z a inglés estándar antes de pasarlos a sistemas de moderación o análisis de sentimiento, gracias a su contexto de 384 tokens suficiente para publicaciones y comentarios breves.
- Atención al cliente en canales informales: traducir mensajes de usuarios jóvenes escritos con abreviaturas a inglés claro para que un agente humano o un sistema posterior los interprete sin ambigüedad.
- Análisis de opiniones y tendencias: preprocesar comentarios y reseñas en jerga para alimentar pipelines de análisis de sentimiento o extracción de temas.
- Filtrado y etiquetado de datasets: limpiar corpus de redes sociales convirtiendo jerga a inglés estándar como paso previo a tareas de entrenamiento o anotación.
- Aplicaciones móviles y de bajo consumo: el modelo cabe en dispositivos con 4 GB de RAM y ofrece latencias inferiores a 50 ms en demo móvil, lo que lo hace apto para traducción en local sin conexión.
- Educación y divulgación: explicar a padres, tutores o profesores el significado de expresiones de jerga que aparecen en mensajes de adolescentes.
- Prototipado e investigación con modelos compactos: base ligera para experimentar con ajuste fino de tareas de traducción especializada con muy pocos recursos de cómputo.

## Benchmarks y rendimiento

Benchmark artesanal (tasa de aprobación por categoría, v1 frente a v2):

| Categoría | Ejemplos | v1 | v2 |
|---|---:|---:|---:|
| Abreviaturas | 39 | 82 % | 100 % |
| Abreviaturas contextuales | 16 | 88 % | 94 % |
| Preguntas de significado | 11 | 27 % | 100 % |
| Overflow | 1 | 100 % | 100 % |
| Párrafos | 5 | 100 % | 100 % |
| Passthrough | 8 | 75 % | 75 % |
| Polaridad | 10 | 90 % | 90 % |
| Preservación de significado | 7 | 57 % | 71 % |
| Robustez | 37 | 86 % | 92 % |
| Jerga | 34 | 91 % | 88 % |
| **Total categorías puntuadas** | — | **80,2 %** | **92,4 %** |

Benchmark sobre conjunto reservado (held-out):

| Métrica | v1 | Este modelo |
|---|---:|---:|
| Exact match | 15,2 % | 14,5 % |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100 % | 100 % |
| Jerga residual en la salida | 0,0 % | 0,1 % |
| Salidas en estilo definición | 0,1 % | 0,0 % |
| Latencia, batch size 32 | 4,1 ms/prompt | 4,7 ms/prompt |

Pérdida de validación durante el ajuste fino v2:

| Métrica | Antes | Checkpoint seleccionado |
|---|---:|---:|
| Pérdida de validación general | 0,5268 | 0,5241 |
| Pérdida de validación curada | 1,3334 | 0,2168 |
| Pérdida de validación combinada | 0,9301 | 0,3704 |

Advertencia del autor: el benchmark artesanal mide reglas de evaluación por categoría y no debe interpretarse como precisión universal de traducción. El exact match del conjunto reservado no mejora en la v2 (incluso baja ligeramente), y el conjunto de validación curada solo tiene 82 ejemplos, por lo que sus cifras deben tomarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 120 MB en fp32 (30M parámetros × 4 bytes) más el overhead de activaciones; en fp16/bf16, aproximadamente 60 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPU de gama baja (por ejemplo, GTX 1650, RTX 3060 o superiores). En entornos de servidor, cualquier A100, H100 o L4 es sobredimensionado para esta carga.
- Cabe en GPU consumer: sí, en cualquier GPU con más de 1 GB de VRAM, y también en dispositivos móviles con 4 GB de RAM según la demo del autor.
- Opciones de despliegue: Transformers (PyTorch), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles (etiqueta `endpoints_compatible`). No se documentan pesos GGUF ni soporte explícito de llama.cpp u Ollama, aunque la arquitectura Llama-style podría convertirse.
- Latencia y throughput: 4,7 ms por prompt con batch size 32 en la evaluación del autor; en la demo móvil, latencia inferior a 50 ms con 4 GB de RAM y otras aplicaciones en segundo plano.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GenZ Translator (Sankar-2910) | 29,6M | 384 tokens | Traducción de jerga Gen Z a inglés | Apache 2.0 | Hugging Face |
| Modelos de traducción NMT clásicos (p. ej. Helsinki-NLP MarianMT) | ~70-300M | ~512 tokens | Traducción general entre idiomas | Variable (MIT/Apache) | Hugging Face |
| Modelos de lenguaje pequeños (p. ej. GPT-2 124M, SmolLM 135M) | 124-135M | 512-2.048 tokens | Generación de texto general | Variable (MIT/Apache) | Hugging Face |
| Modelos especializados en jerga o normalización de texto | No disponible | No disponible | Normalización de texto informal | No disponible | No disponible |

La comparativa con modelos de la misma categoría exacta (traducción de jerga Gen Z) no está disponible en la información proporcionada. Frente a modelos de traducción NMT clásicos, GenZ Translator es entre 2 y 10 veces más pequeño, pero su contexto es mucho más corto y su alcance está limitado a inglés informal.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse con un dataset propio y limitado de jerga Gen Z, el modelo puede reflejar los sesgos de ese corpus.
- Riesgo de alucinación: bajo en su tarea prevista (traducción de mensajes cortos), pero el modelo no está diseñado para recuperación de conocimiento ni conversación general; fuera de su dominio puede generar salidas incoherentes.
- Limitaciones de contexto: solo 384 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Limitaciones de idioma: únicamente inglés; no traduce entre idiomas ni maneja texto multilingüe o mezclado.
- Limitaciones de robustez documentadas por el autor: mal rendimiento con ortografías inusuales, caracteres repetidos, texto con mezcla de idiomas, URLs y preservación de todos los detalles de la entrada.
- Evaluación: el exact match del conjunto reservado es bajo (14,5 %) y no mejora respecto a la v1; el benchmark artesanal no equivale a precisión universal de traducción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no hay restricciones adicionales documentadas.
- Caveats para producción: el modelo no soporta tool calling, agentes ni razonamiento multi-paso; no debe usarse como asistente generalista. La jerga evoluciona rápidamente y el modelo puede quedar desactualizado frente a expresiones nuevas.

## Enlaces

- Hugging Face: https://huggingface.co/Sankar-2910/genz-translator
- Dataset de entrenamiento: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Demo en vídeo (alojada en el repositorio del modelo): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
- Paper de referencia de la arquitectura Llama (arXiv:2302.13971): https://arxiv.org/abs/2302.13971
