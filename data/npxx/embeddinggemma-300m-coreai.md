# npxx/embeddinggemma-300m-coreai

## Resumen

EmbeddingGemma 300M for Core AI es una conversión no oficial del modelo de embeddings de texto EmbeddingGemma 300M de Google al formato Core AI (`.aimodel`) de Apple, pensado para ejecutarse en dispositivos iOS 27 o posteriores. El autor, npxx, parte de la exportación ONNX de onnx-community y de los pesos cuantizados en q4 para generar un artefacto listo para inferencia local en el ecosistema Core AI de Apple.

El modelo resuelve la tarea de extracción de características (*feature-extraction*): transforma texto de hasta 512 tokens en un vector de 768 dimensiones (float32), utilizable para búsqueda semántica, recuperación aumentada (RAG), clustering o detección de duplicados. Su relevancia radica en que permite ejecutar embeddings completamente en el dispositivo, sin depender de servicios en la nube, con un tamaño de repositorio de 0,2 GB y pesos int4 con bloques de 32 y cómputo en fp16.

Se trata de una conversión no afiliada ni respaldada por Google, distribuida bajo los términos de uso de Gemma. La información disponible sobre arquitectura interna, datos de entrenamiento o benchmarks del modelo base no está incluida en la model card de esta conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings de texto; conversión desde ONNX de google/embeddinggemma-300m) |
| Parámetros totales | no disponible (la denominación del modelo indica 300M) |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | 512 tokens (L de 1 a 512 en `input_ids`) |
| Tipos de cuantización | int4 con block size 32 y cómputo fp16 (pesos convertidos desde q4) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (gemma.ai/resources/terms) |
| Formato de pesos | Core AI (`.aimodel`, directorio `coreai/emb.aimodel/`) y tokenizador SentencePiece (`tokenizer.model`) |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo original ni los datos de entrenamiento. Lo que sí se detalla es el proceso de conversión: se parte de los pesos q4 de `onnx-community/embeddinggemma-300m-ONNX` (exportación ONNX de `google/embeddinggemma-300m`) y se transforman al formato Core AI con pesos int4 en bloques de 32 y cómputo en fp16. El tokenizador SentencePiece (`tokenizer.model`) se mantiene sin cambios respecto al original.

La interfaz de inferencia es concreta: la entrada es `input_ids` de tipo int32 con forma `[1, L]`, donde L va de 1 a 512, con id de padding 0 y máscara de atención derivada de `input_ids != 0`. La salida es `sentence_embedding` de tipo float32 con forma `[1, 768]`. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. Para los prompts de tarea recomendados, la model card remite a la ficha del modelo original de Google.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones a partir de secuencias de hasta 512 tokens.
- Extracción de características (*feature-extraction*) para búsqueda semántica y recuperación de información.
- Ejecución local en dispositivos iOS 27 o posteriores mediante el runtime Core AI.
- Soporte de prompts de tarea recomendados (la model card remite a la ficha de google/embeddinggemma-300m para su definición).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento; el pipeline declarado es exclusivamente *feature-extraction*.

## Casos de uso

- Búsqueda semántica en aplicaciones iOS: el modelo genera vectores de 768 dimensiones en el dispositivo para indexar documentos y consultar por similitud coseno, sin enviar datos a servidores externos.
- RAG local en apps móviles: se usa para embeber fragmentos de hasta 512 tokens de una base de conocimiento privada y recuperar los pasajes más relevantes antes de pasarlos a un modelo generativo.
- Detección de duplicados y deduplicación de contenidos: al comparar embeddings de notas, correos o registros, se identifican textos semánticamente equivalentes aunque difieran en la formulación.
- Clustering y organización de contenido: agrupar noticias, tickets de soporte o reseñas por temática a partir de los vectores generados, todo en el dispositivo.
- Recomendación de contenido: calcular la similitud entre la consulta o el historial del usuario y un catálogo de ítems embebidos previamente.
- Moderación y clasificación semántica ligera: combinar los embeddings con clasificadores simples (por ejemplo, regresión logística) para filtrar contenido por temática o intención.
- Búsqueda en la app sin conexión: al ejecutarse localmente con un artefacto de 0,2 GB, funciona en escenarios sin red y con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Plataforma objetivo: dispositivos con iOS 27 o posterior (runtime Core AI de Apple); no se documenta soporte para otras plataformas en esta conversión.
- Tamaño del artefacto: repositorio de 0,2 GB con pesos int4 (block size 32) y cómputo fp16.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio (0,2 GB) da una cota inferior del espacio de almacenamiento necesario.
- GPU recomendadas: no aplica; el despliegue es en hardware Apple con Core AI, no en GPU de servidor (A100, H100, RTX 4090) según la información disponible.
- Opciones de despliegue: runtime Core AI en iOS 27+; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| npxx/embeddinggemma-300m-coreai | no disponible (denominación 300M) | 512 tokens | Core AI (`.aimodel`) | Gemma Terms of Use | Hugging Face (conversión no oficial) |
| google/embeddinggemma-300m | no disponible (denominación 300M) | no disponible en esta ficha | no disponible en esta ficha | Gemma Terms of Use | Hugging Face (modelo original) |
| onnx-community/embeddinggemma-300m-ONNX | no disponible (denominación 300M) | no disponible en esta ficha | ONNX | Gemma Terms of Use | Hugging Face (exportación ONNX) |

Los tres artefactos corresponden al mismo modelo base en distintos formatos; la diferencia principal es el runtime objetivo (Core AI en iOS frente a ONNX) y el hecho de que esta conversión es no oficial.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por Google; el autor lo indica explícitamente.
- Requiere iOS 27 o posterior; no es utilizable en versiones anteriores ni en otras plataformas según la documentación disponible.
- Longitud máxima de entrada de 512 tokens; textos más largos deben fragmentarse.
- El id de padding es 0 y la máscara de atención se deriva de `input_ids != 0`; cualquier tokenización que use 0 con otro significado rompería la inferencia.
- El directorio `coreai/emb.aimodel/` debe mantenerse completo; no se puede usar un archivo aislado.
- Licencia Gemma: el uso y la redistribución están sujetos a las restricciones de la sección 3.2 de los Gemma Terms of Use, incluida la Gemma Prohibited Use Policy, y estas restricciones deben transmitirse a terceros.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/npxx/embeddinggemma-300m-coreai
- Modelo base ONNX: https://huggingface.co/onnx-community/embeddinggemma-300m-ONNX
- Modelo original: https://huggingface.co/google/embeddinggemma-300m
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
