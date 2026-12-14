# OmniDimen/OmniDimen-e-beta-GGUF

## Resumen

OmniDimen-e 31B GGUF es la conversión al formato GGUF del modelo OmniDimen-e 31B, desarrollado por el equipo OmniDimen. Se trata de una variante afinada de un modelo base de 31B (identificado en la model card como derivado de Gemma 4) especializada en reconocimiento de emociones y generación de texto con conciencia emocional. El modelo se distribuye bajo licencia MIT y admite entradas multimodales (texto e imagen) mediante un proyector de visión separado.

La relevancia de esta ficha radica en que ofrece pesos cuantizados listos para su uso en herramientas de inferencia local como LM Studio, Ollama o PocketPal, con una ventana de contexto nativa muy amplia de 262.144 tokens. El modelo está orientado a tareas conversacionales en chino e inglés, y su entrenamiento se centra en el eje emocional, lo que lo diferencia de los modelos de propósito general.

El repositorio GGUF incluye tres archivos: una versión completa en F16 de aproximadamente 58 GB, una cuantización de 4 bits Q4_K_M de unos 18 GB y un proyector de visión mmproj en F16 de 1,2 GB. El tamaño total del repositorio es de 81,3 GB y el modelo cuenta con 30.697.345.596 parámetros según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (variante afinada de Gemma 4, según model card) |
| Parametros totales | 30.697.345.596 (~31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | F16 y Q4_K_M (incluye proyector de visión F16) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (los pesos originales BF16 safetensors están en el repo principal) |

## Arquitectura y entrenamiento

La model card indica que OmniDimen-e 31B es una variante afinada del modelo Gemma 4 de 31B, y que opera de forma similar a Gemma-4-31B. La arquitectura es, por tanto, un transformer multimodal con capacidad de procesar texto e imagen, apoyada en un proyector de visión independiente (`mmproj`) que se carga junto al modelo para la entrada multimodal. El modelo base sobre el que se afina es OmniDimen/OmniDimen-e-31B, según los metadatos del Hub.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La especialización declarada es el reconocimiento de emociones y la generación de texto emocionalmente consciente, lo que sugiere un ajuste fino orientado a dominios afectivos y literarios. Tampoco se documentan innovaciones técnicas específicas más allá de la ventana de contexto nativa de 262.144 tokens.

## Capacidades

- Generación de texto conversacional con orientación emocional y literaria.
- Reconocimiento de emociones en el texto de entrada.
- Procesamiento multimodal de imagen y texto mediante el proyector `mmproj` (F16, 1,2 GB).
- Ventana de contexto nativa de 262.144 tokens, apta para documentos y conversaciones muy largas.
- Soporte de dos idiomas: chino e inglés.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con herramientas de inferencia local estándar de GGUF.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documenta modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Análisis de sentimiento y emoción en reseñas o redes sociales: el modelo puede clasificar y describir matices emocionales en textos largos en chino o inglés gracias a su contexto de 262.144 tokens, útil para procesar hilos completos o documentos extensos de una sola pasada.
- Generación creativa con tono emocional: escritura de relatos, poesía o diálogos con carga afectiva, como muestra el ejemplo de la model card con un fragmento literario en chino y una respuesta poética.
- Asistentes conversacionales empáticos: despliegue en chat de atención al usuario donde el modelo adapta el tono y reconoce el estado emocional del interlocutor; la model card recomienda indicar la identidad del usuario para reducir alucinaciones.
- Anotación de corpus afectivos: uso en pipelines de etiquetado de datos para investigación en psicología computacional o análisis de opinión, aprovechando la ventana larga para procesar lotes de documentos.
- Análisis multimodal de contenido: con el proyector de visión cargado, el modelo puede interpretar imágenes junto a texto, por ejemplo para describir la carga emocional de una ilustración o cómic.
- Prototipado local en estaciones de trabajo: la cuantización Q4_K_M (~18 GB) permite ejecutar el modelo en GPUs de consumo alto o en equipos con suficiente memoria unificada mediante LM Studio u Ollama, sin depender de servicios en la nube.
- Moderación de contenido sensible: detección de tono y emoción en foros o comunidades, con la advertencia de revisar los resultados por el riesgo de alucinación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB para la cuantización Q4_K_M y unos 58 GB para la versión F16, más el proyector de visión (~1,2 GB) si se usa entrada multimodal.
- La ventana de contexto de 262.144 tokens incrementa notablemente el consumo de memoria KV; la model card advierte que si aparecen errores de memoria insuficiente (OOM) se reduzca la ventana de contexto.
- GPU recomendadas: para Q4_K_M, GPUs con 24 GB o más de VRAM (RTX 3090, RTX 4090, A6000); para F16, GPUs de 80 GB (A100, H100) o configuraciones multi-GPU.
- En GPUs de consumo: la versión Q4_K_M puede caber en RTX 3090/4090 con contexto moderado; la F16 no cabe en GPUs de consumo de una sola tarjeta.
- Opciones de despliegue: LM Studio, Ollama, PocketPal y cualquier runtime compatible con GGUF (llama.cpp). Para el repo original en safetensors, se usarían vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OmniDimen-e 31B (este) | ~31B | 262.144 | MIT | GGUF / safetensors | Especializado en emoción, multimodal |
| Gemma 4 31B (base declarado) | ~31B | no disponible | no disponible | no disponible | Modelo base de propósito general |
| Alternativas de 30B de propósito general | ~30B | variable | variable | variable | No se dispone de datos comparativos verificados |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas; la model card solo indica que el modelo base es Gemma 4 de 31B y que esta variante puede no rendir de forma tan amplia como el base.

## Limitaciones y advertencias

- El modelo está centrado en emoción y puede no rendir de forma tan amplia como el modelo base en tareas generales.
- La model card advierte de riesgo de alucinación en interacciones emocionales y recomienda informar al modelo de la identidad del usuario para reducirlo.
- Solo admite chino e inglés; no se documenta soporte de otros idiomas.
- El uso con contenido sensible requiere precaución y uso responsable.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 del que deriva.
- El contexto nativo de 262.144 tokens puede provocar OOM en hardware limitado; se recomienda ajustar la ventana.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- La fecha de creación del repositorio (2026-12-10) y la referencia a Gemma 4 deben tratarse con cautela, ya que no se han verificado de forma independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OmniDimen/OmniDimen-e-beta-GGUF
- Modelo base (repo principal): https://huggingface.co/OmniDimen/OmniDimen-e-31B
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- PocketPal: https://github.com/a-ghorbani/pocketpal-ai
