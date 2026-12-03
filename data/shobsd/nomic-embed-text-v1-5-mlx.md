# shobsd/nomic-embed-text-v1.5-mlx

## Resumen

nomic-embed-text-v1.5-mlx es una conversión al formato MLX del modelo de embeddings de texto nomic-ai/nomic-embed-text-v1.5, desarrollado originalmente por Nomic AI y redistribuido por el usuario shobsd. El modelo original es un codificador de frases (sentence transformer) basado en la arquitectura NomicBert, diseñado para generar representaciones vectoriales densas de texto con fines de búsqueda semántica, similitud y recuperación de información. Esta versión concreta no altera los pesos: solo completa el archivo config.json con los tamaños que el embedder de MLX Swift necesita leer (hidden size, número de capas, cabezas de atención y parámetros de RoPE).

La relevancia de esta publicación es práctica: permite ejecutar el modelo de embeddings en dispositivos Apple mediante el framework MLX, incluyendo inferencia local en iPad. El autor lo publica como componente de una aplicación de estudio offline sobre el Bhagavad Gita y los Upanishads, que descarga el modelo tras la instalación y ejecuta toda la búsqueda semántica en el propio dispositivo, sin conexión.

El modelo cuenta con 136.731.648 parámetros totales y un repositorio de 0,5 GB en safetensors. La model card no aporta información sobre longitud de contexto, idiomas ni datos de entrenamiento más allá de la referencia al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NomicBert (encoder tipo BERT, `nomic_bert` con `custom_code`) |
| Parametros totales | 136.731.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una conversión directa de nomic-ai/nomic-embed-text-v1.5 (revision `e5cf08aadaa33385f5990def41f7a23405aec398`), según indica la model card. La arquitectura subyacente es NomicBert, un encoder transformer de tipo BERT adaptado para embeddings de texto, con atención bidireccional y codificación posicional rotatoria (RoPE), cuyos parámetros concretos (hidden size, capas, cabezas, ajustes de RoPE) se han declarado explícitamente en el config.json para que el runtime de MLX Swift los lea correctamente.

Los pesos no se han modificado respecto al modelo original. La model card de esta conversión no documenta el proceso de entrenamiento, el volumen de tokens, la composición del dataset ni si hubo ajuste con RLHF o DPO; esa información correspondería a la model card del modelo base de Nomic AI, no incluida en la información proporcionada. La innovación técnica de esta publicación es exclusivamente de empaquetado: hacer compatible el modelo con el ecosistema MLX en Apple Silicon y iPadOS.

## Capacidades

- Generación de embeddings de texto densos para búsqueda semántica y similitud entre frases.
- Recuperación de información (retrieval) en pipelines RAG y motores de búsqueda vectorial.
- Clustering y deduplicación de documentos por similitud de representaciones.
- Clasificación de texto mediante embeddings como características de entrada.
- Ejecución local en dispositivos Apple mediante MLX (incluido iPad, según el caso de uso declarado por el autor).
- Funcionamiento offline una vez descargado el modelo.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda semántica offline en aplicaciones móviles: el autor lo emplea como embedder de búsqueda en una app de estudio de textos sánscritos que corre íntegramente en el iPad, aprovechando que MLX permite inferencia local sin servidor.
- Recuperación aumentada (RAG) en dispositivos Apple: indexar una base documental local y recuperar pasajes relevantes antes de pasarlos a un LLM, con la ventaja de que los datos no salen del dispositivo.
- Clasificación y agrupamiento de documentos: generar embeddings de un corpus y aplicar k-means o similitud coseno para organizar tickets, artículos o correos.
- Deduplicación de contenidos: comparar embeddings de registros para detectar near-duplicates en bases de datos medianas.
- Prototipado rápido en macOS: validar pipelines de embeddings con MLX antes de desplegarlos en infraestructura de servidor con el modelo original.
- Motores de búsqueda internos en aplicaciones de escritorio: integrar el modelo en apps nativas de macOS que necesiten búsqueda semántica sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversión no incluye métricas de MTEB, recuperación ni latencia; los datos de evaluación del modelo original no se han proporcionado.

## Requisitos de hardware

- VRAM/memoria unificada estimada: con 136,7 millones de parámetros, los pesos en fp32 ocupan aproximadamente 0,55 GB; en fp16, alrededor de 0,27 GB. La memoria total necesaria para inferencia es modesta y cabe holgadamente en cualquier dispositivo Apple Silicon.
- GPU recomendadas: cualquier chip Apple Silicon (M1 o posterior) es suficiente; el caso de uso declarado incluye iPad. No se documenta soporte para GPU NVIDIA en esta conversión, ya que MLX es específico del ecosistema Apple.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon y en iPads compatibles con MLX.
- Opciones de despliegue: MLX (Python) y MLX Swift; para el modelo original en otros entornos, llama.cpp, Ollama o vLLM con el repo de nomic-ai, aunque esta conversión concreta está pensada para MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/ecosistema |
|---|---|---|---|---|
| shobsd/nomic-embed-text-v1.5-mlx | 136,7 M | no disponible | apache-2.0 | MLX (Apple) |
| nomic-ai/nomic-embed-text-v1.5 | no disponible en la informacion | no disponible | apache-2.0 | safetensors (transformers) |
| Otros embedders de tamano similar (p. ej. familia BGE-small, all-MiniLM) | no disponible en la informacion | no disponible | no disponible | no disponible |

La comparación relevante es con el modelo base: mismos pesos y licencia, pero esta versión añade compatibilidad con MLX Swift. Frente a otros embedders de la misma categoría, no se dispone de datos de rendimiento en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no responde preguntas ni produce texto; solo devuelve vectores.
- La model card no documenta sesgos, idiomas ni comportamiento en dominios específicos; se heredan las limitaciones del modelo base, que no se detallan aquí.
- Riesgo de representaciones pobres fuera de la distribución de entrenamiento del modelo original; sin datos de evaluación no puede cuantificarse.
- Longitud máxima de contexto no declarada en esta ficha; conviene consultar la model card del modelo base antes de usarlo con documentos largos.
- La licencia apache-2.0 permite uso comercial, pero el crédito del modelo corresponde a los autores originales de Nomic AI, como indica el autor de la conversión.
- Dependencia del ecosistema Apple: no es portable a CUDA ni a CPU genérica sin reconvertir los pesos.
- Repositorio con muy poca tracción (85 descargas, 0 likes) y creado recientemente; no hay garantía de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shobsd/nomic-embed-text-v1.5-mlx
- Modelo base: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
- Repositorio del modelo base en GitHub: https://github.com/nomic-ai/nomic
- Framework MLX: https://github.com/ml-explore/mlx
- MLX Swift: https://github.com/ml-explore/mlx-swift
