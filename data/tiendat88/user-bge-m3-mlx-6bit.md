# Tiendat88/USER-bge-m3-mlx-6bit

## Resumen

USER-bge-m3-mlx-6bit es una cuantizacion de 6 bits en formato MLX del modelo de embeddings deepvk/USER-bge-m3, orientada a busqueda semantica en espanol sobre hardware de Apple (Apple silicon). La conversion la mantiene el usuario Tiendat88 y no tiene vinculacion con los autores originales. El resultado ocupa 292 MB, frente a los 1.44 GB del modelo original, lo que reduce el espacio de almacenamiento y la memoria necesaria en un factor de aproximadamente 5.

Se distribuye como libreria `mlx` con pesos safetensors y tarea `sentence-similarity`. El uso previsto es generar embeddings de frases o documentos y compararlos por similitud coseno para recuperacion de informacion en ruso y, potencialmente, en otros idiomas. Por ahora no registra descargas ni valoraciones en Hugging Face, y la unica evaluacion publicada se limita al idioma ruso.

La relevancia practica es la de un caso de cuantizacion extrema: de acuerdo con la model card del autor, la perdida de calidad frente al original es minima (nDCG@10 de 95.5 en XQuAD ru y 91.7 en RuBQ, frente a 95.5 y 91.8 del original) con un coseno medio de 0.9961 respecto a los embeddings originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los tags de Hugging Face indican xlm-roberta; el uso documentado es de codificador de frases tipo BERT/RoBERTa) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no debe inferirse del tamano de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como dato de la model card; los ejemplos y la evaluacion utilizan `max_length=512` |
| Tipos de cuantizacion | 6 bits en formato MLX (existe tambien una variante de 8 bits del mismo autor) |
| Idiomas soportados | ruso (tag de idioma y evaluacion declarada); el modelo base deepvk/USER-bge-m3 no detalla aqui su cobertura completa |
| Licencia | apache-2.0 (la misma que el modelo original) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), tamano de repositorio 0.3 GB |
| Dimension de embedding | no disponible |
| Tarea (pipeline) | sentence-similarity |

## Arquitectura y entrenamiento

No se dispone de informacion sobre el entrenamiento del modelo original deepvk/USER-bge-m3 en la informacion proporcionada: no se detallan volumen de tokens, composicion del corpus, ni si se aplico RLHF, DPO u otra fase de ajuste. Los tags del repositorio apuntan a una arquitectura de la familia xlm-roberta, coherente con un codificador tipo transformer con pooling de token CLS.

La model card documenta un detalle tecnico importante de uso: el modelo emplea el vector del primer token (CLS) como embedding, con normalizacion L2 posterior. El codigo de ejemplo advierte de que no debe usarse la utilidad `text_embeds` de la libreria mlx-embeddings, porque esta aplica mean-pooling y, segun el autor, no corresponde a esta arquitectura. Ademas, la cuantizacion a 6 bits en MLX es una conversion comunitaria que se evalua por coseno frente al original (0.9961) y por nDCG en dos conjuntos rusos, no por reentrenamiento.

## Capacidades

- Generacion de embeddings de frases, parrafos y documentos para busqueda semantica y similitud textual.
- Recuperacion de informacion (retrieval) en ruso, evaluada en XQuAD ru y RuBQ.
- Ejecucion local en Apple silicon mediante MLX y la libreria mlx-embeddings.
- Compatibilidad con el ecosistema `transformers` para la carga del tokenizador (AutoTokenizer).
- No se documenta generacion de texto, razonamiento generativo, codigo, matematicas, vision, audio ni tool calling: el modelo es de similitud de frases, no de chat.
- No se documenta modo de razonamiento ni etiquetas think.
- Idiomas: unicamente el ruso aparece como idioma declarado y evaluado.

## Casos de uso

- Busqueda semantica local en Mac: indexar una biblioteca documental y recuperar fragmentos relevantes calculando similitud coseno entre embeddings, sin enviar los textos a un servicio externo.
- Aplicacion de escritorio con embeddings de 292 MB: un editor, correo o gestor de notas puede integrar la busqueda por significado y distribuirse con el modelo incluido, dado el tamano reducido.
- Atencion al cliente en ruso: clasificar consultas entrantes por intencion y emparejarlas con respuestas o entradas de FAQ ya almacenadas en la base de conocimiento.
- Deduplicacion y agrupacion de contenido: detectar noticias, productos o tickets repetidos comparando embeddings con un umbral de coseno.
- Recuperacion aumentada (RAG) en entornos ofimaticos: generar embeddings de los fragmentos indexados y usarlos como primera etapa de filtrado antes de pasar el contexto a un modelo generador.
- Clustering de corpus en investigacion: agrupar encuestas abiertas o reclamaciones por similitud de tema para analisis exploratorio sin infraestructura de GPU dedicada.
- Filtrado de entradas en sistemas de moderacion de comunidades en ruso: marcar mensajes semanticamente cercanos a patrones ya revisados.

## Benchmarks y rendimiento

Datos de la model card del autor (solo ruso, textos truncados a 512 tokens; RuBQ sobre un subconjunto de 2.000 documentos de 56.826, por lo que los resultados no son comparables con tablas de liderazgo):

| Modelo | Tamano | XQuAD ru nDCG@10 | RuBQ nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original deepvk/USER-bge-m3 | 1.44 GB | 95.5 | 91.8 | – |
| Version MLX 8 bits | 382 MB | 95.5 | 91.7 | 0.9997 |
| Esta version MLX 6 bits | 292 MB | 95.5 | 91.7 | 0.9961 |

XQuAD ru se midio con 600 consultas sobre 240 documentos. No se publican resultados de MMLU, HumanEval, GSM8K ni de benchmarks multilingues.

## Requisitos de hardware

- Almacenamiento: 0.3 GB de repositorio y 292 MB de pesos apuntados en la model card.
- Memoria: no disponible como cifra oficial; el modelo debe cargarse en formato MLX, con dequantizacion a float32 al generar los embeddings en el ejemplo de la model card.
- Hardware objetivo: Apple silicon (chip de Apple). No se documenta soporte de GPU NVIDIA ni CUDA.
- No se indica si cabe en GPU consumer, aunque por tamano de pesos entra en practicamente cualquier memoria de GPU; esa conclusion es una estimacion de orden de magnitud y no un dato publicado.
- Despliegue: libreria `mlx-embeddings` (pip install mlx-embeddings) y tokenizador de `transformers`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto usado en evaluacion | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/USER-bge-m3-mlx-6bit | 292 MB | 512 tokens | XQuAD ru 95.5, RuBQ 91.7 | apache-2.0 | Comunitaria, MLX |
| Tiendat88/USER-bge-m3-mlx-8bit | 382 MB | 512 tokens | XQuAD ru 95.5, RuBQ 91.7 | apache-2.0 | Comunitaria, MLX |
| deepvk/USER-bge-m3 | 1.44 GB | 512 tokens | XQuAD ru 95.5, RuBQ 91.8 | apache-2.0 | Original del autor |

No se dispone de otros modelos comparables en la informacion proporcionada. La unica diferencia medible entre las tres variantes es el tamano y el coseno frente al original: no se observa perdida de nDCG al pasar de 8 a 6 bits en los conjuntos evaluados.

## Limitaciones y advertencias

- Solo se ha medido ruso; no hay evidencia de calidad multilingue en esta version ni se declare mas de un idioma.
- Las evaluaciones usan corpus reducidos (240 documentos en XQuAD ru y un subconjunto de 2.000 en RuBQ), de modo que los valores no son comparables con rankings sobre corpus completos.
- El pool de embeddings debe hacerse con el token CLS, no con mean-pooling; usar `text_embeds` de la libreria produce representaciones distintas de las evaluadas.
- La conversion es comunitaria y no esta afiliada a los autores originales; conviene verificar la trazabilidad de la cuantizacion antes de usarla en produccion.
- No hay descargas ni valoraciones registradas, por lo que la adopcion y el soporte de la comunidad son nulos por el momento.
- El recuento de parametros de Hugging Face no esta verificado y no debe usarse para calcular memoria.
- Al ser un modelo de embeddings y no generativo, no sirve para tareas de conversacion, razonamiento o generacion: requiere emparejarse con un modelo generador si se usa en un pipeline de RAG.
- En textos de mas de 512 tokens el ejemplo indicado los trunca, con la perdida de informacion que ello implica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/USER-bge-m3-mlx-6bit
- Modelo base original: https://huggingface.co/deepvk/USER-bge-m3
- Variante de 8 bits del mismo autor: https://huggingface.co/Tiendat88/USER-bge-m3-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
