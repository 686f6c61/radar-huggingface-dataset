# yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat-GGUF

## Resumen

`gemma-4-12B-it-heretic-NSFW-ja-chat-GGUF` es una coleccion de cuantizaciones GGUF de un modelo Gemma 4 de 12B de parametros, publicado por el usuario `yukiworks` en Hugging Face. El modelo base es `yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat`, una variante afinada mediante SFT sobre Gemma 4 12B Unified, orientada a conversacion en japones y con las capas de rechazo eliminadas mediante la tecnica "heretic" (abliteration). El pipeline declarado es `image-text-to-text`, lo que indica que conserva la torre multimodal del Gemma original para entrada de imagen y audio.

El repositorio incluye seis cuantizaciones del modelo de texto (Q8_0, Q4_K_M, Q4_K_S, Q3_K_M, Q3_K_S y Q2_K) generadas con llama.cpp a partir de un GGUF BF16 intermedio, mas un unico proyector multimodal (mmproj) en BF16 que se comparte entre todas ellas. El tokenizer y la plantilla de chat estan embebidos en cada fichero de texto, de modo que el despliegue con llama.cpp o herramientas compatibles es directo.

La relevancia de este lanzamiento es doble: por un lado, ofrece una via practica de ejecutar un modelo multimodal de ~12B en hardware de consumo gracias a las cuantizaciones de 4 y 3 bits; por otro, es un ejemplo de "decensored" o "abliterated" que prioriza la ausencia de filtros de rechazo sobre la alineacion estandar, lo que tiene implicaciones importantes de uso responsable. El modelo se distribuye bajo licencia Apache 2.0 y esta marcado como `not-for-all-audiences`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 4 Unified), segun tags del repo; detalles internos no disponibles |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q4_K_S, Q3_K_M, Q3_K_S, Q2_K; mmproj en BF16 |
| Idiomas soportados | no disponibles (la model card menciona japones en el nombre y en el README bilingue EN/JA) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 |
| Tamano del repo | 67,5 GB |
| Pipeline | image-text-to-text |
| Modelo base | yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat |

## Arquitectura y entrenamiento

El modelo deriva de Gemma 4 12B Unified, una familia de transformers decoder-only de Google con capacidad multimodal (imagen y audio) segun los tags `image-text-to-text` y la presencia de un fichero mmproj. El autor no documenta en la model card el numero de tokens de entrenamiento, la composicion del dataset ni el proceso exacto de SFT; solo se indica la etiqueta `sft` y el caracter "heretic"/"abliterated" del modelo, que implica una intervencion sobre las direcciones de rechazo del modelo alineado original para reducir las negativas a peticiones sensibles.

La innovacion tecnica destacable de esta publicacion es el empaquetado: cada cuantizacion de texto se genera de forma independiente desde un GGUF BF16 intermedio, con tokenizer y chat template embebidos, y un unico proyector multimodal BF16 (0,18 GB) sirve para las seis variantes. El proyector mantiene tensores en BF16 y conserva tensores F32 donde el conversor lo exige. No se dispone de informacion sobre el uso de RLHF, DPO ni decodificacion especulativa en el entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno, con enfasis en japones segun el nombre del modelo.
- Entrada multimodal de imagen y audio mediante el mmproj BF16 compartido (pipeline `image-text-to-text`).
- Conversacion sin filtros de rechazo ("uncensored", "decensored", "abliterated"), incluyendo contenido NSFW.
- Razonamiento y generacion de codigo: capacidad heredada del modelo Gemma base, aunque no se documenta de forma especifica.
- Soporte de tool calling / function calling: no documentado en la model card; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; no disponible.
- Capacidades multilingues: no disponibles mas alla de la mencion al japones.
- Modo "thinking" explicito: no documentado; no disponible.

## Casos de uso

- Roleplay y ficcion conversacional en japones: el modelo esta afinado para chat y liberado de filtros, por lo que encaja en entornos de escritura creativa y personajes donde el modelo base rechazaria contenido adulto.
- Prototipado local de asistentes multimodales: cargando el Q4_K_M (7,38 GB) junto con el mmproj BF16 en llama.cpp, se puede montar un asistente que acepte imagenes y audio en una sola GPU de consumo.
- Investigacion sobre alineacion y abliteration: permite comparar el comportamiento del modelo "heretic" frente al Gemma 4 original en tareas de rechazo, sesgo y utilidad.
- Generacion de descripciones de imagen en japones: el pipeline image-text-to-text permite captioning y respuesta a preguntas visuales (VQA) en ese idioma.
- Despliegue en entornos sin conectividad: las cuantizaciones Q3 y Q2 (5,5-4,8 GB) caben en equipos modestos y permiten inferencia offline con llama.cpp u Ollama.
- Evaluacion de cuantizaciones: el repositorio ofrece seis niveles de compresion del mismo modelo, util para medir la degradacion de calidad frente al coste de VRAM en pipelines de investigacion.
- Fine-tuning posterior sobre dominio japones: al estar en Apache 2.0 y en formato GGUF/transformers, sirve como base para ajustes especificos de nicho.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, ni comparaciones cuantitativas con el Gemma 4 original.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache):
  - Q8_0: ~12,7 GB.
  - Q4_K_M: ~7,4 GB.
  - Q4_K_S: ~7,0 GB.
  - Q3_K_M: ~6,1 GB.
  - Q3_K_S: ~5,5 GB.
  - Q2_K: ~4,8 GB.
  - mmproj BF16 (obligatorio para imagen/audio): ~0,18 GB adicionales.
- GPU recomendadas: A100 o H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) para Q8_0 o Q4_K_M con margen; RTX 4080/4070 Ti (16 GB) para Q4_K_M; RTX 4060 Ti 16 GB o RTX 3060 12 GB para Q4_K_S y Q3.
- Cabe en GPU de consumo: si, desde Q4_K_M en 8-12 GB de VRAM; Q2_K y Q3_K_S en GPUs de 6-8 GB.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio y cualquier runtime compatible con GGUF; para multimodal hay que cargar el mmproj junto al modelo de texto.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-12B-it-heretic-NSFW-ja-chat-GGUF (este) | ~11,9B | no disponible | Si (imagen/audio via mmproj) | Apache 2.0 | Variante abliterated/NSFW en japones, cuantizada en GGUF |
| Gemma 4 12B Unified (original) | ~12B | no disponible | Si | Gemma Terms (no Apache) | Modelo base alineado, con filtros de rechazo |
| Gemma 3 12B IT (generacion anterior) | ~12B | 128K (segun documentacion de Gemma 3) | Si (vision) | Gemma Terms | Referencia de la generacion previa; sin datos de rendimiento comparativo disponibles |
| Llama 3.1 8B Instruct | ~8B | 128K | No | Llama 3.1 Community License | Alternativa texto-only de menor tamano y sin capacidades multimodales |

Los datos de contexto y rendimiento de este modelo no estan publicados; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo "abliterated"/"heretic": se ha intervenido para eliminar los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, ilegal o sexualmente explicito. El repo esta marcado `not-for-all-audiences`.
- Contenido NSFW: no apto para menores ni para entornos laborales o de atencion al publico sin moderacion adicional.
- Riesgo de alucinacion: como todo LLM, puede inventar hechos, especialmente en tareas de conocimiento factual y en idiomas distintos del japones.
- Sesgos: al derivar de Gemma 4, hereda los sesgos del modelo base; la abliteration puede amplificar respuestas sesgadas o estereotipadas al eliminar la capa de rechazo.
- Contexto e idiomas no documentados: se desconoce la ventana de contexto real y el grado de soporte multilingue; el enfasis declarado es el japones.
- Sin benchmarks: no hay evidencia publicada de la calidad tras la cuantizacion ni de la degradacion frente al BF16.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma puede arrastrar condiciones adicionales de los Terminos de Gemma; conviene verificar la compatibilidad antes de desplegar en produccion.
- Uso responsable: no debe emplearse para generar desinformacion, contenido de abuso o material ilegal; se recomienda moderacion de salida en cualquier despliegue publico.

## Enlaces

- Repositorio GGUF: https://huggingface.co/yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat-GGUF
- Modelo base (SFT): https://huggingface.co/yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat
- README en japones: https://huggingface.co/yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat-GGUF/blob/main/README_ja.md
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la busqueda web.
