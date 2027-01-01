# Tiendat88/S-PubMedBert-MedQuAD-mlx-8bit

## Resumen

S-PubMedBert-MedQuAD-mlx-8bit es una conversión comunitaria cuantizada a 8 bits en formato MLX del modelo de embeddings TimKond/S-PubMedBert-MedQuAD, publicado por el usuario Tiendat88. Su propósito es ejecutar búsqueda semántica de texto en equipos con chip Apple Silicon mediante la librería mlx-embeddings, reduciendo el peso del repositorio a 116 MB frente a los 438 MB del original. La tarea principal es la generación de embeddings de frases (pipeline sentence-similarity) para recuperación de información, con foco en el corpus médico MedQuAD.

El modelo está pensado para desarrolladores que quieran integrar búsqueda vectorial local en macOS sin depender de GPU dedicadas ni de servicios en la nube. Está etiquetado únicamente en inglés y hereda la licencia MIT del modelo base. Al tratarse de una conversión cuantizada de la comunidad, no está afiliada a los autores originales.

Su relevancia es limitada pero concreta: permite validar pipelines de recuperación en Apple Silicon con una huella de memoria muy reducida, aunque el propio autor advierte de que el modelo base rinde de forma discreta en recuperación general (en torno a 41-42 sobre 100 en los conjuntos que reporta) porque fue entrenado específicamente para preguntas y respuestas médicas del corpus MedQuAD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (base_model: TimKond/S-PubMedBert-MedQuAD), encoder de embeddings con mean pooling |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (truncado en la tokenizacion de ejemplo) |
| Tipos de cuantizacion | 8 bits en formato MLX (existe tambien una version comunitaria en 6 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors en MLX (libreria mlx, repositorio de 0,1 GB / 116 MB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 8 bits de un BERT orientado a embeddings de frases y basado en PubMedBERT, adaptado al dominio medico del corpus MedQuAD. La arquitectura subyacente es un transformer bidireccional tipo BERT con pooling por media de tokens (mean pooling) sobre la ultima capa oculta, seguido de normalizacion L2 para obtener vectores comparables por producto escalar. La tokenizacion de ejemplo trunca a 512 tokens, coherente con la longitud de contexto tipica de BERT base.

No se dispone de detalles propios de entrenamiento, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO, ni en la informacion proporcionada ni en la model card: la card remite a la ficha del modelo original para los detalles de entrenamiento, limitaciones y cita. La innovacion tecnica destacable de esta version es la cuantizacion a 8 bits en MLX, que reduce el tamano a 116 MB manteniendo una similitud coseno de 0,9997 con el modelo original.

## Capacidades

- Generacion de embeddings de frases y documentos para busqueda semantica y similitud textual.
- Recuperacion de informacion en ingles orientada al dominio medico (entrenado sobre MedQuAD).
- Pooling por media de tokens con normalizacion L2, adecuado para ranking por similitud coseno.
- Ejecucion local en Apple Silicon mediante MLX y mlx-embeddings.
- No soporta generacion de texto, tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales: es un encoder de embeddings, no un modelo generativo.
- Capacidades multilingues no disponibles: solo se ha evaluado y etiquetado en ingles.

## Casos de uso

- Busqueda semantica local de documentacion medica en macOS: indexar un corpus de articulos o notas clinicas y consultar por similitud semantica, aprovechando los 116 MB de huella y el backend MLX para inferencia en chip Apple.
- Recuperacion sobre un FAQ medico tipo MedQuAD: dado el entrenamiento en preguntas y respuestas medicas de este corpus, encaja en motores de busqueda de preguntas frecuentes clinicas.
- Prototipado rapido en portatiles Apple Silicon: validar pipelines de RAG o de reranking vectorial sin GPU dedicada ni conexion a la nube.
- Clasificacion y deduplicacion de documentos por similitud: obtener embeddings de frases cortas y agrupar o filtrar documentos casi duplicados por coseno.
- Integracion en aplicaciones de escritorio/Mac: servir busqueda semantica embebida mediante mlx-embeddings en una app local sin infraestructura de servidores.
- Evaluacion de cuantizacion: usar esta version y la de 6 bits como referencia para medir el impacto de la cuantizacion MLX sobre calidad de recuperacion en un corpus propio.

## Benchmarks y rendimiento

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (TimKond/S-PubMedBert-MedQuAD) | 438 MB | 42,0 | 40,6 | – |
| 8 bits (este modelo) | 116 MB | 41,8 | 40,7 | 0,9997 |
| 6 bits (version comunitaria) | 89 MB | 42,1 | 40,4 | 0,9963 |

Notas de los benchmarks reportados por el autor: XQuAD en con 600 consultas sobre 240 documentos; SciFact con 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183 (los corpus muestreados dan puntuaciones mas altas que el corpus completo, por lo que no son comparables con leaderboards); textos truncados a 512 tokens; solo se midio ingles.

## Requisitos de hardware

- El repositorio pesa 116 MB (0,1 GB), por lo que la VRAM/unified memory necesaria para cargar los pesos es del orden de decenas o cientos de MB; el dato exacto de VRAM no esta disponible.
- Pensado para equipos con chip Apple Silicon (M1, M2, M3, M4 y equivalentes) mediante MLX; no esta orientado a GPU NVIDIA/AMD.
- Cabe con holgura en cualquier Mac con Apple Silicon, incluidos modelos con memoria unificada de 8 GB o inferior.
- Despliegue mediante la libreria mlx y mlx-embeddings (`pip install mlx-embeddings`), con tokenizador de transformers. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Formato | Rendimiento de recuperacion | Disponibilidad |
|---|---|---|---|---|---|---|
| S-PubMedBert-MedQuAD-mlx-8bit (este) | 116 MB | 512 tokens | MIT | MLX safetensors 8 bits | XQuAD en 41,8 / SciFact 40,7 | Hugging Face, backend MLX (Apple) |
| S-PubMedBert-MedQuAD-mlx-6bit | 89 MB | 512 tokens | MIT | MLX safetensors 6 bits | XQuAD en 42,1 / SciFact 40,4 | Hugging Face, backend MLX (Apple) |
| TimKond/S-PubMedBert-MedQuAD (original) | 438 MB | 512 tokens | MIT | safetensors sin cuantizar | XQuAD en 42,0 / SciFact 40,6 | Hugging Face |
| Tiendat88/pubmedbert-base-embeddings-mlx-8bit | No disponible | No disponible | No disponible | MLX 8 bits | Recomendado por el autor para busqueda biomedica general | Hugging Face |

## Limitaciones y advertencias

- Rendimiento bajo en recuperacion general: el propio autor senala puntuaciones de ~41-42 sobre 100 en los conjuntos reportados y recomienda otro modelo (pubmedbert-base-embeddings) para busqueda biomedica general, ya que este fue entrenado para preguntas y respuestas de MedQuAD.
- Solo ingles: no hay capacidades multilingues ni evaluacion fuera del ingles.
- Longitud maxima de 512 tokens: documentos mas largos se truncan, lo que degrada la representacion de textos extensos.
- Las metricas provienen de corpus muestreados (SciFact con 2.000 de 5.183 documentos) y no son comparables con leaderboards.
- Conversión comunitaria no oficial: no está afiliada a los autores originales; para detalles de entrenamiento, sesgos y limites hay que consultar la ficha del modelo base.
- La cuantizacion a 8 bits introduce una ligera deriva (coseno 0,9997 con el original); efectos sobre dominios no evaluados son desconocidos.
- Licencia MIT: permite uso comercial, con la obligacion de mantener el aviso de copyright y la licencia.
- Riesgo de alucinacion no aplica como tal a un encoder de embeddings, pero si la recuperacion devuelve fragmentos irrelevantes si se usa fuera del dominio médico para el que fue entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/S-PubMedBert-MedQuAD-mlx-8bit
- Modelo base original: https://huggingface.co/TimKond/S-PubMedBert-MedQuAD
- Version comunitaria en 6 bits: https://huggingface.co/Tiendat88/S-PubMedBert-MedQuAD-mlx-6bit
- Alternativa recomendada para busqueda biomedica general: https://huggingface.co/Tiendat88/pubmedbert-base-embeddings-mlx-8bit
- Libreria de inferencia: https://github.com/Blaizzy/mlx-embeddings
