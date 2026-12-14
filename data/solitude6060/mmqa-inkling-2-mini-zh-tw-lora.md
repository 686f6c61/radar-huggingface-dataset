# solitude6060/mmqa-inkling-2-mini-zh-tw-lora

## Resumen

mmqa-inkling-2-mini-zh-tw-lora es un adaptador LoRA de rango 16 entrenado sobre el modelo multimodal Inkling-2-Mini (en su revisión cuantizada a 4 bits de Unsloth) para responder preguntas en chino tradicional sobre un documento de Wikipedia proporcionado, ya sea su texto, su imagen o ambos. Lo desarrolla el usuario solitude6060 y se publica bajo licencia CC-BY-SA-4.0, heredada de la licencia del conjunto de datos de entrenamiento.

El adaptador resuelve un problema acotado: el ajuste fino de un modelo multimodal para question answering anclado a documento (document-grounded QA) en chino tradicional, con énfasis en la capacidad de rechazo cuando la respuesta no está en el contexto. Según la model card, el ajuste eleva el F1 de caracteres en desarrollo de 0,51735 a 0,67997 y el F1 de rechazo de 0,63142 a 0,98759, siempre con el documento fuente dorado suministrado.

Es relevante como ejemplo de adaptación de bajo coste (una sola RTX 4090, QLoRA, 2 épocas) de un modelo multimodal a una tarea y un idioma específicos, con una metodología de selección de checkpoint por pérdida de desarrollo y una separación document-level entre entrenamiento y desarrollo. No obstante, el alcance es limitado: no hay evaluación sobre documentos recuperados por un sistema de retrieval ni puntuaciones publicadas en test oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base multimodal Inkling-2-Mini; arquitectura interna del base no disponible en la informacion proporcionada |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el base no lo especifica en la informacion) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | Presupuesto de entrada de 4.096 tokens para el contexto del documento durante el entrenamiento; longitud de contexto nativa del base no disponible |
| Tipos de cuantizacion | Base en 4-bit NormalFloat con doble cuantizacion (QLoRA); computo en BF16; el adaptador se distribuye en safetensors |
| Idiomas soportados | Chino (zh), con enfasis en chino tradicional |
| Licencia | CC-BY-SA-4.0 (el modelo base es Apache-2.0) |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 32 y dropout 0, aplicado sobre las proyecciones de lenguaje indicadas en adapter_config.json del modelo base unsloth/Inkling-2-Mini-unsloth-bnb-4bit. El entrenamiento emplea QLoRA: pesos base en 4-bit NormalFloat con doble cuantizacion, computo en BF16, carga mediante Unsloth y Transformers Trainer. Se trata de un adaptador de lenguaje sobre un modelo multimodal, por lo que conserva la capacidad de procesar imagen y texto del base.

Los datos proceden de 8.752 filas de entrenamiento del split oficial de ysh1257/multimodal-ir-zh-tw-qa, con un conjunto de desarrollo de 989 filas provenientes de 178 documentos de entrenamiento apartados mediante split a nivel de documento (semilla 42). El esquema fue de 2 épocas, 2.188 actualizaciones del optimizador, 8 ejemplos por actualización mediante acumulación de gradiente, tasa de aprendizaje máxima 1e-4, calentamiento lineal de 219 pasos, decaimiento coseno a 0 y norma máxima de gradiente 1.0. La pérdida se calcula solo sobre los tokens de respuesta y el token de fin de turno. La entrada se limita a 4.096 tokens de contexto y las imágenes se redimensionan a un máximo de 280 tokens visuales. La selección de checkpoint se hizo por pérdida de desarrollo cada 219 pasos, publicándose el mínimo (paso 1095, pérdida 0.5113). Todo el entrenamiento se ejecutó en una única NVIDIA RTX 4090.

## Capacidades

- Respuesta a preguntas en chino tradicional anclada a un documento de Wikipedia suministrado, usando su texto, su imagen o ambos.
- Rechazo explícito cuando la respuesta no figura en el documento, mediante la respuesta pautada «提供的資料沒有提到……」 y una breve explicación de la información faltante.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text), heredado del modelo base.
- Formato de entrada estructurado con título, cuerpo del documento y pregunta.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la información disponible.
- Capacidad multilingüe limitada al chino (zh) según la model card; no se declaran otros idiomas.

## Casos de uso

- Asistente de consulta sobre artículos de Wikipedia en chino tradicional: el adaptador recibe el texto del artículo y la pregunta del usuario y genera una respuesta extractiva anclada al documento, con rechazo cuando la información no está presente, lo que reduce respuestas inventadas en dominios enciclopédicos.
- Verificación de afirmaciones contra una fuente documental: dado un documento y una afirmación, el modelo puede formular la respuesta respaldada por el texto o indicar la ausencia de evidencia, útil en flujos de fact-checking interno.
- Preguntas sobre el contenido de una imagen dentro de un documento: al aceptar imagen y texto, permite responder cuestiones sobre figuras, mapas o tablas ilustrativas de un artículo cuando el texto no basta.
- Atención al cliente sobre documentación propia: con el documento de producto o la FAQ como contexto, el adaptador puede responder en chino tradicional y rechazar consultas fuera de la base documental, aunque requeriría evaluación sobre documentos recuperados, no evaluada en esta ficha.
- Generación de pares pregunta-respuesta anclados para curación de datos: el modelo puede emplearse para redactar respuestas de referencia a partir de documentos y preguntas existentes, con revisión humana posterior.
- Prototipado de sistemas RAG en chino tradicional: sirve como componente de generación en un pipeline de recuperación más generación, siempre que se valide el comportamiento con documentos recuperados, ya que las métricas publicadas asumen el documento dorado.
- Investigación sobre rechazo y calibración: el salto en F1 de rechazo (0,63142 a 0,98759) lo hace útil como caso de estudio de cómo el ajuste fino con instrucciones de abstención mejora la negativa a responder.

## Benchmarks y rendimiento

Resultados publicados en la model card, con el mismo checkpoint base y las mismas entradas, decodificación greedy y un máximo de 512 tokens nuevos, siempre con el documento fuente dorado suministrado. Conjunto de desarrollo de 989 preguntas:

| Metrica (desarrollo) | Baseline | Ajustado |
|---|---:|---:|
| F1 de caracteres | 0,51735 | 0,67997 |
| F1 de rechazo | 0,63142 | 0,98759 |

No se han publicado resultados en los splits oficiales de test ni held_out en la información disponible. Tampoco se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para este adaptador.

## Requisitos de hardware

- El adaptador en sí ocupa aproximadamente 1,6 GB en el repositorio; el consumo real lo determina el modelo base en 4 bits.
- Entrenamiento validado en una única NVIDIA RTX 4090, lo que indica que la inferencia con el base cuantizado a 4 bits cabe en GPU de consumo con suficiente VRAM; la VRAM exacta necesaria no está disponible.
- Para servir el base en 4 bits se recomienda una GPU con al menos 16-24 GB de VRAM, aunque la cifra concreta no se especifica en la información proporcionada.
- Opciones de despliegue: PEFT con Transformers (cargando el adaptador sobre el base de Unsloth), y potencialmente vLLM o TGI si soportan el base multimodal y la cuantización 4-bit; llama.cpp y Ollama no están documentados para este base en la información disponible.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros adaptadores o modelos de QA multimodal en chino tradicional, ni datos de modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Todas las métricas se obtuvieron con el documento dorado suministrado; no se evaluó el rendimiento sobre documentos recuperados por un sistema de retrieval, lo que limita su validez en pipelines RAG reales.
- Un solo seed de entrenamiento y sin intervalos de confianza publicados.
- Las preguntas y respuestas de referencia fueron generadas y filtradas por modelos de lenguaje sobre documentos de Wikipedia; las puntuaciones miden la concordancia con esas referencias, no con anotación humana independiente.
- Las puntuaciones de test oficial y held_out están pendientes de publicación.
- El adaptador está orientado al chino (zh) y específicamente al chino tradicional; no se declara soporte de otros idiomas.
- Licencia CC-BY-SA-4.0: impone obligaciones de atribución y de compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial; debe revisarse antes de integrarlo en productos propietarios. El texto e imágenes de Wikipedia del conjunto de datos tienen sus propios términos de atribución.
- Riesgo de alucinación no cuantificado fuera del conjunto de desarrollo; el alto F1 de rechazo en desarrollo no garantiza el mismo comportamiento con documentos recuperados o dominios distintos.
- Sesgos conocidos no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/solitude6060/mmqa-inkling-2-mini-zh-tw-lora
- Modelo base: https://huggingface.co/unsloth/Inkling-2-Mini-unsloth-bnb-4bit/tree/22035f8bf3fd71a588d78591f8b3ec45c0994524
- Conjunto de datos: https://huggingface.co/datasets/ysh1257/multimodal-ir-zh-tw-qa/tree/37dc3a69f2daab2f2b2fecebf5a9f97080f7ba5a
