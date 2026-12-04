# procesaur/Vrabac2

## Resumen

Vrabac2 es un modelo de lenguaje de tipo asistente conversacional desarrollado por Mihailo Škorić (usuario `procesaur` en Hugging Face) en el marco del proyecto TESLA de la Universidad de Belgrado, con financiación del Fondo para la Ciencia de Serbia y recursos de la Plataforma Nacional de IA (ai.gov.rs). Se trata de un ajuste fino (SFT) del modelo base Vrabac2-GPT, que a su vez sigue la arquitectura Qwen3.5, y está especializado en el idioma serbio, tanto en alfabeto cirílico como latino.

El modelo cuenta con aproximadamente 853 millones de parámetros (900 millones según la model card) y su principal innovación es un tokenizador ampliado con 50.000 tokens nuevos específicos para el serbio, denominado SRNA, que según el autor permite un entrenamiento e inferencia un 30% más rápidos y un mejor alineamiento con el idioma. Además, el tokenizador soporta transliteración automática, de modo que cirílico y latino se procesan en el mismo espacio vectorial.

Es relevante porque aborda un nicho poco cubierto: modelos generativos de calidad para serbio en un tamaño reducido, desplegable en hardware modesto. El autor afirma mejoras sustanciales en lectura y escritura del serbio respecto a Qwen3.5-0.8, aunque el modelo está limitado por su tamaño. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen3.5 (según model card) |
| Parametros totales | 852.985.920 (~853 M; la model card indica 900 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | serbio (sr), con soporte de cirílico y latino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Vrabac2 se construye sobre Vrabac2-GPT, un modelo base con arquitectura de transformer decoder-only inspirada en Qwen3.5. El ajuste fino se realizó mediante SFT (supervised fine-tuning) sobre un conjunto experimental que combina los datasets HuggingFaceH4/ultrachat_200k y OpenDataArena/ODA-Mixture-100k. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica más destacable es el tokenizador SRNA, que amplía el vocabulario con 50.000 tokens nuevos orientados al serbio y soporta transliteración automática entre cirílico y latino. Según el autor, esto acelera entrenamiento e inferencia en un 30% y mejora el alineamiento lingüístico. El modelo soporta un modo de razonamiento controlable mediante el parámetro `enable_thinking` en la plantilla de chat, aunque la model card no describe la implementación interna de dicho modo.

## Capacidades

- Generación de texto conversacional en serbio, con soporte para cirílico y latino en el mismo espacio vectorial.
- Razonamiento y respuesta a preguntas (QA) sobre conocimiento general y cultural serbio.
- Resumen (summarization) y análisis de textos.
- Traducción y transliteración automática entre alfabetos.
- Escritura y lectura de texto en serbio, con mejoras declaradas frente a Qwen3.5-0.8.
- Modo de razonamiento activable o desactivable mediante `enable_thinking` en la plantilla de chat.
- Soporte de conversaciones multi-turno mediante plantilla de chat (`apply_chat_template`).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Visión o audio: no disponible (pese a la etiqueta `image-text-to-text` del repo, la model card solo describe texto).

## Casos de uso

- Asistencia conversacional en serbio: el modelo puede gestionar diálogos multi-turno con un system prompt en serbio, adecuado para chatbots de atención al ciudadano en instituciones serbias.
- Respuesta a preguntas culturales y de conocimiento local: por ejemplo, fechas de festividades ortodoxas (Nikoljdan, 1 de julio según el ejemplo de la model card), gracias al alineamiento con la tradición cultural serbia.
- Resumen de documentos en serbio: útil para síntesis de noticias, actas o textos administrativos, aprovechando su capacidad de summarization.
- Traducción y transliteración cirílico-latino: el tokenizador SRNA permite normalizar textos que mezclan ambos alfabetos en un mismo corpus, útil en pipelines de preprocesamiento.
- Generación de contenido editorial en serbio: redacción de borradores, artículos o publicaciones para medios locales, con un modelo ligero desplegable en hardware modesto.
- Prototipado e investigación en PLN serbio: al ser un modelo pequeño (853 M) con licencia Apache 2.0, sirve como base para experimentos de ajuste fino o evaluación de técnicas de tokenización.
- Educación y aprendizaje de idiomas: generación de ejercicios, corrección de textos o explicaciones en serbio para estudiantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma mejoras cualitativas en lectura y escritura del serbio respecto a Qwen3.5-0.8, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,7 GB solo para pesos (853 M × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 2 y 4 GB según longitud de contexto.
- En cuantización de 8 bits: alrededor de 0,9 GB de pesos; en 4 bits, unos 0,5 GB (estimaciones teóricas, no documentadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de gama baja o en CPU.
- Cabe holgadamente en GPU consumer; incluso en iGPU o CPU con suficiente RAM.
- Opciones de despliegue: transformers (soporte oficial documentado), y previsiblemente vLLM, TGI o llama.cpp/Ollama si se generan conversiones (no documentadas). El repo incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles. El autor afirma una mejora del 30% en velocidad de inferencia gracias al tokenizador ampliado, pero sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Vrabac2 | ~853 M | no disponible | serbio | Apache 2.0 | SFT sobre Vrabac2-GPT; tokenizador SRNA |
| Qwen3.5-0.8 | ~800 M (aprox.) | no disponible | multilingüe | no disponible | Referencia citada por el autor; Vrabac2 declara mejoras en serbio |
| Vrabac2-GPT | no disponible | no disponible | serbio | no disponible | Modelo base del que deriva Vrabac2 |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Tamaño reducido (853 M): capacidad limitada de razonamiento complejo, matemáticas avanzadas y conocimiento factual extenso en comparación con modelos de mayor escala.
- Entrenado sobre un conjunto SFT experimental, lo que puede implicar cobertura limitada de dominios y estilos.
- Riesgo de alucinación inherente a modelos pequeños, especialmente en preguntas factuales fuera del dominio serbio.
- Soporte idiomático centrado en serbio; el rendimiento en otros idiomas no está documentado y probablemente sea limitado.
- Longitud de contexto no documentada; conviene verificar experimentalmente antes de usarlo en tareas de contexto largo.
- No se documentan capacidades de tool calling ni de agente, pese a las etiquetas del repo.
- La etiqueta `image-text-to-text` del repositorio no se corresponde con las capacidades descritas en la model card (solo texto); tratarla con cautela.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía alguna sobre el rendimiento en producción.
- No se han publicado benchmarks ni evaluación independiente; las afirmaciones de mejora son del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/procesaur/Vrabac2
- Modelo base: https://huggingface.co/procesaur/Vrabac2-GPT
- Tokenizador SRNA: https://huggingface.co/procesaur/Srna_tokenizer
- Perfil del autor: https://huggingface.co/procesaur
- Proyecto TESLA (recursos de cómputo): https://tesla.rgf.bg.ac.rs
- Plataforma Nacional de IA de Serbia: https://www.ai.gov.rs
- Fondo para la Ciencia de Serbia: https://fondzanauku.gov.rs/
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset ODA-Mixture-100k: https://huggingface.co/datasets/OpenDataArena/ODA-Mixture-100k
