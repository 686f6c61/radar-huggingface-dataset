# RikkaBotan/NexteraBERTv2-JaEn-tiny-jsnli

## Resumen

NexteraBERTv2-JaEn-tiny-jsnli es un modelo encoder de clasificación de pares de frases (inferencia de lenguaje natural, NLI) desarrollado por RikkaBotan, un investigador independiente japones. Se obtiene mediante fine-tuning del encoder bilingüe japonés-inglés NexteraBERTv2-JaEn-tiny sobre el conjunto de datos JSNLI, la tarea de NLI japonesa del benchmark JGLUE. El resultado es un clasificador de tres clases (implicación, contradicción y neutralidad) con 52,1 millones de parámetros.

El modelo es relevante porque ofrece una solución compacta y bilingüe para NLI en japonés, un idioma con menos recursos que el inglés, con un rendimiento de 93,03 % de accuracy y 89,53 de MCC en el conjunto de test. Su tamaño reducido (0,2 GB en el repositorio, 52 millones de parámetros) permite desplegarlo en CPU o en GPUs de consumo, y el ecosistema incluye conversión a GGUF mediante el proyecto NexteraBERTv2.cpp, lo que facilita la inferencia local.

La arquitectura subyacente, NexteraBERT v2, es un encoder tipo transformer con un componente denominado BGM2S mixer, y el modelo se distribuye con código personalizado que requiere `trust_remote_code=True` en `transformers`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NexteraBERT v2 (encoder transformer con BGM2S mixer) |
| Parámetros totales | 52.058.257 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | GGUF (disponible en repositorio separado NexteraBERTv2-JaEn-tiny-jsnli-gguf) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | CC BY-SA 4.0 (pesos); MIT (código) |
| Formato de pesos | safetensors; GGUF (repositorio separado) |

## Arquitectura y entrenamiento

El modelo se basa en el encoder NexteraBERT v2 en su variante tiny, con 52,1 millones de parámetros y un componente propietario llamado BGM2S mixer, para el que se incluye un kernel opcional de CPU (`bgm_kernels.py`). La arquitectura es de tipo encoder, adecuada para tareas de comprensión y clasificación, no para generación autoregresiva. El modelo se inicializa desde el encoder preentrenado NexteraBERTv2-JaEn-tiny y se ajusta sobre JSNLI, la tarea de inferencia de lenguaje natural del benchmark JGLUE.

El proceso de fine-tuning usó una tasa de aprendizaje de 5e-5, 2 épocas, tamaño de lote de 64, weight decay de 0,01, optimizador AdamW con β = (0,9, 0,98), schedule de decaimiento lineal con 5 % de warm-up, longitud máxima de 128 tokens y semilla 19. La selección de hiperparámetros se hizo por mejor puntuación media de validación, conservando la última época. El conjunto de entrenamiento de JSNLI contiene 533.005 ejemplos, y esta versión se entrenó una vez más sobre todos ellos, a diferencia de la tabla de JGLUE del modelo base, que reporta la media de accuracy de test de cinco modelos de validación cruzada de 5 folds (92,26).

## Capacidades

- Clasificación de pares de frases en japonés e inglés (NLI: implicación, contradicción, neutralidad).
- Clasificación de una sola frase (la model card indica que el segundo argumento del tokenizador es opcional).
- Inferencia sobre textos de hasta 128 tokens.
- Soporte de cuantización GGUF para despliegue en CPU mediante NexteraBERTv2.cpp.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Detección de contradicciones en bases de conocimiento: dado un par de frases (una afirmación y una fuente documental), el modelo clasifica si la fuente implica, contradice o es neutral respecto a la afirmación, útil para validación de hechos en pipelines de extracción de información en japonés.
- Filtrado de duplicados semánticos: en un corpus de noticias o documentos en japonés, el modelo puede clasificar pares de frases candidatas como implicación o contradicción para deduplicar o agrupar contenido relacionado antes de un proceso de indexación.
- Moderación de contenido basada en afirmaciones: comparar la afirmación de un usuario con una política o texto de referencia para detectar contradicciones con las normas del servicio, gracias a su clasificación de tres clases y su bajo coste de inferencia.
- Enrutamiento de consultas en sistemas de atención al cliente: clasificar si una consulta del usuario implica, contradice o es neutral respecto a una respuesta candidata de la base de conocimiento, ayudando a seleccionar la respuesta más adecuada en un sistema de FAQ en japonés.
- Evaluación automática de respuestas en tareas de QA: comprobar si la respuesta generada por un sistema es consistente con la respuesta de referencia mediante NLI, como métrica auxiliar en evaluación de sistemas de preguntas y respuestas en japonés.
- Clasificación de pares en investigación lingüística: analizar relaciones semánticas entre frases en corpus bilingües japonés-inglés para estudios de inferencia textual, aprovechando el soporte de ambos idiomas y su tamaño reducido para ejecución en CPU.
- Preprocesamiento en pipelines de RAG: filtrar fragmentos recuperados que contradicen la consulta o la respuesta candidata antes de pasarlos a un modelo generador, reduciendo alucinaciones en sistemas de recuperación aumentada en japonés.

## Benchmarks y rendimiento

| Split | Métrica | Puntuación |
|---|---|---:|
| test | accuracy | 93,03 |
| test | MCC | 89,53 |

Las puntuaciones están multiplicadas por 100. La model card del modelo base reporta 92,26 de accuracy media de test en JSNLI para los cinco modelos de validación cruzada de 5 folds; este repositorio contiene la misma configuración entrenada una vez más sobre todos los 533.005 ejemplos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en safetensors (52 millones de parámetros en fp32), y menos aún en las versiones GGUF cuantizadas del repositorio NexteraBERTv2-JaEn-tiny-jsnli-gguf.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 4090, RTX 3090, A100, H100 y GPUs de gama media.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna y también en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; NexteraBERTv2.cpp (conversión GGUF y cuantización basada en ggml) para CPU; el kernel opcional `bgm_kernels.py` para CPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-jsnli | 52,1 M | 128 tokens | NLI ja/en | CC BY-SA 4.0 (pesos), MIT (código) | Hugging Face, GGUF |
| NexteraBERTv2-JaEn-tiny (base) | no disponible | no disponible | encoder bilingüe ja/en | MIT | Hugging Face |
| Modelos JGLUE JSNLI (referencia) | no disponible | no disponible | NLI ja | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos NLI en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica de forma directa al ser un clasificador, pero la salida de tres clases puede ser incorrecta en pares ambiguos o fuera de dominio.
- Limitación de contexto: máximo de 128 tokens; textos más largos deben truncarse o dividirse, lo que puede degradar la precisión en pares de frases largas.
- Limitación de idioma: entrenado para japonés e inglés; el rendimiento en otros idiomas no está documentado.
- Restricción de licencia: los pesos están bajo CC BY-SA 4.0 (compartir-alike), lo que obliga a distribuir obras derivadas bajo la misma licencia; el código es MIT.
- Requiere `trust_remote_code=True` por el código personalizado incluido en el repositorio, lo que implica ejecutar código del autor.
- La model card no documenta sesgos, robustez ante dominios fuera de JSNLI ni evaluación en datos distintos del benchmark.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsnli
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny
- Versión GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jsnli-gguf
- GitHub NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- X (Twitter) del autor: https://twitter.com/peony__snow
