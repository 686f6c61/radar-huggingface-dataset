# Tiendat88/GIST-small-Embedding-v0-mlx-6bit

## Resumen

GIST-small-Embedding-v0-mlx-6bit es una cuantizacion de 6 bits en formato MLX del modelo de embeddings de frases avsolatorio/GIST-small-Embedding-v0, realizada por el usuario Tiendat88. Su proposito es ejecutar busqueda semantica y similitud de frases en hardware Apple Silicon (Mac con chip M) mediante la libreria mlx-embeddings, reduciendo el peso del modelo original de 133 MB a 27 MB.

Se trata de una conversion de la comunidad, no afiliada a los autores originales del modelo base. El modelo base es un transformer de arquitectura BERT (familia GIST) orientado a generar representaciones vectoriales de frases, con una ventana de contexto operativa de 512 tokens segun la propia model card.

Su relevancia es practica: permite desplegar un modelo de embeddings de calidad competitiva (96.2 nDCG@10 en XQuAD en y 79.2 en SciFact) en equipos sin GPU dedicada, con un footprint de disco de solo 27 MB y una perdida de similitud coseno de apenas 0.0008 respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, familia GIST) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en evaluacion segun model card) |
| Tipos de cuantizacion | 6 bits (formato MLX) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT, tal y como indican las etiquetas del repositorio. El modelo es una cuantizacion de 6 bits del checkpoint original avsolatorio/GIST-small-Embedding-v0, realizada con el ecosistema MLX de Apple y consumida mediante mlx-embeddings. La model card especifica un detalle critico de uso: el pooling debe hacerse sobre el token CLS (primer token), no mediante mean-pooling como hace por defecto el atributo `text_embeds` de la libreria; usar el pooling incorrecto degrada los resultados.

No se proporcionan en la model card los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, proceso de RLHF/DPO o destilacion). Esa informacion remite al repositorio del modelo base avsolatorio/GIST-small-Embedding-v0. La model card indica tambien que solo se ha medido rendimiento en ingles y que los textos se truncan a 512 tokens.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y busqueda por similitud coseno.
- Similitud entre consultas y documentos (pipeline `sentence-similarity`).
- Busqueda semantica sobre corpus en ingles (evaluada en XQuAD en y SciFact).
- Recuperacion de documentos relevantes en rankings (nDCG@10).
- Inferencia nativa en Apple Silicon mediante MLX, sin necesidad de GPU CUDA.
- No dispone de generacion de texto, razonamiento generativo, tool calling ni capacidades multilingues (solo ingles).

## Casos de uso

- Busqueda semantica local en Mac: indexar un corpus de documentos en ingles y recuperar los mas relevantes para una consulta calculando el producto escalar de embeddings normalizados, con un modelo de 27 MB y latencia de CPU/GPU integrada en Apple Silicon.
- RAG ligero en aplicaciones de escritorio: usar el modelo para generar embeddings de chunks documentales en una app nativa de macOS, dados sus 512 tokens de contexto y su bajo consumo de memoria.
- Agrupacion y deduplicacion de textos: calcular embeddings de registros (noticias, tickets, correos en ingles) y agruparlos por similitud coseno para detectar duplicados o clusters tematicos.
- Recomendacion de contenido basada en contenido: representar articulos o descripciones y recomendar elementos similares a un texto de referencia mediante vecinos mas cercanos.
- Sistemas de FAQ y soporte en ingles: emparejar preguntas de usuarios con respuestas predefinidas calculando la similitud con embeddings, con un coste computacional minimo.
- Filtrado de moderacion o clasificacion por similitud a prototipos: comparar textos nuevos contra vectorizaciones de textos de referencia etiquetados (por ejemplo, detectar menciones similares a casos conocidos).
- Evaluacion rapida en prototipos de investigacion: correr experimentos de retrieval sobre portatiles Apple sin infraestructura GPU, gracias al respaldo de mlx-embeddings y al formato nativo MLX.

## Benchmarks y rendimiento

Resultados publicados en la model card (solo ingles, textos truncados a 512 tokens; SciFact usa un corpus muestreado de 2.000 de 5.183 documentos, por lo que no es comparable con el ranking oficial):

| Modelo | Tamano | XQuAD en nDCG@10 ↑ | SciFact nDCG@10 ↑ | Coseno con el original ↑ |
|---|---|---|---|---|
| GIST-small-Embedding-v0 (original) | 133 MB | 96.2 | 79.6 | - |
| GIST-small-Embedding-v0-mlx-8bit | 36 MB | 96.2 | 79.5 | 0.9999 |
| GIST-small-Embedding-v0-mlx-6bit | 27 MB | 96.2 | 79.2 | 0.9992 |

Detalles de la evaluacion segun la model card: XQuAD en con 600 consultas sobre 240 documentos; SciFact con 300 consultas sobre 2.000 documentos muestreados de 5.183. No se han publicado resultados de MMLU, HumanEval ni GSM8K, lo cual es esperable al ser un modelo de embeddings y no generativo.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en inferencia; el peso en disco es de 27 MB. El recuento de parametros del repositorio aparece sin verificar, por lo que no se infieren cifras de VRAM a partir de el.
- GPU recomendadas: ninguna GPU CUDA es necesaria; el modelo esta pensado para Apple Silicon (M1, M2, M3, M4 y posteriores) mediante MLX.
- Cabe holgadamente en cualquier Mac con chip Apple, incluidos modelos de gama base con 8 GB de memoria unificada.
- Opciones de despliegue: mlx-embeddings (libreria prevista, segun la model card, con instalacion via `pip install mlx-embeddings`). No se mencionan vLLM, llama.cpp ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| GIST-small-Embedding-v0-mlx-6bit | Embeddings, MLX 6 bits | 27 MB | 512 tokens | 96.2 XQuAD en, 79.2 SciFact | MIT |
| GIST-small-Embedding-v0-mlx-8bit | Embeddings, MLX 8 bits | 36 MB | 512 tokens | 96.2 XQuAD en, 79.5 SciFact | MIT |
| GIST-small-Embedding-v0 (original) | Embeddings, BERT | 133 MB | 512 tokens | 96.2 XQuAD en, 79.6 SciFact | MIT |

No se dispone de comparativas adicionales frente a otros modelos de embeddings en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos en la model card; al ser una conversion del modelo original, hereda los sesgos del modelo base sin cuantificar.
- Riesgo de alucinacion: no aplica en sentido generativo, pero los embeddings pueden producir falsos positivos en recuperacion, especialmente con textos fuera de dominio.
- Idioma: soporta exclusivamente ingles; no se ha medido rendimiento en otros idiomas.
- Contexto: los textos se truncan a 512 tokens; documentos mas largos deben dividirse en chunks.
- Licencia: MIT, la misma que el modelo original, por lo que el uso comercial esta permitido siempre que se respete la atribucion. Es una conversion comunitaria no afiliada a los autores originales.
- Metodo de pooling: es obligatorio usar el token CLS; el `text_embeds` de mlx-embeddings aplica mean-pooling y degrada los resultados.
- Benchmarks: SciFact se midio sobre un corpus muestreado, lo que infla las puntuaciones y no permite comparar con rankings publicos.
- Repositorio sin actividad: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de mantenimiento continuado.
- El recuento de parametros del repositorio esta marcado como no verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/GIST-small-Embedding-v0-mlx-6bit
- Modelo base original: https://huggingface.co/avsolatorio/GIST-small-Embedding-v0
- Variante 8-bit: https://huggingface.co/Tiendat88/GIST-small-Embedding-v0-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
