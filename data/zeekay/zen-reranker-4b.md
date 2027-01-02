# zeekay/zen-reranker-4B

## Resumen

Zen Reranker 4B es un modelo cross-encoder de reordenación (reranking) para puntuación de relevancia en pipelines de recuperación aumentada por generación (RAG) y búsqueda. Forma parte de la familia Zen LM, desarrollada conjuntamente por Hanzo AI, Inc. y Zoo Labs Foundation, y se publica bajo licencia Apache-2.0 con pesos abiertos. El modelo deriva de una arquitectura Qwen3 y cuenta con 4.021.784.576 parámetros totales, lo que lo sitúa en la franja de 4B densa.

Esta ficha corresponde a `zeekay/zen-reranker-4B`, un fork de investigación personal de Zach Kelling (zeekay) derivado del modelo canónico `zenlm/zen-reranker-4B`. La diferencia respecto al maestro es organizativa, no funcional: el autor lo etiqueta como "Zach Kelling (zeekay) Research Edition". El pipeline declarado en el Hub es `text-classification`, coherente con el uso de un cross-encoder que asigna una puntuación de relevancia a pares consulta-documento.

Su relevancia actual reside en que el reranking es la etapa que más latencia y precisión aporta en un pipeline RAG: recuperar 50-100 candidatos con un bi-encoder y reordenarlos con un cross-encoder de 4B suele mejorar la precisión en el top-k de forma sustancial frente a ordenar solo por similitud vectorial. Al publicarse con pesos abiertos y compatibilidad con `transformers` y `text-embeddings-inference`, puede desplegarse en infraestructura propia sin depender de APIs de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen3 (cross-encoder para reranking); detalles de capas y dimensiones no disponibles |
| Parametros totales | 4.021.784.576 (4,02B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; repo con pesos en safetensors (tamano 8,1 GB, coherente con bf16/fp16) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en la familia Qwen3, según las etiquetas del repositorio (`qwen3`, `transformers`, `safetensors`). En un cross-encoder, consulta y documento se concatenan en una única secuencia de entrada y el modelo produce una puntuación de relevancia, a diferencia de los bi-encoders que generan embeddings independientes. Esto implica un coste de inferencia proporcional al número de pares consulta-documento evaluados, pero una mayor precisión en la ordenación final.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas concretas (atención lineal, decodificación especulativa, etc.). El repositorio indica únicamente que se trata de un ajuste fino (`finetune`) sobre `zenlm/zen-reranker-4B`, sin detallar el procedimiento de ajuste ni los datos empleados.

## Capacidades

- Puntuación de relevancia consulta-documento mediante arquitectura cross-encoder, orientada a la etapa de reranking en pipelines de búsqueda y RAG.
- Clasificación de texto (`text-classification`), coherente con la salida de una puntuación por par.
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con `transformers` y con `text-embeddings-inference` (etiqueta `text-embeddings-inference` en el Hub), lo que facilita su despliegue como servicio de inferencia.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de pensamiento; aunque el repositorio incluye la etiqueta `text-generation` y menciones a etiquetas think en el contexto de la familia, la model card no describe esas capacidades para este checkpoint.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar 50-100 candidatos con un bi-encoder (por ejemplo, embeddings vectoriales), el modelo reordena los pares consulta-documento y se seleccionan los 5-10 primeros para el generador. Es el uso principal declarado y el que justifica un cross-encoder de 4B.
- Búsqueda empresarial sobre documentación interna: dado un corpus de manuales o políticas, el modelo puntúa cada fragmento recuperado frente a la consulta del empleado, reduciendo falsos positivos antes de mostrar resultados.
- Atención al cliente con base de conocimiento: reordenar artículos de ayuda recuperados por un buscador semántico para que el agente o el bot use los fragmentos más relevantes como contexto.
- Evaluación de calidad de sistemas de recuperación: usar las puntuaciones del reranker como señal para medir y comparar configuraciones de indexación o de modelos de embeddings en un conjunto de evaluación propio.
- Filtrado de candidatos en motores de búsqueda de catálogo: reordenar resultados de búsqueda de productos o documentos técnicos cuando la consulta es ambigua y la similitud vectorial no discrimina bien.
- Deduplicación y selección de evidencia en pipelines de investigación: ordenar pasajes extraídos de múltiples fuentes para quedarse con los más relevantes antes de resumir o citar.
- Despliegue en infraestructura propia con `text-embeddings-inference`: servir el modelo como endpoint HTTP de reranking en un clúster con GPU, evitando dependencias de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 8,1 GB en el repositorio, coherente con precisión bf16/fp16 para 4,02B parámetros; se estima un consumo en torno a 8-10 GB de VRAM en bf16 sin cuantizar, más el espacio para activaciones y la longitud de secuencia de los pares consulta-documento.
- Cuantización: no se documentan formatos GGUF ni AWQ/GPTQ en la información proporcionada; la cuantización a 8 bits o 4 bits reduciría el requisito a aproximadamente 4-6 GB y 2-3 GB respectivamente, pero no hay artefactos publicados que lo confirmen.
- GPU recomendadas: por el tamaño, cabe con holgura en una NVIDIA A100 40/80 GB o H100; en GPUs de consumo, una RTX 4090 (24 GB) o RTX 3090 (24 GB) debería ser suficiente en bf16 para secuencias moderadas.
- Cabe en GPU de consumo: sí, en tarjetas con 16-24 GB de VRAM (RTX 4090, RTX 3090, RTX 4080) en bf16; en tarjetas de 8-12 GB requeriría cuantización, no documentada.
- Opciones de despliegue: `transformers` (librería declarada), `text-embeddings-inference` (etiqueta del Hub) y, por compatibilidad con safetensors y arquitectura Qwen3, potencialmente vLLM o TGI, aunque no está confirmado en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeekay/zen-reranker-4B | 4,02B | No disponible | Reranking / text-classification | Apache-2.0 | Hugging Face |
| zenlm/zen-reranker-4B (modelo base) | 4,02B | No disponible | Reranking / text-classification | Apache-2.0 | Hugging Face |
| Alternativas de reranking de la misma categoría | No disponible | No disponible | Reranking | No disponible | No disponible |

La única comparación con datos disponibles es frente a su modelo base `zenlm/zen-reranker-4B`, del que este checkpoint es un ajuste fino personal; no se han proporcionado datos de rendimiento ni de contexto que permitan comparar con otros rerankers del mercado.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo; el entrenamiento limitado a inglés y chino implica un rendimiento potencialmente pobre en otros idiomas, incluido el castellano.
- Riesgo de alucinación: al ser un modelo de puntuación y no de generación, el riesgo relevante no es la alucinación de texto sino la asignación de puntuaciones de relevancia erróneas en dominios fuera de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: la longitud máxima de contexto no está documentada, lo que impide planificar el tamaño de los fragmentos (chunks) con seguridad; el soporte multilingüe se restringe a en y zh.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; deben revisarse los archivos `LICENSE` y `NOTICE` del repositorio.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se describe como un fork de investigación personal, no como la versión canónica; para producción conviene evaluar `zenlm/zen-reranker-4B` como referencia y validar el rendimiento del fork con un conjunto de evaluación propio.
- No se documentan requisitos de formato de entrada (plantilla de prompt o separador consulta-documento), lo que obliga a revisar la configuración del tokenizer antes del despliegue.
- La etiqueta `text-generation` aparece en el repositorio junto a `text-classification`, lo que puede generar ambigüedad sobre el uso previsto; la model card describe explícitamente un cross-encoder de reranking.

## Enlaces

- Hugging Face: https://huggingface.co/zeekay/zen-reranker-4B
- Modelo base: https://huggingface.co/zenlm/zen-reranker-4B
- Archivos del modelo base: https://huggingface.co/zenlm/zen-reranker-4B/tree/main
- Colección Zen Reranker: https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Perfil del autor: https://zeekay.io
- Blog del autor: https://blog.zeekay.io
- LinkedIn de Zach Kelling: https://www.linkedin.com/in/zeekay/
- LinkedIn de Antje Worring: https://www.linkedin.com/in/antje-worring/
