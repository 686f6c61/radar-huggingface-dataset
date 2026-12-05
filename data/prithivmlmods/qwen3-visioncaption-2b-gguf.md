# prithivMLmods/Qwen3-VisionCaption-2B-GGUF

## Resumen

Qwen3-VisionCaption-2B-GGUF es la distribucion en formato GGUF del modelo Qwen3-VisionCaption-2B, un fine-tuning multimodal desarrollado por prithivMLmods a partir de Qwen3-VL-2B-Instruct-abliterated-v1. El modelo esta especializado en generacion de descripciones de imagenes (image captioning) de alta precision y en analisis visual sin censura, incluyendo escenas complejas, contenido artistico, diagramas tecnicos e imagenes sensibles. La variante "abliterated" implica que se han eliminado los mecanismos de rechazo del modelo base, de modo que responde a practicamente cualquier peticion visual sin filtros de contenido convencionales.

Tecnicamente se apoya en la arquitectura Qwen3-VL, un transformer multimodal con 1.720.574.976 parametros totales (aproximadamente 1,7 mil millones) que combina un codificador visual con un decodificador de lenguaje. El modelo base hereda una ventana de contexto de 256K tokens, capacidad de OCR multilingue en 32 idiomas y manejo de relaciones de aspecto variadas. Esta version GGUF anade ficheros de proyeccion multimodal (mmproj) en varias precisiones, lo que permite ejecutar el modelo con llama.cpp y sus derivados (Ollama, LM Studio, Jan) en hardware de consumo.

La relevancia actual del modelo radica en su perfil de despliegue: un modelo de vision-lenguaje de menos de 2B parametros, cuantizado a 1,83 GB en Q8_0, que puede correr en GPUs de consumo y equipos de borde. Esto lo hace util para anotacion de datasets, investigacion en moderacion de contenido, red-teaming y evaluacion de seguridad generativa, nichos donde el comportamiento sin censura es una caracteristica deseada y no un defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-lenguaje) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens (heredada del modelo base) |
| Tipos de cuantizacion | BF16, F16, F32, Q8_0 (pesos); mmproj en BF16, F16, F32, Q8_0 |
| Idiomas soportados | en, zh (OCR declarado en 32 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-VL, un transformer multimodal que empareja un codificador de vision con un decodificador de lenguaje autorregresivo. La variante base Qwen3-VL-2B-Instruct fue sometida a un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) por parte de prithivMLmods, dando lugar a Qwen3-VL-2B-Instruct-abliterated-v1. Sobre esa base se realizo un fine-tuning especifico para captioning utilizando los datasets propios Caption3o-Opt-v2 y blip3o-caption-mini-arrow, orientados a producir descripciones ricas y detalladas.

No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO en esta fase de fine-tuning. La model card si destaca capacidades heredadas del base: razonamiento visual, conciencia espacial, OCR multilingue en 32 idiomas, manejo de relaciones de aspecto variadas y contexto largo de 256K tokens. La innovacion principal de esta version es la distribucion GGUF con ficheros mmproj separados, que habilita inferencia eficiente en llama.cpp manteniendo la torre de vision.

## Capacidades

- Generacion de descripciones de imagenes (image captioning) detalladas y factuales, con enfasis en riqueza descriptiva.
- Analisis visual sin censura: responde a peticiones sobre contenido sensible, artistico o potencialmente problematico sin filtros de rechazo.
- OCR multilingue declarado en 32 idiomas, con soporte explicito de ingles y chino.
- Razonamiento visual y conciencia espacial para describir relaciones entre objetos en escenas complejas.
- Manejo de diagramas tecnicos, contenido artistico y relaciones de aspecto variadas.
- Capacidad de contexto largo (256K tokens) heredada del modelo base para comprension visual extensa.
- Conversacion multimodal multi-turno (pipeline image-text-to-text, tag conversational).
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Anotacion automatica de datasets de vision: el modelo genera captions detalladas para grandes volumenes de imagenes, lo que acelera la construccion de datasets de entrenamiento para otros modelos multimodales. Su tamano de 1,83 GB en Q8_0 permite procesar lotes en una sola GPU de consumo.
- Investigacion en moderacion de contenido: al ser "abliterated", sirve para estudiar que tipo de descripciones produce un modelo sin filtros ante imagenes sensibles, informando el diseno de clasificadores y politicas de moderacion.
- Red-teaming y evaluacion de seguridad generativa: los equipos de seguridad pueden usar el modelo para explorar respuestas ante entradas adversarias y medir los limites de los sistemas con y sin alineamiento.
- Herramientas de accesibilidad: generacion de descripciones alternativas (alt text) para imagenes en aplicaciones y sitios web, con detalle suficiente para lectores de pantalla, ejecutable en local gracias a los quants GGUF.
- Procesamiento de documentos con OCR: extraccion y descripcion de texto en imagenes en ingles y chino, util para digitalizacion de documentos y pipelines de extraccion de informacion.
- Narrativa y aplicaciones creativas: generacion de descripciones evocadoras de imagenes para storytelling, juegos o herramientas de escritura asistida, donde el comportamiento sin censura amplia el rango expresivo.
- Despliegue en borde (edge): al caber en GPUs de consumo y equipos con poca VRAM mediante llama.cpp, Ollama o LM Studio, permite captioning local sin enviar imagenes a servicios en la nube, relevante por privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB con Q8_0 (1,83 GB de pesos mas el mmproj Q8_0 de 445 MB), alrededor de 3,5 GB con BF16/F16 y unos 7 GB con F32. Sumar overhead de contexto KV, que crece con la longitud de contexto utilizada.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para Q8_0; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput o contextos largos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y otros frontends compatibles con GGUF; el modelo base admite transformers y text-generation-inference.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-VisionCaption-2B-GGUF | 1,72B | 256K | apache-2.0 | GGUF | Fine-tuning abliterated para captioning, con mmproj |
| Qwen3-VL-2B-Instruct (base) | ~2B | 256K | no disponible | safetensors | Modelo original con alineamiento y filtros |
| BLIP-2 (variantes ~2B) | ~2B | corto | no disponible | safetensors | Captioning clasico, sin contexto largo ni abliteration |

La comparativa con alternativas de captioning de tamano similar no puede completarse con datos de rendimiento porque no se han publicado benchmarks en la informacion disponible.

## Limitaciones y advertencias

- El modelo es "abliterated" y "uncensored": no aplica filtros de rechazo, por lo que puede generar descripciones de contenido sensible, violento o sexual. No es apto para aplicaciones de cara al publico sin capas de moderacion externas.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar detalles no presentes en la imagen, especialmente en escenas complejas o con texto pequeno.
- El fine-tuning se ha orientado a captioning; su rendimiento en tareas generales de vision-lenguaje o razonamiento visual puede degradarse respecto al modelo base.
- Idiomas declarados limitados a ingles y chino, aunque el OCR se anuncia en 32 idiomas; la calidad fuera de esos dos idiomas no esta verificada.
- La licencia apache-2.0 permite uso comercial, pero el caracter sin censura traslada al integrador la responsabilidad legal y etica sobre el contenido generado.
- El contexto de 256K es herencia del base; el coste de memoria KV a contextos muy largos puede exceder la VRAM de GPUs de consumo.
- No se documentan garantias de soporte de tool calling ni de agentes multi-paso; conviene validar estas capacidades antes de integrarlas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/Qwen3-VisionCaption-2B-GGUF
- Modelo base (safetensors): https://huggingface.co/prithivMLmods/Qwen3-VisionCaption-2B
- Modelo abliterated de partida: https://huggingface.co/prithivMLmods/Qwen3-VL-2B-Instruct-abliterated-v1
- Dataset de fine-tuning: https://huggingface.co/datasets/prithivMLmods/Caption3o-Opt-v2
- Dataset de fine-tuning: https://huggingface.co/datasets/prithivMLmods/blip3o-caption-mini-arrow
