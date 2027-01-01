# Tiendat88/UAE-Large-V1-mlx-8bit

## Resumen

UAE-Large-V1-mlx-8bit es una cuantizacion de 8 bits en formato MLX del modelo de embeddings WhereIsAI/UAE-Large-V1, realizada por el usuario Tiendat88. Se trata de una conversion comunitaria, no afiliada a los autores originales, pensada para ejecutar busqueda semantica sobre silicio de Apple (chips M-series) mediante la libreria `mlx-embeddings`. El repositorio ocupa 0,4 GB y el modelo cuantizado pesa aproximadamente 356 MB, frente a los 1,34 GB de la version original.

El modelo base es un transformer BERT-large de tipo encoder, orientado a `sentence-similarity` y a la generacion de embeddings de frases. La cuantizacion a 8 bits reduce el peso a una cuarta parte aproximadamente manteniendo, segun el autor, una similitud coseno de 0,9999 con la version original y practicamente los mismos resultados de recuperacion en ingles (XQuAD en nDCG@10 de 96,4 y SciFact de 82,2).

Es relevante porque permite desplegar un modelo de embeddings de alta calidad para busqueda semantica y RAG en portatiles y equipos Mac sin GPU dedicada, a un coste de memoria muy reducido, conservando la licencia MIT del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT-large (segun el modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la evaluacion del autor) |
| Tipos de cuantizacion | 8 bits (MLX); existe variante de 6 bits en otro repo |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada a 8 bits, en el framework MLX de Apple, del modelo WhereIsAI/UAE-Large-V1. La arquitectura subyacente es un encoder transformer de la familia BERT-large, especializado en generar embeddings de frases mediante el token CLS. La model card advierte que debe usarse el primer token (CLS) y no el campo `text_embeds` de la libreria, que aplica mean-pooling y no es adecuado para esta arquitectura.

Los detalles de entrenamiento del modelo original (composicion del dataset, numero de tokens, posibles etapas de ajuste) no se detallan en la informacion disponible y la model card remite a la pagina de WhereIsAI/UAE-Large-V1. La conversion comunitaria no modifica el entrenamiento: aplica cuantizacion de pesos a 8 bits y esta destinada a la inferencia en Apple silicon. El autor reporta una similitud coseno de 0,9999 respecto al modelo original.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion de texto.
- Busqueda semantica de pasajes en ingles (prefijo recomendado: "Represent this sentence for searching relevant passages:").
- Soporte de retrieval para sistemas RAG y motores de busqueda vectorial.
- Procesamiento de textos de hasta 512 tokens por pasaje.
- Ejecucion nativa en Apple silicon mediante la libreria `mlx-embeddings`.
- No incluye, segun la informacion disponible, tool calling, capacidades de agente, vision ni modo de razonamiento.

## Casos de uso

- Busqueda semantica en portatiles Mac: indexar y consultar corpus documentales en ingles ejecutando el modelo en local sobre Apple silicon, aprovechando los 356 MB de peso para evitar costes de API.
- Sistemas RAG de bajo consumo: generar embeddings de pasajes y consultas en un pipeline de recuperacion, con la ventaja de ejecutarse en equipos sin GPU dedicada.
- Clasificacion por similitud: generar embeddings de documentos o tickets y agruparlos por cercania coseno para etiquetado o deduplicacion.
- Recomendacion de contenido en ingles: calcular la similitud entre un articulo y un catalogo de textos para sugerir material relacionado.
- Deduplicacion de datasets: comparar embeddings de grandes colecciones de frases duplicadas o casi identicas en local, sin subir datos a terceros.
- Deteccion de consultas repetidas en soporte: mapear preguntas de usuarios contra una base de respuestas frecuentes usando similitud de embeddings.
- Prototipado de motores de busqueda vectorial: experimentar con motores de indice vectorial en desarrollo local antes de escalar a infraestructura en la nube.

## Benchmarks y rendimiento

El autor proporciona resultados de recuperacion en ingles comparando la version cuantizada con el modelo original. Las metricas son nDCG@10 sobre un subconjunto de XQuAD en (600 consultas sobre 240 pasajes) y un muestreo de SciFact (300 consultas sobre 2.000 articulos de un corpus de 5.183), con textos truncados a 512 tokens. El autor advierte que los resultados de SciFact no son comparables con las tablas de referencia al usar un subconjunto.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| UAE-Large-V1 original | 1,34 GB | 96,4 | 82,0 | - |
| UAE-Large-V1-mlx-8bit | 356 MB | 96,4 | 82,2 | 0,9999 |
| UAE-Large-V1-mlx-6bit | 273 MB | 96,3 | 82,3 | 0,9989 |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: alrededor de 356 MB de pesos en 8 bits, mas memoria de activaciones para lotes de hasta 512 tokens.
- GPU recomendadas: no requiere GPU dedicada; esta orientado a Apple silicon (chips M-series con memoria unificada).
- Compatibilidad con GPU de consumo: no hay datos sobre ejecucion en RTX 4090 u otras GPU NVIDIA; la libreria es MLX, nativa de Apple silicon.
- Opciones de despliegue: `mlx-embeddings` sobre macOS. No se documentan integraciones para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UAE-Large-V1-mlx-8bit | no disponible | 512 tokens | XQuAD en nDCG@10 96,4; SciFact 82,2 | MIT | Hugging Face (MLX) |
| UAE-Large-V1 original | no disponible | 512 tokens | XQuAD en nDCG@10 96,4; SciFact 82,0 | MIT | Hugging Face (safetensors, 1,34 GB) |
| UAE-Large-V1-mlx-6bit | no disponible | 512 tokens | XQuAD en nDCG@10 96,3; SciFact 82,3 | MIT | Hugging Face (MLX, 273 MB) |

## Limitaciones y advertencias

- Solo se ha evaluado y declarado ingles; no se garantiza calidad en otros idiomas.
- La evaluacion cubre unicamente XQuAD en y un muestreo de SciFact; faltan benchmarks completos y comparables con tablas de referencia.
- Los textos se truncan a 512 tokens, lo que limita el uso con documentos largos sin troceado previo.
- Es una conversion comunitaria sin verificacion de los autores originales; los parametros totales no estan confirmados.
- Riesgo de alucinacion no aplicable en sentido clasico (no es generativo), pero los embeddings pueden mostrar sesgos heredados del modelo de entrenamiento.
- En produccion, debe usarse el token CLS y no `text_embeds`, que aplica mean-pooling y degrada la calidad.
- La licencia MIT permite uso comercial, pero conviene revisar tambien las condiciones del modelo base.
- No hay soporte documentado para despliegue en infraestructura fuera de Apple silicon.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tiendat88/UAE-Large-V1-mlx-8bit
- Modelo base: https://huggingface.co/WhereIsAI/UAE-Large-V1
- Variante de 6 bits: https://huggingface.co/Tiendat88/UAE-Large-V1-mlx-6bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
