# procesaur/Orao2

## Resumen

Orao2 es un modelo de lenguaje generativo de 9.409.813.744 parámetros (9,4 mil millones) desarrollado por Mihailo Škorić (usuario `procesaur` en Hugging Face) y orientado específicamente al serbio (código de idioma `sr`). Se presenta como un asistente virtual para serbio, construido sobre el modelo base Orao2-GPT y la arquitectura Qwen3.5, y ajustado mediante SFT sobre un conjunto de datos experimental. Su rasgo diferencial más destacado es la ampliación del vocabulario del tokenizador con 50.000 tokens nuevos para el serbio, lo que según el autor acelera un 30 % el entrenamiento y la inferencia y mejora el alineamiento con el idioma.

El modelo se distribuye bajo licencia CC BY-SA 4.0, en formato safetensors y con soporte para la librería transformers. El repositorio ocupa 18,8 GB y acumula 1.870 descargas en el momento de la consulta. Está etiquetado para tareas de generación de texto, control de calidad (QA), resumen, traducción y razonamiento, e incluye un modo de pensamiento (thinking) configurable mediante los parámetros de la plantilla de chat.

La relevancia de Orao2 reside en su especialización lingüística: frente a modelos multilingües genéricos, incorpora un tokenizador propio (SRNA) con soporte de transliteración automática entre cirílico y latino, tratando ambos alfabetos en el mismo espacio vectorial. Esto lo hace interesante para desarrolladores que necesiten procesamiento de lengua serbia con fidelidad ortográfica y cultural. No obstante, la información pública disponible es limitada: no hay datos de benchmarks, de composición detallada del dataset ni de la longitud de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (según model card) |
| Parámetros totales | 9.409.813.744 (9,4 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo contiene safetensors sin cuantizar; no se listan variantes GGUF) |
| Idiomas soportados | serbio (`sr`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |
| Librería | transformers |
| Modelo base | procesaur/Orao2-GPT |
| Tamaño del repositorio | 18,8 GB |
| Pipeline | text-generation |
| Tokenizador | SRNA, con vocabulario ampliado en 50.000 tokens y transliteración cirílico/latino |
| Datasets de entrenamiento | HuggingFaceH4/ultrachat_200k, OpenDataArena/ODA-Mixture-100k, te-sla/sft |

## Arquitectura y entrenamiento

Orao2 se basa en la arquitectura Qwen3.5, un transformer decoder-only, y parte del modelo Orao2-GPT como base sobre la que se aplica un ajuste supervisado (SFT). La model card indica que el entrenamiento se realizó sobre un conjunto SFT experimental que combina tres datasets: `HuggingFaceH4/ultrachat_200k` (conversación), `OpenDataArena/ODA-Mixture-100k` (mezcla diversa) y `te-sla/sft` (datos SFT específicos). No se especifica el número total de tokens de entrenamiento, la composición exacta de la mezcla ni si hubo fases de RLHF o DPO.

La innovación técnica más relevante es el tokenizador SRNA, que amplía el vocabulario en 50.000 tokens para el serbio y soporta transliteración automática entre cirílico y latino. Según el autor, esto permite un 30 % más de velocidad tanto en entrenamiento como en inferencia y una mejor alineación con el idioma. Además, el modelo incorpora un modo de pensamiento (thinking) que puede activarse o desactivarse mediante el parámetro `enable_thinking` de la plantilla de chat, y la model card muestra ejemplos de generación de código, respuesta a preguntas y generación de imágenes vectoriales SVG. No se detallan otras innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en serbio, tanto en cirílico como en latino, con transliteración automática entre ambos alfabetos.
- Respuesta a preguntas (QA) sobre conocimiento general y cultural serbio (el ejemplo de la model card responde a la fecha de la slava de San Nicolás).
- Resumen y análisis de textos, según las etiquetas de la model card.
- Traducción, según las etiquetas del modelo.
- Razonamiento con modo de pensamiento activable (etiquetas think) y desactivable para respuestas directas.
- Generación de código en Python, con explicación de la solución y casos de uso.
- Generación de imágenes vectoriales en formato SVG a partir de descripciones en serbio.
- OCR de texto impreso en cirílico (la model card muestra un ejemplo de extracción de texto de una imagen).
- Soporte de conversación multi-turno mediante plantilla de chat con roles system/user/assistant.
- No se documenta soporte explícito de tool calling ni de function calling.
- No se documenta soporte de agentes multi-paso ni de visión más allá del OCR mostrado.

## Casos de uso

- Atención al cliente en serbio: el modelo puede gestionar conversaciones multi-turno en cirílico o latino gracias a su tokenizador especializado, lo que resulta adecuado para empresas que operan en Serbia y necesitan respuestas coherentes con la tradición cultural local.
- Procesamiento de documentos oficiales: con capacidades de OCR y transliteración, puede extraer texto de imágenes o DOCX, convertirlo entre alfabetos y resumirlo, integrándose en flujos de digitalización de archivos.
- Generación de código para pipelines internos: la model card demuestra la escritura de funciones Python (lectura de DOCX, transliteración y guardado en TXT), útil para automatizar tareas de preprocesamiento lingüístico.
- Educación y divulgación cultural: respuesta a preguntas sobre festividades, historia o tradiciones serbias, con un system prompt que orienta el tono cultural.
- Creación de contenido gráfico vectorial: generación de SVG a partir de descripciones en serbio, útil para prototipos de ilustraciones o carteles con texto en cirílico y latino.
- Traducción y adaptación de textos entre alfabetos: conversión fiable de cirílico a latino y viceversa en corpus serbios, aprovechando el espacio vectorial unificado del tokenizador.
- Resumen automático de noticias o informes en serbio: etiquetado explícitamente para summarization, adecuado para boletines o sistemas de alertas.
- Asistente de razonamiento paso a paso: con el modo thinking activado, puede descomponer problemas complejos antes de responder, útil en tareas analíticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 18,8 GB solo para los pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para comodidad.
- En cuantización de 8 bits: en torno a 9-10 GB de VRAM; en 4 bits: en torno a 5-6 GB, aunque no se listan variantes GGUF oficiales en el repositorio.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) para fp16 ajustado o 8 bits; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización 8 bits o 4 bits; en fp16 completo requiere al menos 24 GB y puede quedar justo.
- Opciones de despliegue: transformers (según la model card, con `trust_remote_code=True`), y potencialmente vLLM o TGI si se generan pesos compatibles; llama.cpp/Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput estimados: no disponibles; el autor afirma una mejora del 30 % en inferencia gracias al tokenizador ampliado, pero sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orao2 | 9,4 mil millones | no disponible | serbio | CC BY-SA 4.0 | Hugging Face |
| Qwen3.5 (referencia arquitectónica) | no disponible en la información | no disponible | multilingüe | no disponible en la información | no disponible en la información |
| Modelos multilingües genéricos de ~9B | ~7-9 mil millones | variable | multilingüe | variable | amplia |

No se dispone de datos de benchmarks ni de modelos comparables directos en la información proporcionada; la comparación con Qwen3.5 es solo arquitectónica y no se aportan cifras de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con datasets mayoritariamente en inglés y mezclas genéricas, puede heredar sesgos de esos corpus y presentar un alineamiento cultural limitado fuera del serbio.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad; como todo modelo generativo, puede inventar datos, especialmente en preguntas factuales o culturales.
- Limitaciones de contexto: la longitud de contexto no está publicada, lo que impide planificar su uso en tareas de contexto largo.
- Limitaciones de idioma: el modelo está etiquetado solo para serbio; su rendimiento en otros idiomas no está garantizado ni documentado.
- Restricciones de licencia: CC BY-SA 4.0 permite uso comercial pero exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Caveat de producción: el entrenamiento se realizó sobre un conjunto SFT experimental, sin datos de RLHF/DPO ni benchmarks publicados; se recomienda validación exhaustiva antes de desplegar en entornos críticos.
- El repositorio no incluye variantes cuantizadas oficiales, lo que obliga a convertir los pesos para despliegues ligeros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/procesaur/Orao2
- Perfil del autor: https://huggingface.co/procesaur
- Tokenizador SRNA: https://huggingface.co/procesaur/Srna_tokenizer
- Recursos de cómputo (TESLA, RGF): https://tesla.rgf.bg.ac.rs
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset OpenDataArena/ODA-Mixture-100k: https://huggingface.co/datasets/OpenDataArena/ODA-Mixture-100k
- Dataset te-sla/sft: https://huggingface.co/datasets/te-sla/sft
