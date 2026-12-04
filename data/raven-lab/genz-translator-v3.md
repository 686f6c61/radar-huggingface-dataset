# Raven-Lab/genz-translator-v3

## Resumen

GenZ Translator v3 (publicado en el repositorio `Raven-Lab/genz-translator-v3`) es un modelo de lenguaje compacto de 29.653.568 parámetros desarrollado por Raven-Lab, orientado a una tarea muy concreta: traducir jerga y abreviaturas de la generación Z (expresiones como "WYD", "tbh", "omw", "ty" o "np") a inglés estándar conversacional, preservando el significado, la emoción y el contexto original. Se trata de un transformer decoder-only de estilo Llama, con 7 capas, tamaño oculto de 448, 7 cabezas de atención y una ventana de contexto de solo 384 tokens.

El modelo deriva de la familia `Sankar-2910/genz-translator` (las versiones v1 y v2 documentadas en la model card) y se ha ajustado de forma fina sobre el dataset `Sankar-2910/genz-to-english`. Su interés radica en la eficiencia: con unos 30 millones de parámetros y un repositorio de 0,1 GB, está pensado para inferencia local en dispositivos con recursos limitados, incluidos móviles, con latencias del orden de milisegundos por prompt.

No es un asistente de propósito general ni un modelo conversacional: la propia model card lo describe como un traductor especializado de un solo turno. Su relevancia actual está en el nicho de preprocesado de texto informal (redes sociales, chats, moderación de contenido) y en servir como ejemplo de modelo minúsculo ajustado para una tarea estrecha con tokenizador propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de estilo Llama |
| Parametros totales | 29.653.568 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 7 |
| Tamano oculto | 448 |
| Cabezas de atencion | 7 |
| Cabezas KV | 7 |
| Tamano intermedio | 1.792 |
| Vocabulario | 8.000 tokens |
| Tokenizador | Byte-Level BPE propio |
| Tarea declarada | traduccion de jerga de un solo turno |
| Empaquetado de embeddings | `tie_word_embeddings=False` (embeddings de entrada y cabeza de salida separados) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo Llama con 7 capas, dimensión oculta de 448, 7 cabezas de atención (con 7 cabezas KV, es decir, atención multi-cabeza convencional sin GQA), tamaño intermedio de 1.792 y un vocabulario de 8.000 tokens construido con un tokenizador Byte-Level BPE propio. Los embeddings de entrada y los pesos de la cabeza de salida no están atados (`tie_word_embeddings=False`). La ventana de contexto es de solo 384 tokens, coherente con su tarea de traducir mensajes y captions cortos.

El entrenamiento parte de la familia `Sankar-2910/genz-translator` y se ajusta de forma fina sobre el dataset `Sankar-2910/genz-to-english`. La model card documenta para la versión v2 una etapa de fine-tuning continuado con dos conjuntos de validación (general y curado, este último de 82 ejemplos): la pérdida de validación curada bajó de 1,3334 a 0,2168 y la combinada de 0,9301 a 0,3704. No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron RLHF o DPO. Tampoco se detalla si la versión v3 introduce cambios adicionales respecto a la v2 documentada.

## Capacidades

- Traducción de abreviaturas y jerga de internet al inglés estándar (por ejemplo, "WYD", "tbh", "omw", "ty", "np").
- Reescritura de mensajes informales en inglés conversacional natural, preservando significado y tono.
- Respuesta a preguntas sobre el significado de expresiones de jerga.
- Procesamiento de captions y mensajes cortos de redes sociales.
- Traducción de párrafos breves dentro del límite de 384 tokens.
- Mantenimiento de polaridad (positiva/negativa) del mensaje original.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso.
- No es multilingüe: solo inglés.
- No tiene modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Normalización de mensajes en plataformas de chat: el modelo puede reescribir mensajes de usuarios jóvenes en inglés estándar antes de pasarlos a un moderador humano o a un sistema de análisis, gracias a su bajo coste computacional y su latencia de milisegundos por prompt.
- Preprocesado para análisis de sentimiento: al traducir jerga a inglés claro, facilita que clasificadores posteriores (entrenados en texto formal) interpreten correctamente mensajes informales, manteniendo la polaridad del original.
- Moderación de contenido en redes sociales: puede detectar y normalizar abreviaturas ofensivas o ambiguas antes de aplicar reglas de moderación, con un coste de inferencia mínimo.
- Enriquecimiento de datasets de redes sociales: traducción masiva por lotes (batch) de captions y comentarios para construir corpus en inglés estándar; la model card reporta 4,7 ms por prompt con batch de 32.
- Asistencia a personas no familiarizadas con la jerga digital: un servicio ligero que explique el significado de expresiones como "tbh" o "omw" en lenguaje claro, ejecutable en un móvil con 4 GB de RAM.
- Demostración educativa de fine-tuning de modelos compactos: sirve como ejemplo reproducible de ajuste de un transformer minúsculo con tokenizador propio para una tarea estrecha, útil en cursos y talleres.
- Filtro previo en pipelines de atención al cliente: normalizar mensajes de clientes jóvenes antes de que lleguen a un agente o a un LLM mayor, reduciendo la ambigüedad de la entrada.

## Benchmarks y rendimiento

La model card documenta resultados de la versión v2 (no se aportan métricas específicas de la v3 en la información disponible).

Benchmark artesanal (pass rate por categoría, v1 frente a v2):

| Categoria | Ejemplos | v1 | v2 |
|---|---:|---:|---:|
| Abreviaturas | 39 | 82% | 100% |
| Abreviaturas contextuales | 16 | 88% | 94% |
| Preguntas de significado | 11 | 27% | 100% |
| Overflow | 1 | 100% | 100% |
| Parrafos | 5 | 100% | 100% |
| Passthrough | 8 | 75% | 75% |
| Polaridad | 10 | 90% | 90% |
| Preservacion de significado | 7 | 57% | 71% |
| Robustez | 37 | 86% | 92% |
| Jerga | 34 | 91% | 88% |
| **Total categorias puntuadas** | — | **80,2%** | **92,4%** |

Benchmark sobre dataset held-out:

| Metrica | v1 | v2 |
|---|---:|---:|
| Exact match | 15,2% | 14,5% |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100% | 100% |
| Jerga residual en la salida | 0,0% | 0,1% |
| Salidas en estilo definicion | 0,1% | 0,0% |
| Latencia, batch de 32 | 4,1 ms/prompt | 4,7 ms/prompt |

La propia model card advierte que el benchmark artesanal mide reglas de evaluación por categoría y no constituye una precisión universal de traducción, y que el exact match es estricto (una traducción válida con redacción distinta cuenta como fallo). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (29,65 M de parámetros en fp32 ocupan aproximadamente 119 MB de pesos, más overhead de activaciones y tokenizador); en fp16, unos 60 MB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo está pensado para CPU y dispositivos móviles. Una RTX 4090 o A100 está sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una GPU integrada; también en móviles con 4 GB de RAM, según la demo de la model card.
- Opciones de despliegue: Transformers (PyTorch), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama o vLLM no están documentados para este modelo.
- Latencia: 4,7 ms por prompt con batch de 32 según la model card (v2); la demo móvil de la v2 reporta menos de 50 ms de latencia con 4 GB de RAM y otras aplicaciones en segundo plano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| GenZ Translator v3 (Raven-Lab) | 29,65 M | 384 | Traduccion de jerga EN | Apache 2.0 | Hugging Face |
| Sankar-2910/genz-translator (v2) | ~29,65 M | 384 | Traduccion de jerga EN | Apache 2.0 | Hugging Face |
| Modelos de traduccion genericos (p. ej. opus-mt) | 70-300 M | 512-1024 | Traduccion general | Varía (MIT, CC-BY) | Hugging Face |
| LLM de proposito general de 1-3 B | 1.000-3.000 M | 2.048-8.192 | Conversacion general | Varía | Hugging Face |

La comparativa con modelos de traducción genéricos es orientativa: no se dispone de benchmarks comunes en la información proporcionada. La ventaja del GenZ Translator es su tamano (dos ordenes de magnitud menor que un LLM de 3 B) y su especializacion en jerga; su desventaja es la ventana de contexto de 384 tokens y la ausencia de capacidades generales.

## Limitaciones y advertencias

- Solo soporta inglés; no traduce entre idiomas ni maneja texto mixto de forma fiable.
- Ventana de contexto de 384 tokens: no apta para conversaciones largas ni documentos extensos.
- No es un asistente de propósito general: no hace razonamiento, código, matemáticas ni recuperación de conocimiento.
- Limitaciones documentadas: ortografías inusuales, caracteres repetidos, texto mezclado con otros idiomas, URLs y preservación de todos los detalles de la entrada.
- Riesgo de alucinación: la model card no lo menciona explícitamente, pero al ser un modelo generativo pequeño puede producir traducciones plausibles pero incorrectas; el exact match del 14,5% en held-out sugiere alta variabilidad en la redacción.
- La jerga evoluciona rápidamente: expresiones regionales o nuevas pueden no estar cubiertas.
- El benchmark artesanal (92,4%) no equivale a precisión universal de traducción; el held-out muestra un token F1 de 0,699 y exact match de 14,5%, lo que indica que la calidad semántica es moderada.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías ni soporte.
- No se documentan sesgos específicos; al entrenarse en jerga de internet, puede reflejar sesgos presentes en ese tipo de texto.
- No hay datos publicados sobre la versión v3 en la información disponible: los benchmarks corresponden a la v2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raven-Lab/genz-translator-v3
- Modelo base documentado (v2): https://huggingface.co/Sankar-2910/genz-translator
- Dataset de entrenamiento: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Demo en video (v2): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
- Paper de referencia citado en los tags (LLaMA): https://arxiv.org/abs/2302.13971
