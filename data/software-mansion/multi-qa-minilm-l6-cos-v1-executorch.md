# software-mansion/multi-qa-MiniLM-L6-cos-v1-ExecuTorch

## Resumen

`software-mansion/multi-qa-MiniLM-L6-cos-v1-ExecuTorch` es la exportación a formato ExecuTorch (`.pte`) del modelo de sentence-transformers `multi-qa-MiniLM-L6-cos-v1`, publicada por Software Mansion para su uso en la librería React Native ExecuTorch. El modelo original es un encoder tipo MiniLM de 6 capas orientado a similitud semántica y recuperación de pasajes en tareas de question answering, con embeddings de 384 dimensiones y entrenamiento específico para comparar preguntas con fragmentos de documento mediante producto escalar.

El repositorio no contiene pesos en safetensors ni GGUF, sino cinco variantes compiladas de ExecuTorch con distintos backends (Core ML, Vulkan y XNNPACK) y precisiones (fp32, fp16 e int8), lo que permite ejecutar el modelo íntegramente en dispositivo en iOS, Android y React Native sin depender de un servidor. Su relevancia actual radica en que habilita búsqueda semántica y RAG local en aplicaciones móviles con un peso de entre 21,8 MB y 86,2 MB por variante.

La ficha se centra en el artefacto publicado y en la información disponible en su model card; los datos del modelo upstream no incluidos en dicha card se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder MiniLM (6 capas), derivado de `sentence-transformers/multi-qa-MiniLM-L6-cos-v1` |
| Parametros totales | no disponible (el modelo upstream MiniLM-L6 suele rondar los 22,7 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int8 (8da8w: activaciones int8 dinamicas y pesos int8 por canal en capas Linear, con tabla de embeddings int8) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ExecuTorch `.pte` (variantes coreml, vulkan y xnnpack) |
| Dimension de embedding | no disponible en la model card (el modelo upstream usa 384) |
| Runtime compatible | ExecuTorch v1.4.1 (sin garantia de compatibilidad hacia adelante) |
| Tamano del repo | 0,9 GB |

## Arquitectura y entrenamiento

El artefacto es una exportación del modelo `multi-qa-MiniLM-L6-cos-v1` de sentence-transformers, un encoder Transformer de 6 capas pensado para generar embeddings de frase y pasaje comparables mediante similitud coseno o producto escalar. La model card de este repositorio no describe la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste como RLHF o DPO; esa información corresponde al modelo upstream y no se detalla aquí.

La aportación técnica del repositorio es la compilación a ExecuTorch con cinco variantes: `coreml` en fp16 e int8, `vulkan` en fp16 y `xnnpack` en fp32 e int8. La variante XNNPACK int8 aplica cuantización 8da8w en las capas Linear (activaciones int8 dinámicas, pesos int8 por canal) y una tabla de embeddings int8. Según la model card, esa cuantización no degrada la recuperación: en SQuAD v1.1 dev (2000 preguntas contra sus 315 párrafos, producto escalar) el fp32 obtiene top-1 57,50 y MRR 0,6972, mientras que int8 obtiene top-1 57,55 y MRR 0,6973.

## Capacidades

- Generación de embeddings de frase y pasaje para similitud semántica.
- Recuperación de pasajes (passage retrieval) para question answering: empareja preguntas con fragmentos de documento.
- Búsqueda semántica y ranking por producto escalar o similitud coseno.
- Ejecución en dispositivo (on-device) mediante ExecuTorch en iOS, Android y React Native.
- Compatible con los pipelines de React Native ExecuTorch a través del registro de modelos de la librería.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es un encoder de embeddings, no un modelo generativo.
- Capacidades multilingües: no disponible (la model card no declara idiomas).

## Casos de uso

- Búsqueda semántica en aplicaciones móviles: indexar documentos locales y recuperar los pasajes más relevantes para una consulta del usuario ejecutando el modelo en el dispositivo, sin enviar datos a un servidor.
- RAG local en React Native: usar los embeddings para seleccionar fragmentos de una base de conocimiento embebida y pasarlos como contexto a un LLM también ejecutado en dispositivo.
- Asistente de preguntas y respuestas sobre documentación: emparejar preguntas del usuario con párrafos de manuales o FAQs mediante producto escalar, aprovechando el rendimiento medido en SQuAD v1.1 dev.
- Deduplicación y agrupación de contenido: calcular embeddings de titulares, tickets o mensajes y agruparlos por similitud coseno para detectar duplicados.
- Filtrado y recomendación de contenido: rankear artículos, noticias o productos por cercanía semántica a un perfil o consulta del usuario.
- Clasificación zero-shot por prototipos: comparar el embedding de un texto con embeddings de etiquetas predefinidas para asignar categorías sin entrenamiento adicional.
- Búsqueda offline en aplicaciones de campo: escenarios sin conectividad donde se necesita recuperación semántica sobre un corpus pequeño embebido en la app.

## Benchmarks y rendimiento

La model card solo publica resultados de recuperación en SQuAD v1.1 dev (2000 preguntas contra sus 315 párrafos, producto escalar) para la variante XNNPACK:

| Variante | Top-1 | MRR |
|---|---|---|
| XNNPACK fp32 | 57,50 | 0,6972 |
| XNNPACK int8 (8da8w) | 57,55 | 0,6973 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras variantes (Core ML, Vulkan).

## Requisitos de hardware

- VRAM/RAM estimada: entre 21,8 MB (Core ML int8) y 86,2 MB (XNNPACK fp32) de peso por variante; el consumo en ejecución es del orden de decenas de MB, adecuado para dispositivos móviles.
- GPU recomendadas: no aplica en el sentido de GPU de servidor; los backends están pensados para Core ML (Apple), Vulkan (Android/Linux) y XNNPACK (CPU).
- Cabe en cualquier dispositivo móvil moderno y en GPUs de consumo; no requiere A100, H100 ni RTX 4090.
- Opciones de despliegue: React Native ExecuTorch (librería `react-native-executorch`) o un runtime ExecuTorch propio en versión v1.4.1.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multi-qa-MiniLM-L6-cos-v1 (ExecuTorch, este repo) | no disponible | no disponible | SQuAD v1.1 dev top-1 57,50 / MRR 0,6972 (fp32) | apache-2.0 | Hugging Face, formato `.pte` |
| multi-qa-MiniLM-L6-cos-v1 (upstream sentence-transformers) | no disponible | no disponible | no disponible en la informacion proporcionada | apache-2.0 | Hugging Face, pesos PyTorch/safetensors |
| Otras variantes ExecuTorch del mismo modelo (coreml, vulkan, xnnpack) | no disponible | no disponible | solo publicada la de XNNPACK | apache-2.0 | Este mismo repositorio |

No se dispone de datos comparativos con otros modelos de embeddings en la información proporcionada.

## Limitaciones y advertencias

- Es un encoder de embeddings, no un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La cuantización int8 solo está validada con el benchmark de SQuAD v1.1 dev; el comportamiento en otros dominios o idiomas no está documentado.
- Los archivos están publicados para ExecuTorch v1.4.1 y el runtime no garantiza compatibilidad hacia adelante: versiones anteriores pueden fallar al cargarlos.
- Idiomas soportados: no disponibles; el modelo upstream está orientado principalmente a inglés.
- Riesgo de alucinación no aplica directamente por ser un modelo de similitud, pero la recuperación depende de la calidad del corpus indexado y del umbral de similitud elegido.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de aviso de licencia.
- El repositorio ocupa 0,9 GB por incluir todas las variantes; en producción conviene descargar solo la variante necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/software-mansion/multi-qa-MiniLM-L6-cos-v1-ExecuTorch
- Modelo upstream: https://huggingface.co/sentence-transformers/multi-qa-MiniLM-L6-cos-v1/tree/main
- Librería React Native ExecuTorch: https://www.npmjs.com/package/react-native-executorch
- Documentación de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
