# tencent/WeMM-Embedding-Omni-3B

## Resumen
WeMM-Embedding-Omni-3B es un modelo de embeddings omnimodal desarrollado por el WeChat Vision Team de Tencent. Su funcion es proyectar texto, imagenes, documentos visuales, audio y video a un espacio vectorial compartido, permitiendo busqueda y recuperacion multimodal con una unica representacion. El modelo emplea un backbone de lenguaje Qwen3.5 en variante densa y un total de 3.283.128.648 parametros, con un contexto maximo no especificado en la informacion disponible.

La relevancia actual radica en que cubre tareas de recuperacion multimodal (MMEB-v3) incluyendo imagen, video, documento visual, audio, texto y agentes, con soporte para dimensiones Matryoshka (MRL) de 64 a 2048, lo que facilita el despliegue en sistemas de recuperacion con requisitos variables de almacenamiento y latencia. Se distribuye bajo licencia Apache 2.0 con checkpoints BF16, FP8 y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone Qwen3.5 (denso) y token de embedding dedicado |
| Parametros totales | 3.283.128.648 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8, GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo se basa en un backbone de lenguaje Qwen3.5 en configuracion densa, con un token especial de embedding que se coloca por defecto al final de la secuencia de entrada. La representacion se obtiene del estado oculto de la ultima capa, normalizado en L2, y se proyecta a dimensiones Matryoshka de 64, 128, 256, 512, 1024 y 2048. El modelo procesa entradas multimodales intercaladas, incluyendo video con su pista de audio original mediante el parametro `use_audio_in_video=True`, y permite combinar texto con imagen para imagenes con subtitulos.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona la existencia de un informe tecnico (arXiv:2612.15097) y otro articulo (arXiv:2608.24053) que probablemente contienen esos detalles, pero no se han incluido en la informacion proporcionada.

## Capacidades
- Generacion de embeddings multimodales en un espacio vectorial compartido para texto, imagen, video, audio y documentos visuales.
- Recuperacion multimodal con similitud coseno sobre vectores normalizados en L2.
- Soporte de dimensiones Matryoshka (MRL) de 64 a 2048 para ajustar el coste de almacenamiento y latencia.
- Procesamiento de video con pista de audio integrada o externa.
- Procesamiento de imagenes con texto asociado (imagenes con subtitulos).
- Compatibilidad con Sentence Transformers 5.7.0 y Transformers 5.11.0.
- Soporte de despliegue con vLLM y SGLang mediante Docker.
- No se indica soporte de tool calling, agentes multi-paso ni modo thinking en la informacion disponible.

## Casos de uso
- Busqueda multimodal en catálogos de producto: indexar imagenes, videos y descripciones textuales de productos en un unico espacio vectorial y recuperar resultados por consulta en lenguaje natural. La dimension MRL de 256 reduce el coste de almacenamiento sin perder capacidad de recuperacion.
- Moderacion de contenido audiovisual: generar embeddings de videos y audios para detectar duplicados, contenido reutilizado o material prohibido mediante similitud coseno contra una base de referencia.
- Recuperacion aumentada en asistentes de video: indexar grabaciones con su pista de audio integrada (`use_audio_in_video=True`) para permitir consultas del tipo "que se dijo en la reunion sobre el presupuesto" y recuperar el fragmento correspondiente.
- Organizacion de archivos personales o corporativos: clasificar y agrupar imagenes, audios y videos por similitud semantica sin necesidad de transcripcion previa, usando el checkpoint GGUF para despliegue en CPU.
- Sistemas de recomendacion multimodal: representar usuarios y elementos (imagen, video, audio, texto) en el mismo espacio y calcular afinidad mediante similitud coseno.
- Busqueda en archivos de audio: indexar grabaciones de voz y permitir consultas textuales que recuperen el audio mas relevante, aprovechando la capacidad de audio-embedding del modelo.
- Evaluacion de agentes y tareas de recuperacion: el modelo cubre la categoria Agent (47 tareas) de MMEB-v3, lo que permite usarlo como componente de recuperacion en pipelines de agentes que necesitan acceder a informacion multimodal.

## Benchmarks y rendimiento
La model card incluye una tabla de resultados en MMEB-v3 con checkpoints BF16, pero los valores numericos no aparecen en la informacion proporcionada (la tabla se corta tras la cabecera). Se indica que la puntuacion global de MMEB-v3 es la media de 190 tareas, desglosadas en Image (37), Video (18), Visual document (24), Audio (11), Text (53) y Agent (47). No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 6,6 GB en BF16 segun el tamano del repositorio; el checkpoint FP8 reduce el peso a la mitad aproximadamente y el GGUF permite cuantizaciones adicionales.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabria en GPUs consumer con 8-12 GB de VRAM en BF16 y en GPUs con 4-6 GB en cuantizaciones GGUF.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM para BF16 y en configuraciones GGUF de menor precision para GPUs con menos memoria.
- Opciones de despliegue: Sentence Transformers 5.7.0, Transformers 5.11.0, vLLM y SGLang mediante Docker (segun la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables en la informacion proporcionada. La model card menciona una comparativa visual en `assets/omni-performance-overview.png` y resultados en MMEB-v3 frente a otros modelos, pero los datos numericos no estan incluidos en el material disponible.

## Limitaciones y advertencias
- No se dispone de informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de embeddings, pero la calidad de la recuperacion depende de la similitud coseno y puede devolver resultados erroneos si los vectores no estan bien calibrados.
- Longitud de contexto: no disponible, lo que impide evaluar su comportamiento en entradas largas.
- Idiomas soportados: no disponible, por lo que no se puede garantizar el rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del backbone Qwen3.5 y de los checkpoints derivados.
- Requiere `trust_remote_code=True` en Transformers y Sentence Transformers, lo que implica ejecutar codigo personalizado del autor.
- Compatibilidad de versiones: requiere Transformers 5.11.0 y Sentence Transformers 5.7.0, lo que puede limitar su integracion en entornos con versiones anteriores.
- No se indica soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B
- Checkpoint FP8: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B-FP8
- Checkpoint GGUF: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B-GGUF
- Coleccion en Hugging Face: https://huggingface.co/collections/tencent/wemm-embedding
- Coleccion en ModelScope: https://www.modelscope.cn/collections/WeChat-Vision/WeMM-Embedding
- Informe tecnico: https://arxiv.org/abs/2612.15097
- Articulo adicional: https://arxiv.org/abs/2608.24053
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Dataset de ejemplo de Sentence Transformers: https://huggingface.co/datasets/sentence-transformers/example-documents
