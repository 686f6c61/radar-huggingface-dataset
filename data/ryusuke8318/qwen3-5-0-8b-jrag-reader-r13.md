# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r13

## Resumen

Qwen3.5-0.8B-JRAG-Reader-r13 es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario ryusuke8318. Se trata de un modelo especializado en tareas de generación aumentada por recuperación (RAG) sobre Wikipedia en japonés, diseñado específicamente como "lector" dentro de un pipeline RAG: recibe una pregunta junto con los fragmentos de contexto recuperados y devuelve una respuesta estructurada en JSON con los campos `answer` y `chunk_id`.

El modelo resuelve un problema muy concreto: dada una pregunta en japonés y un conjunto de pasajes candidatos extraídos de Wikipedia, debe localizar el fragmento correcto y extraer la respuesta. Fue creado para el concurso final del curso "LLM講座2 2026", en el que un modelo Qwen3.5-0.8B debe responder preguntas consultando Wikipedia japonesa. Su relevancia radica en que demuestra cómo un modelo pequeño (873 millones de parámetros) puede especializarse eficazmente en una tarea de lectura comprensiva y selección de evidencia mediante un ajuste LoRA ligero.

El ajuste se realizó con LoRA de rango 32, tasa de aprendizaje 0.0002 y una época de entrenamiento sobre el modelo base Qwen3.5-0.8B. El repositorio ocupa 1,8 GB y los pesos se distribuyen en formato safetensors. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles especificos no disponibles) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | japones (entrenado sobre Wikipedia en japones); lista oficial de idiomas no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA (rank 32, learning rate 0.0002, una época) sobre Qwen/Qwen3.5-0.8B, un transformer de 873 millones de parámetros. No se documentan cambios arquitectónicos respecto al modelo base; el ajuste se limita a los adaptadores LoRA fusionados en los pesos publicados. La modalidad declarada en los tags incluye image-text-to-text y text-generation, heredada del modelo base, aunque la tarea para la que se ajusta es puramente textual.

Los datos de entrenamiento provienen de JSQuAD (split train, JGLUE, CC BY-SA 4.0), JEMHopQA (split train, CC BY-SA 4.0), JaQuAD (split train, CC BY-SA 3.0) y cl-nagoya/auto-wiki-qa (CC BY-SA 4.0), junto con el conjunto de chunks distribuido en el concurso (derivado de Wikipedia japonesa, CC BY-SA 4.0). Se añadieron ejemplos sintéticos de una y dos etapas construidos por reglas: en el 70 % de los casos se inserta el chunk correcto, en la mitad se reordena el orden de los documentos y se eliminan paréntesis de fechas en formato de era japonesa. Las preguntas de dos etapas se sintetizan concatenando preguntas existentes mediante el título del artículo, sin generación por LLM ni corrección manual. No se usaron las preguntas ni los chunks de evaluación propios ni el fichero de preguntas del concurso. No se documenta RLHF ni DPO.

## Capacidades

- Lectura comprensiva y extracción de respuestas sobre pasajes de Wikipedia en japonés.
- Selección de evidencia: devuelve el identificador del chunk (`chunk_id`) que contiene la respuesta, además del texto de la respuesta.
- Salida estructurada en JSON con los campos `answer` y `chunk_id`.
- Manejo de preguntas de una y dos etapas (preguntas compuestas que requieren encadenar información de varios artículos).
- Robustez ante reordenación de documentos de contexto y variaciones en el formato de fechas (eras japonesas).
- Generación de texto conversacional (capacidad heredada del modelo base).
- Soporte de tool calling, agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el entrenamiento se centra en japonés.

## Casos de uso

- Pipeline RAG sobre Wikipedia japonesa: el modelo recibe la pregunta del usuario y los chunks recuperados por un retriever y devuelve la respuesta junto con el chunk de origen, lo que permite citar la fuente y auditar la respuesta.
- Preguntas de dos saltos (multi-hop): entrenado específicamente con preguntas compuestas que requieren combinar información de varios artículos, es adecuado para consultas del tipo "¿qué cargo ocupaba la persona que dirigió la institución fundada en el año X?".
- Sistemas de question answering con trazabilidad: al devolver `chunk_id`, facilita la verificación de la evidencia y la construcción de interfaces que muestran la fuente al usuario final.
- Evaluación de retrievers: al estar entrenado para seleccionar el chunk correcto entre candidatos reordenados, puede usarse como juez de la calidad del ranking producido por un sistema de búsqueda.
- Asistente de consulta documental interna: con el mismo formato de prompt (`answer_prompt`), puede adaptarse a corpus documentales en japonés que sigan una estructura de chunks similar.
- Prototipado de bajo coste: sus 873 millones de parámetros permiten desplegarlo en hardware modesto para experimentar con pipelines RAG antes de escalar a modelos mayores.
- Extracción de respuestas en entornos educativos o de investigación: útil para construir conjuntos de datos de QA verificados a partir de Wikipedia japonesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,8 GB solo para los pesos, más overhead de activaciones y KV cache; en la práctica, entre 3 y 4 GB para contextos moderados.
- En cuantización de 8 bits: alrededor de 1 GB de pesos; en 4 bits, alrededor de 0,5 GB (estimaciones a partir del número de parámetros; el autor no publica cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, incluidas GPUs de gama media y placas integradas con suficiente memoria unificada.
- Opciones de despliegue: transformers (librería declarada), vLLM, llama.cpp u Ollama si se generan cuantizaciones GGUF a partir de los pesos safetensors; TGI también es compatible con el formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-r13 | 873 M | no disponible | Lector RAG en japones | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 873 M | no disponible | Generacion de texto general | Apache-2.0 | Hugging Face |
| Modelos QA japoneses especializados (p. ej. ajustes sobre JSQuAD/JaQuAD) | variable | variable | QA extractivo en japones | variable | no disponible |

La comparación con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia documentado es el modelo base Qwen3.5-0.8B, del que este ajuste hereda arquitectura y licencia pero al que supera en la tarea específica de lectura RAG en japonés según el diseño del entrenamiento (sin cifras publicadas).

## Limitaciones y advertencias

- El modelo está especializado en japonés y en el formato exacto de `answer_prompt` del concurso; fuera de ese formato o idioma su rendimiento puede degradarse notablemente.
- Riesgo de alucinación: aunque devuelve un `chunk_id`, no hay garantía de que la respuesta esté respaldada por el chunk citado; conviene validar la evidencia en producción.
- Los datos de entrenamiento incluyen conjuntos con licencia CC BY-SA (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa), lo que puede imponer obligaciones de atribución y compartir-igual sobre obras derivadas, pese a que los pesos se distribuyen como Apache-2.0.
- No se documentan sesgos específicos, pero al entrenarse sobre Wikipedia japonesa hereda los sesgos de cobertura y redacción de esa fuente.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin verificación empírica.
- El autor advierte que no se usaron las preguntas de evaluación propias ni el fichero de preguntas del concurso en el entrenamiento, pero no se aportan métricas que permitan verificar la ausencia de contaminación.
- Modelo con 0 likes y 145 descargas en el momento de la consulta: ecosistema limitado, sin validación comunitaria ni mantenimiento garantizado.
- Uso comercial permitido por la licencia Apache-2.0, sujeta a las condiciones de las licencias CC BY-SA de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r13
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
