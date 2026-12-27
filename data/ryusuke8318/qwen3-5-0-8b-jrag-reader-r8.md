# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r8

## Resumen

Qwen3.5-0.8B-JRAG-Reader-r8 es un ajuste fino de tipo LoRA (con pesos fusionados) del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario ryusuke8318. Se ha entrenado específicamente como "lector" (reader) para tareas de generación aumentada por recuperación (RAG) sobre Wikipedia en japonés, con especial énfasis en preguntas de dos pasos encadenadas: la respuesta del primer paso determina el artículo que hay que consultar en el segundo.

El modelo recibe un prompt con el mismo formato `answer_prompt` empleado en el cuaderno de envío original y devuelve un JSON con las claves `answer` y `chunk_id`. Está pensado para un pipeline de evaluación competitivo en el que se miden respuestas y fragmentos de origen. Su relevancia radica en que demuestra cómo un modelo de 0,87 mm de parámetros puede especializarse en lectura sobre contexto recuperado sin necesidad de un LLM generador de datos sintéticos: las preguntas de dos pasos se construyeron de forma determinista a partir de conjuntos públicos en japonés.

El ajuste consiste en LoRA a 2 épocas en bf16, con los pesos ya fusionados en el repositorio safetensors. El modelo solo declara japonés como idioma y hereda la licencia Apache 2.0 del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, con entrenamiento LoRA y pesos fusionados) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (la model card no declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales: tamaño del repositorio 1,8 GB; descargas 240; creado el 2026-11-19; actualizado el 2026-12-27; pipeline `text-generation`; categoría `conversational`.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B como base y se ha sometido a un ajuste LoRA de dos épocas en bf16. Los pesos LoRA se han fusionado en el modelo final, por lo que el repositorio contiene un único conjunto de pesos safetensors con 873.438.784 parámetros, sin adaptadores separados.

El conjunto de entrenamiento reutiliza las muestras de un paso y de dos pasos de la ronda anterior (r6) y añade ejemplos de preguntas de dos pasos encadenadas. Esas cadenas se construyeron de forma puramente reglada, sin LLM generador: se tomaron las preguntas de los conjuntos `auto-wiki-qa`, JSQuAD y JaQuAD (partición train) y se emparejaron por nombre de artículo, de modo que la respuesta del primer paso coincide con el título del artículo que hay que consultar en el segundo. El contexto de cada ejemplo incluye los fragmentos que sustentan el primer y el segundo paso, más fragmentos de artículos distintos recuperados con embeddings Ruri, introducidos como documentos distractores. El conjunto de evaluación propio y los artículos usados como preguntas de comprobación quedaron excluidos del entrenamiento.

La heurística de conversión de pregunta-respuesta a formato de entrenamiento es mecánica, sin corrección manual de contenido: los datos fuente se filtraron y reformatearon según las fuentes citadas (JSQuAD, JEMHopQA, JaQuAD, auto-wiki-qa y la colección de fragmentos de Wikipedia en japonés, todas CC BY-SA en versiones 3.0 o 4.0).

## Capacidades

- Generación de texto en japonés con salida estructurada en JSON (`{"answer", "chunk_id"}`).
- Lectura extractiva sobre contexto recuperado: localiza el fragmento (`chunk_id`) y la respuesta dentro de él.
- Resolución de preguntas de dos pasos encadenadas, en las que la primera respuesta identifica el artículo de la segunda consulta.
- Robustez ante documentos distractores, gracias a los fragmentos recuperados con embeddings Ruri sobrescritos en el conjunto de entrenamiento.
- Conversación multi-turno básica, según declara la etiqueta `conversational` del repositorio.
- No se han documentado capacidades de tool calling, uso de agentes, razonamiento multi-paso autónomo, visión ni audio.
- No se declara funcionalidad de etiquetas think.

## Casos de uso

- Evaluación de sistemas RAG en japonés: el modelo está calibrado para responder en el formato `answer_prompt` del concurso de origen, de modo que puede integrarse en cuadernos de evaluación para comparar estrategias de recuperación midiendo `answer` y `chunk_id`.
- Resolución de preguntas encadenadas sobre Wikipedia: útil cuando la respuesta a una primera pregunta define qué artículo consultar después; el modelo se entrenó con ejemplos en los que el artículo del segundo paso se identifica mediante el nombre de artículo del primero.
- Recuperación selectiva de fragmentos: devolver el `chunk_id` permite auditar de qué pasaje proviene cada respuesta y detectar recuperaciones incorrectas en un pipeline de control de calidad.
- Lectura sobre contexto con distractores: en ventanas en las que se han incluido pasajes de artículos vecinos recuperados semánticamente, el modelo fue entrenado para elegir entre el fragmento correcto y los confusiones.
- Benchmark interno de modelos lectores: como referencia de base (873 M de parámetros) para medir cuánto mejora un lector mayor sobre el mismo prompt y el mismo corpus.
- Prototipo en entorno consumer: con pesos de 1,8 GB en bf16, cabe y `text-generation` permite desplegarlo localmente en una GPU de gama media para iterar sobre el formato de prompt y los fragmentos recuperados.
- Clasificación y anotación de conjuntos de preguntas de dos pasos: la salida JSON con el fragmento fuente facilita construir anotaciones trazables en japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 873,4 M de parámetros en bf16 ocupan unos 1,8 GB de pesos; con el *KV cache* y el contexto de entrada más largo, el consumo típico en inferencia es de 3 a 5 GB según la longitud del contexto.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; por gama, RTX 3060/4060/4070/4090 y A100 o H100 si se necesitan lotes grandes. No es necesario hardware de centro de datos.
- Cabe en GPU de consumo: sí, en las gamas mencionadas de NVIDIA y también en GPUs de portátil con 8 GB o más. Es habitu al despliegue en CPU con cuantización, aunque no se documentan nombres de cuantizaciones.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y el stack de Hugging Face Transformers (`text-generation`), todos compatibles al existir pesos safetensors; se requieren cuantizaciones fuera de las distribuidas por el autor para usar formatos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-r8 | 873,4 M | no disponible | japonés | Apache 2.0 | Hugging Face (240 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B (según nombre y base declarada) | no disponible | multilingüe (no concretado) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-* ajustes RAG en japonés | no disponible | no disponible | japonés | no disponible | no disponible |

La model card no presenta comparaciones con otros lectores o ajustes comparables; la única referencia declarada es el modelo base Qwen/qwen3.5-0.8B y la serie anterior (r6) del mismo autor, de la que no hay métricas publicadas en la información disponible.

## Limitaciones y advertencias

- El modelo está especializado en japonés (Wikipedia) y en el formato exacto `answer_prompt`; fuera de ese formato o de ese idioma su comportamiento no está garantizado.
- Alto riesgo de alucinación fuera del corpus de entrenamiento: no se declara una evaluación de atribución o fidelidad más allá de la salida de `chunk_id`.
- Sesgos: los datos fuente proceden de Wikipedia en japonés y de conjuntos filtrajeados por reglas; no se documentan advertencias de sesgo ni de filtrado.
- Longitud de contexto no disponible, lo que dificulta planificar lotes de contexto largo.
- Los datos con los que se entrenó el modelo (JSQuAD, JEMHopQA, JaQuAD, auto-wiki-qa y fragmentos) tienen licencias CC BY-SA 3.0/4.0, con obligación de atribución y *share-alike*; la licencia Apache 2.0 del modelo no elimina esas obligaciones sobre los datos de entrenamiento.
- El conjunto de evaluación y los artículos empleados como preguntas de verificación se excluyeron del entrenamiento, pero no se publican sus resultados.
- La model card está en japonés; los consumidores en español deben revisar manualmente la procedencia de los datos y los límites declarados.
- No se ofrecen enlaces de demo ni métricas de rendimiento, lo que impide validar el modelo con datos empíricos antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE (CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/)
- JEMHopQA: https://github.com/aiishii/JEMHopQA (CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/)
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD (CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/)
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa (CC BY-SA 4.0)
