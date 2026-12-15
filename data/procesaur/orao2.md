# procesaur/Orao2

## Resumen

Orao2 es un modelo de lenguaje de 9.409.813.744 parámetros (aproximadamente 9,4 mil millones) desarrollado por Mihailo Škorić (usuario `procesaur` en Hugging Face), orientado específicamente al idioma serbio. Se presenta como un asistente virtual de IA para serbio, con pipeline `text-generation` y soporte para conversación, razonamiento, resumen, traducción y respuesta a preguntas. Está construido sobre el modelo base `procesaur/Orao2-GPT` y emplea la arquitectura Qwen3.5, según indica la model card.

Su principal rasgo diferencial es la ampliación del vocabulario del tokenizador con 50.000 tokens nuevos para serbio, lo que según el autor permite un entrenamiento e inferencia un 30 % más rápidos y un mejor alineamiento con el idioma. Además, integra el tokenizador SRNA, con soporte para transliteración automática entre cirílico y latino, de modo que ambas escrituras se procesan en el mismo espacio vectorial.

El modelo fue afinado mediante SFT sobre un conjunto experimental y se distribuye bajo licencia CC-BY-SA-4.0 en formato safetensors, con un tamaño de repositorio de 18,8 GB. En el momento de la consulta acumula 1.989 descargas y 1 like en el Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, según la model card) |
| Parámetros totales | 9.409.813.744 (aprox. 9,4 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | serbio (`sr`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |
| Librería | transformers |
| Modelo base | procesaur/Orao2-GPT |
| Tamaño del repositorio | 18,8 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Orao2 se basa en la arquitectura Qwen3.5 y parte del modelo `procesaur/Orao2-GPT`, sobre el que se realiza un ajuste supervisado (SFT). La model card indica que el entrenamiento se llevó a cabo sobre un conjunto SFT experimental, y los metadatos del Hub listan tres datasets: `HuggingFaceH4/ultrachat_200k`, `OpenDataArena/ODA-Mixture-100k` y `te-sla/sft`. No se especifica el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica más destacada es la ampliación del vocabulario del tokenizador con 50.000 tokens adicionales para serbio, lo que el autor cifra en una mejora del 30 % en velocidad de entrenamiento e inferencia. El tokenizador SRNA añade soporte de transliteración automática, permitiendo que el cirílico y el latino se representen en un espacio vectorial unificado. La model card menciona además un modo de razonamiento (etiquetas think) activable mediante el parámetro `enable_thinking` en la plantilla de chat.

## Capacidades

- Generación de texto conversacional en serbio, con soporte de plantilla de chat y roles system/user.
- Razonamiento con modo thinking activable (`enable_thinking=True`), con etiquetas think en la salida.
- Respuesta a preguntas (QA) sobre conocimiento general y cultural serbio.
- Resumen y análisis de textos.
- Traducción y transliteración automática entre cirílico y latino.
- Generación de código, con ejemplo documentado de una función Python para leer DOCX, transliterar y guardar TXT.
- Generación de imágenes vectoriales en formato SVG a partir de descripciones en serbio.
- Capacidad de OCR documentada mediante ejemplo (extracción de texto de una imagen).
- Procesamiento de entrada image-text-to-text según los tags del Hub, aunque la model card no detalla el pipeline de visión.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking y los ejemplos de análisis paso a paso sugieren cierta capacidad.

## Casos de uso

- Atención al cliente en serbio: el modelo gestiona conversaciones multi-turno mediante plantilla de chat con roles system y user, respondiendo en cirílico o latino según se solicite. Es adecuado por su entrenamiento específico en serbio y su tokenizador ampliado.
- Generación de código en producción: la model card documenta la generación de funciones Python completas (lectura de DOCX, transliteración, escritura de TXT) con explicación paso a paso, lo que permite integrarlo en asistentes de desarrollo para equipos serbios.
- Transliteración y normalización de textos: el tokenizador SRNA permite convertir cirílico a latino y viceversa, útil en pipelines de digitalización de documentos y corpus serbios.
- OCR de documentos históricos: la model card incluye un ejemplo de extracción de texto de una imagen con texto serbio antiguo, aplicable a digitalización de archivos y bibliotecas.
- Generación de gráficos SVG: el modelo produce SVG válidos a partir de descripciones en serbio, útil para prototipado rápido de infografías y materiales didácticos.
- Resumen y análisis de documentos: con capacidades de summarization y QA, puede emplearse para resumir informes, artículos o transcripciones en serbio.
- Asistente educativo cultural: el ejemplo de la model card sobre la fecha de San Nicolás (Никољдан) muestra su uso para responder preguntas de conocimiento cultural serbio con contexto de tradición local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 9,4 mil millones de parámetros, en FP16 se estiman aproximadamente 18,8 GB de pesos (coherente con el tamaño del repositorio); en cuantización de 8 bits rondaría los 9-10 GB y en 4 bits los 5-6 GB, aunque estos valores son estimaciones y no datos publicados.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar viabilidad en A100, H100 y GPUs consumer de gama alta (RTX 4090 de 24 GB en FP16, o GPUs de 8-12 GB con cuantización), pero el autor no lo especifica.
- Opciones de despliegue: la model card documenta únicamente el uso con `transformers` (`AutoTokenizer` y `AutoModelForCausalLM` con `device_map="auto"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor afirma una mejora del 30 % en velocidad de entrenamiento e inferencia gracias al vocabulario ampliado, pero sin cifras absolutas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo comparte arquitectura Qwen3.5 con la familia Qwen, pero no se han publicado métricas que permitan una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Idioma principal |
|---|---|---|---|---|
| Orao2 | 9,4 mil millones | no disponible | CC-BY-SA-4.0 | serbio |
| Qwen3.5 (familia base) | no disponible | no disponible | no disponible | multilingüe |
| Orao2-GPT (modelo base) | no disponible | no disponible | no disponible | serbio |

## Limitaciones y advertencias

- Entrenado sobre un conjunto SFT experimental, según la model card, lo que implica que su calidad puede no estar consolidada para producción.
- Idioma limitado al serbio (`sr`); no se garantiza un rendimiento adecuado en otros idiomas.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad ni de tasas de alucinación.
- Sesgos conocidos: no disponible.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obliga a compartir derivados bajo la misma licencia (copyleft). Es importante revisar las implicaciones para productos propietarios.
- Longitud de contexto no documentada: limita la planificación de casos de uso con documentos largos.
- El modo thinking requiere gestionar las etiquetas think en la salida; la model card muestra cómo filtrarlas con `split`.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su soporte en producción.
- La capacidad image-text-to-text aparece en los tags del Hub, pero la model card no detalla el pipeline de visión ni sus límites.

## Enlaces

- Hugging Face: https://huggingface.co/procesaur/Orao2
- Tokenizador SRNA: https://huggingface.co/procesaur/Srna_tokenizer
- Perfil del autor: https://huggingface.co/procesaur
- Recursos de cómputo (TESLA, RGF): https://tesla.rgf.bg.ac.rs
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset ODA-Mixture-100k: https://huggingface.co/datasets/OpenDataArena/ODA-Mixture-100k
- Dataset te-sla/sft: https://huggingface.co/datasets/te-sla/sft
