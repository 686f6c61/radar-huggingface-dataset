# rpatel622/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-Q6_K-GGUF

## Resumen
Uni-Merge-Qwen3.5-4B-DomainMix-16in1-Q6_K-GGUF es una conversión a formato GGUF del modelo multimodal inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1, un modelo resultante de la fusión de pesos (model merging) de 16 expertos de dominio sobre la base Qwen3.5-4B. Lo publica el usuario rpatel622 mediante el espacio GGUF-my-repo de ggml.ai, que automatiza la conversión con llama.cpp. El modelo resuelve la necesidad de disponer de un checkpoint ligero que cubra simultáneamente tareas de OCR, parsing de documentos, GUI, código, matemáticas, razonamiento espacial, salud, comercio electrónico y multilingüismo, sin tener que desplegar modelos especializados independientes.

Con 4.326.350.848 parámetros de pesos en los metadatos del Hub y un repositorio de 3,6 GB, el checkpoint está pensado para inferencia local en GPU de consumo y en Apple Silicon. La cuantización Q6_K reduce el peso del archivo manteniendo una pérdida de calidad moderada frente al original en safetensors. Su pipeline es image-text-to-text, por lo que admite entrada de imagen y texto, y está orientado a desarrolladores que necesitan un asistente multimodal razonablemente competente en dominios diversos con requisitos de VRAM moderados.

La relevancia actual radica en que la técnica de fusión de modelos (uni-merge, CADS-Flow según el paper referenciado 2612.38977) permite combinar capacidades de dominios dispersos sin reentrenar, y esta conversión GGUF pone ese modelo al alcance de flujos de trabajo con llama.cpp y herramientas derivadas como Ollama o LM Studio. La licencia es "other", por lo que conviene revisar los términos del modelo base antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivado de Qwen3.5-4B, fusionado a partir de 16 modelos de dominio; detalles internos de la fusión no disponibles) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K (GGUF) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | other (heredada del modelo base; revisar términos) |
| Formato de pesos | GGUF (archivo único `uni-merge-qwen3.5-4b-domainmix-16in1-q6_k.gguf`) |

## Arquitectura y entrenamiento
El modelo es el resultado de un proceso de fusión de modelos (model merging) que combina 16 checkpoints de dominio (DomainMix-16in1) sobre la base Qwen3.5-4B. Según los tags de la model card, la fusión emplea la metodología uni-merge / CADS-Flow descrita en el paper arXiv:2612.38977. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO en los modelos de origen. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal.

La arquitectura subyacente es un transformer multimodal con pipeline image-text-to-text, lo que indica que el modelo recibe pares de imagen y texto y genera texto. La fusión tiene como objetivo consolidar capacidades especializadas —OCR, parsing de documentos, comprensión de GUI, código, matemáticas, razonamiento espacial, salud, comercio electrónico y multilingüismo— en un único checkpoint de 4,3B parámetros, aprovechando que la base Qwen3.5-4B es razonablemente compacta y desplegable en entornos locales.

## Capacidades
- Generación de texto y razonamiento de propósito general.
- Comprensión de imágenes y texto (image-text-to-text), con tareas de OCR y parsing de documentos.
- Comprensión de interfaces gráficas (GUI) según los tags del modelo.
- Generación y asistencia en código.
- Resolución de problemas matemáticos.
- Razonamiento espacial.
- Conocimiento orientado a dominios sanitario (medical/healthcare) y de comercio electrónico.
- Capacidades multilingües, con foco en inglés y chino y soporte multilingüe genérico.
- Compatible con inferencia vía llama.cpp; no se documenta tool calling, function calling ni modo de agentes en la información disponible.
- No se documenta modo de razonamiento extendido ("thinking") ni etiquetas think en la model card proporcionada.

## Casos de uso
- Parsing de documentos y facturas: el modelo recibe imágenes de documentos y extrae texto y campos estructurados; los tags de OCR y document-parsing indican entrenamiento específico en este dominio, y el tamaño de 4,3B permite desplegarlo en hardware modesto para pipelines de digitalización.
- Digitalización de formularios médicos e históricos de salud: el modelo incorpora una fusión de dominio sanitario que puede aprovecharse para clasificar y extraer información de registros clínicos o recetas en un entorno controlado.
- Asistencia de codificación en editor local: al ser compatible con llama.cpp, puede integrarse en extensiones de IDE que llaman a llama-server para autocompletado y explicación de fragmentos de código, sin depender de servicios externos.
- Automatización de tareas sobre GUI: la capacidad de comprensión de interfaces gráficas permite usarlo en agentes que interpretan capturas de pantalla y generan instrucciones o acciones para la automatización de flujos en escritorio.
- Atención al cliente en comercio electrónico: la fusión incluye dominio de e-commerce y multilingüismo, lo que resulta adecuado para asistentes que responden preguntas sobre catálogo, pedidos o políticas en inglés y chino.
- Procesamiento de imágenes con contenido matemático o tablas: puede emplearse en herramientas educativas que resuelven ejercicios a partir de fotografías o interpretan tablas y gráficos.
- Tareas de razonamiento espacial: útil en asistentes que interpretan planos, esquemas o diagramas sencillos y responden preguntas sobre relaciones espaciales.
- Prototipado rápido de asistentes multimodales con requisitos de privacidad: al ejecutarse en local vía llama.cpp sobre una GPU de consumo, sirve para prototipar sin enviar datos a terceros.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia con Q6_K: aproximadamente 3,5-4 GB para los pesos, más overhead de contexto KV; con 4-8 GB de VRAM se puede ejecutar con contexto moderado.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4090 para mayor throughput; GPU de datacenter como A100 o H100 sobran para este tamaño, pero no son necesarias.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM, y en Apple Silicon con memoria unificada a partir de 8 GB.
- Opciones de despliegue: llama.cpp (CLI y llama-server), Ollama, LM Studio y cualquier runtime compatible con GGUF; el pipeline declarado (image-text-to-text) puede requerir versiones de llama.cpp con soporte multimodal para entrada de imagen.
- Latencia y throughput: no disponibles; dependen de la GPU, la longitud de contexto y si se procesan imágenes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1-Q6_K-GGUF | 4,33B | No disponible | Multimodal, OCR, GUI, código, matemáticas, salud, e-commerce, multilingüe | other | GGUF en Hugging Face |
| inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 (base) | 4,33B aprox. | No disponible | Mismas capacidades, en formato original | other | Safetensors en Hugging Face |
| Qwen3.5-4B (modelo base de partida) | ~4B | No disponible en esta ficha | Texto y multimodalidad de propósito general | No disponible en esta ficha | Hugging Face |

La tabla se limita a los modelos relacionados que aparecen en la información proporcionada; no se dispone de datos de comparativas con otros modelos de rango 4B.

## Limitaciones y advertencias
- Riesgo de alucinación propio de modelos de ~4B parámetros, especialmente en dominios médicos o de comercio electrónico donde las salidas pueden parecer plausibles sin ser correctas.
- La fusión de 16 dominios puede provocar degradación frente a modelos especializados en cada dominio individual; conviene validar en la tarea concreta.
- No se especifica la longitud de contexto máxima; con `-c 2048` en el ejemplo de llama-server se sugiere un contexto manejable, pero el valor real no está documentado.
- La licencia "other" heredada del modelo base puede imponer restricciones para uso comercial; es imprescindible revisar los términos originales de inclusionAI y de Qwen antes de producción.
- Se desconocen los sesgos de los datos de entrenamiento de los 16 checkpoints fusionados.
- El uso de entrada de imagen requiere soporte multimodal en la build de llama.cpp; algunas versiones o wrappers pueden no procesar la imagen correctamente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por la comunidad.
- El modelo no documenta tool calling ni function calling, por lo que no debe asumirse soporte de agentes estructurado.

## Enlaces
- Hugging Face: https://huggingface.co/rpatel622/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-Q6_K-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Paper referenciado: arXiv:2612.38977 (uni-merge / CADS-Flow)
