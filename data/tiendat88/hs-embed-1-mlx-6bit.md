# Tiendat88/hs-embed-1-mlx-6bit

## Resumen
hs-embed-1-mlx-6bit es una conversion comunitaria a 6 bits en formato MLX del modelo de embeddings hindsight-ai/hs-embed-1, realizada por el usuario Tiendat88. Su proposito es ejecutar busqueda semantica y similitud de frases directamente en chips Apple Silicon (Mac) mediante la libreria mlx-embeddings, reduciendo el peso del modelo original de 223 MB a 98 MB.

El modelo base es un encoder ModernBERT orientado a generacion de embeddings de frases, con soporte declarado para ocho idiomas (ingles, espanol, frances, aleman, portugues, japones, coreano y chino) y una ventana de truncado de 512 tokens segun los ejemplos de la model card. La cuantizacion a 6 bits mantiene una correlacion coseno de 0.9888 con los embeddings del modelo original y unas perdidas minimas en las metricas de recuperacion medidas en ingles.

Es relevante para desarrolladores que despliegan pipelines de RAG o busqueda semantica en local sobre Mac sin GPU dedicada, ya que MLX aprovecha la memoria unificada de Apple Silicon. No obstante, se trata de una conversion no oficial con cero descargas y sin verificar en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, segun tags del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | truncado a 512 tokens en los ejemplos y evaluaciones de la model card; maximo nativo no disponible |
| Tipos de cuantizacion | 6 bits en formato MLX (existe tambien una variante 8-bit del mismo autor) |
| Idiomas soportados | ingles, espanol, frances, aleman, portugues, japones, coreano y chino |
| Licencia | MIT |
| Formato de pesos | MLX con safetensors |

## Arquitectura y entrenamiento
La model card identifica el modelo base como ModernBERT, un encoder de tipo transformer disenado para tareas de representacion de texto, pero no aporta detalles sobre la arquitectura interna concreta (numero de capas, dimensiones, atencion lineal o ventana deslizante), ni sobre el proceso de entrenamiento, el volumen de tokens, la composicion del dataset o si se aplico RLHF/DPO o entrenamiento contrastivo. Toda esa informacion remite al repositorio original hindsight-ai/hs-embed-1.

La innovacion tecnica de esta variante es exclusivamente la cuantizacion a 6 bits para el runtime MLX: permite reducir el tamano del repositorio a 98 MB y ejecutar inferencia en memoria unificada de chips Apple. El pooling es de tipo mean pooling (promedio de tokens) y la libreria mlx-embeddings ya lo aplica al devolver `last_hidden_state`, por lo que los embeddings normalizados L2 se obtienen directamente sin capa adicional de proyeccion.

## Capacidades
- Generacion de embeddings de frases y documentos para similitud semantica y busqueda vectorial.
- Similitud de frases (`sentence-similarity`, segun el pipeline declarado).
- Recuperacion de documentos por consulta en ingles con calidad casi identica al original: XQuAD en nDCG@10 de 97.7 frente a 97.9, y SciFact nDCG@10 de 78.3 frente a 78.5.
- Multilingue declarado en ocho idiomas (en, es, fr, de, pt, ja, ko, zh), aunque solo se evaluo en ingles.
- Pensado para ejecucion en local sobre Apple Silicon via mlx-embeddings.
- No se declara soporte de tool calling, function calling, agentes ni vision.

## Casos de uso
- Busqueda semantica en local sobre Mac: indexar articulos o documentacion en un Mac y ejecutar consultas por similitud coseno con 98 MB de pesos en memoria. Adecuado por el despliegue zero-dependency fuera de la nube.
- RAG offline en portatiles Apple: usar los embeddings como etapa de recuperacion en un pipeline RAG que no puede enviar datos a servicios externos, aprovechando los 512 tokens de truncado para chunks de documento.
- Clasificacion y agrupacion de texto: generar embeddings de tickets, correos o comentarios y agruparlos por cluster o entrenar un clasificador ligero encima, dado el soporte multilingue declarado.
- Deduplicacion de contenido: comparar embeddings normalizados de articulos o registros para detectar duplicados o casi-duplicados mediante similitud coseno.
- Recomendacion basada en contenido: calcular la similitud entre un elemento y un catalogo de descripciones para recomendar articulos o documentacion relacionada sin LLM.
- Prototipado y desarrollo en Apple Silicon: validar pipelines de embeddings con mlx-embeddings antes de desplegar la version completa en servidor, usando la variante 6-bit como sustituto ligero de la original de 223 MB.
- Filtros de relevancia en buscadores internos: puntuar pares consulta-documento en preprocesado o reranking rapido, siempre que el contenido quepa en los 512 tokens de truncado.

## Benchmarks y rendimiento

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (hindsight-ai/hs-embed-1) | 223 MB | 97.9 | 78.5 | – |
| Variante 8-bit (Tiendat88/hs-embed-1-mlx-8bit) | 126 MB | 97.9 | 78.2 | 0.9992 |
| Variante 6-bit (este modelo) | 98 MB | 97.7 | 78.3 | 0.9888 |

Notas del autor sobre la evaluacion: XQuAD en se midio con 600 consultas sobre 240 documentos; SciFact con 300 consultas sobre 2.000 documentos muestreados de un fondo de 5.183. Los corpus muestreados elevan las puntuaciones respecto a la ejecucion sobre el corpus completo, por lo que estos resultados no son comparables con clasificaciones publicas. Los textos se truncan a 512 tokens y solo se evaluo en ingles. No hay datos de benchmarks en otros idiomas ni de tareas de generacion.

## Requisitos de hardware
- Peso del repositorio: 0.1 GB (98 MB segun la model card); el numero de parametros no esta verificado y no debe inferirse del tamano de los pesos.
- VRAM/RAM: al ejecutarse con MLX, el modelo reside en la memoria unificada del chip Apple. Con 98 MB de pesos 6-bit el requisito de memoria adicional de los tensores de activaciones es marginal para lotes pequenos, aunque la cifra exacta no esta publicada.
- GPU recomendadas: exclusivamente Apple Silicon (Mac con chip Apple) por el uso de MLX; no dispone de variante CUDA en este repositorio.
- Caber en GPU de consumo: si, en cualquier Mac Apple Silicon en la practica; en GPUs NVIDIA/AMD no es ejecutable sin conversion a otro runtime como llama.cpp u Ollama, no disponible en la informacion.
- Opciones de despliegue: mlx-embeddings con MLX (unico runtime documentado). vLLM, llama.cpp, Ollama y TGI no aplican por el formato MLX.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Calidad (XQuAD en / SciFact nDCG@10) | Licencia | Runtime |
|---|---|---|---|---|---|
| hs-embed-1-mlx-6bit (este modelo) | 98 MB | truncado 512 tokens | 97.7 / 78.3 | MIT | MLX (Apple Silicon) |
| hindsight-ai/hs-embed-1 (original) | 223 MB | truncado 512 tokens en las pruebas | 97.9 / 78.5 | MIT | Transformers u otros |
| Tiendat88/hs-embed-1-mlx-8bit | 126 MB | truncado 512 tokens | 97.9 / 78.2 | no disponible en la informacion | MLX (Apple Silicon) |

La variante 8-bit es ligeramente fiel al original (coseno 0.9992 frente a 0.9888), mientras que la 6-bit sacrifica 28 MB adicionales de peso a cambio de una perdida pequena de fidelidad. Otros modelos comparables de ModernBERT para embeddings no se han identificado en la informacion proporcionada.

## Limitaciones y advertencias
- Conversion comunitaria no oficial: la propia model card indica que no esta afiliada a los autores originales.
- Evaluacion limitada: solo se midio en ingles y con corpus muestreados; no hay evidencia publicada de calidad en espanol ni en el resto de idiomas declarados.
- Ventana de 512 tokens: los textos mas largos se truncan, lo que puede degradar la recuperacion en documentos extensos.
- Exclusivo para Apple Silicon: al estar en formato MLX, no se ejecuta en GPUs NVIDIA/AMD sin conversion adicional, no disponible.
- Riesgo de alucinacion y sesgos: no aplica directamente en un encoder de embeddings, pero los sesgos del modelo original no se han documentado en esta repo; consultar la model card de hindsight-ai/hs-embed-1.
- Uso comercial permitido bajo licencia MIT, sujeta a las condiciones de la licencia del modelo base.
- En el momento de la ficha el repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria del resultado de la cuantizacion.
- El num�ero de parametros no esta verificado en el repositorio; no debe deducirse del tamano del archivo de pesos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Tiendat88/hs-embed-1-mlx-6bit
- Modelo base: https://huggingface.co/hindsight-ai/hs-embed-1
- Variante 8-bit del mismo autor: https://huggingface.co/Tiendat88/hs-embed-1-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
