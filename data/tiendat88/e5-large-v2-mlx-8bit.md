# Tiendat88/e5-large-v2-mlx-8bit

## Resumen

e5-large-v2-mlx-8bit es una conversion comunitaria del modelo de embeddings intfloat/e5-large-v2 al formato MLX con cuantizacion de 8 bits, publicada por el usuario Tiendat88. El modelo base es un transformer de tipo BERT orientado a similitud semantica de frases (sentence-similarity), que integra en un unico checkpoint las capacidades de generacion de embeddings de E5-large y E5-base. La conversion reduce el tamano del repositorio a 356 MB (0.4 GB en disco) frente a los 1.34 GB del original.

El modelo resuelve la necesidad de ejecutar busqueda semantica y recuperacion de informacion sobre hardware Apple Silicon (chips M) sin depender de estaciones con GPU dedicada, empleando la libreria mlx-embeddings. Segun la model card, la perdida de calidad frente al original es minima: XQuAD en nDCG@10 pasa de 98.5 a 98.4 y SciFact de 81.2 a 81.3, con una similitud coseno media de 1.0000 respecto al modelo original.

Es relevante ahora porque permite desplegar un modelo de embeddings de 512 tokens de contexto directamente en portatiles Mac con recursos limitados, manteniendo el rendimiento del modelo original en ingles y una licencia MIT permisiva. Se trata de una conversion comunitaria no afiliada a los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (modelo de embeddings, sentence-similarity) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (truncado en la implementacion de referencia y en la evaluacion) |
| Tipos de cuantizacion | 8 bits (formato MLX); existe una version comunitaria de 6 bits publicada por el mismo autor |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | MLX con safetensors (libreria `mlx-embeddings`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base intfloat/e5-large-v2: un transformer de codificador tipo BERT que produce embeddings de secuencia mediante mean pooling (promedio de los token embeddings con mascara de atencion), normalizados con norma L2. La model card del modelo cuantizado no detalla datos de entrenamiento propios: no se especifica el numero de tokens, la composicion del dataset ni si hubo RLHF, DPO o entrenamiento contrastivo. La conversion a MLX 8 bits es una cuantizacion post-entrenamiento realizada por la comunidad, no un reentrenamiento.

La unica innovacion tecnica documentada es la propia cuantizacion a 8 bits para ejecucion en Apple Silicon mediante MLX. La implementacion de referencia usa padding por la derecha, atencion con mascarilla y truncado a 512 tokens, y aplica prefijos "query:" y "passage:" a las entradas, convencion heredada de la familia E5.

## Capacidades

- Generacion de embeddings de frases y pasajes para similitud semantica (pipeline `sentence-similarity`).
- Busqueda semantica y recuperacion de informacion (retrieval) en textos en ingles.
- Calculo de similitud coseno entre consultas y documentos, con normalizacion L2 incluida en el codigo de referencia.
- Pooling por media de tokens con mascara de atencion, tal como requiere la familia E5.
- Soporte de prefijos "query:" y "passage:" para tareas asimetricas de recuperacion.
- No dispone de generacion de texto, tool calling, function calling, vision, audio ni modo de razonamiento; es un modelo encoder orientado exclusivamente a embeddings.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica local en Mac: indexar documentos y consultar con similitud coseno directamente en Apple Silicon usando mlx-embeddings, evitando servidores con GPU.
- Recuperacion aumentada en aplicaciones de escritorio: generar embeddings de chunks para un RAG pequeno en ingles que se ejecute offline en un portatil.
- Deduplicacion y agrupacion de documentos: calcular la similitud coseno entre pares de textos y detectar duplicados o clusters tematicos en lotes.
- Clasificacion zero-shot ligera: usar el embedding de consultas etiquetadas como prototipos y asignar la clase mas cercana por similitud.
- Motores de recomendacion de contenido textual: puntuar articulos o titulos por cercania semantica a los intereses del usuario.
- Filtrado de FAQs y soporte: emparejar preguntas de usuarios con respuestas predefinidas en ingles mediante una simple multiplicacion de matrices.

## Benchmarks y rendimiento

La model card proporciona unicamente dos metricas de recuperacion, comparadas con el modelo original y con la variante comunitaria de 6 bits:

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| e5-large-v2 original | 1.34 GB | 98.5 | 81.2 | – |
| e5-large-v2-mlx-8bit | 356 MB | 98.4 | 81.3 | 1.0000 |
| e5-large-v2-mlx-6bit | 273 MB | 98.4 | 81.5 | 0.9992 |

Notas de la evaluacion segun el autor: XQuAD en se midio sobre 600 consultas y 240 pasajes; SciFact sobre 300 consultas y una muestra de 2.000 abstracts de un corpus de 5.183, por lo que los resultados de SciFact no son comparables con los leaderboards oficiales. Los textos se truncaron a 512 tokens y solo se evaluo en ingles.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican al tipo de tarea de este modelo.

## Requisitos de hardware

- Modelo disenado para Apple Silicon mediante MLX; el peso del repositorio es de 0.4 GB y el de la cuantizacion 8 bits es de 356 MB.
- No es ejecutable de forma nativa con CUDA, vLLM, TGI, llama.cpp ni Ollama, ya que el formato de pesos es MLX.
- Cabe en cualquier Mac con chip Apple (M1 o superior) con margen amplio de memoria unificada; no se han publicado cifras exactas de VRAM ni de memoria unificada requerida.
- Libreria de despliegue recomendada: `mlx-embeddings` (instalacion via `pip install mlx-embeddings`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | XQuAD en nDCG@10 | SciFact nDCG@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| intfloat/e5-large-v2 (original) | 1.34 GB | no especificado en esta ficha | 98.5 | 81.2 | MIT | Hugging Face, formato safetensors estandar |
| Tiendat88/e5-large-v2-mlx-8bit | 356 MB | 512 tokens (truncado en evaluacion) | 98.4 | 81.3 | MIT | Hugging Face, formato MLX |
| Tiendat88/e5-large-v2-mlx-6bit | 273 MB | 512 tokens (truncado en evaluacion) | 98.4 | 81.5 | MIT | Hugging Face, formato MLX |

No se dispone de comparativas con modelos de embedding de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; hereda los sesgos del modelo base intfloat/e5-large-v2, cuyos detalles no se recogen aqui.
- Risco de degradacion semantica por cuantizacion: la model card reporta coseno 1.0000 con el original, pero no se han publicado analisis de robustez ante entradas fuera de distribucion.
- Limitacion de idioma: el modelo solo se ha evaluado en ingles; los embeddings en otros idiomas no estan soportados oficialmente.
- Limitacion de contexto: 512 tokens; textos mas largos se truncan, lo que puede perder informacion relevante.
- Requiere prefijos "query:" / "passage:" para emular el uso asimetrico de E5; omitirlos puede degradar los resultados de recuperacion.
- Es una conversion comunitaria no afiliada a los autores originales; no existe garantia de mantenimiento ni de soporte.
- Dependencia exclusiva de MLX: no funciona con los stacks habituales de produccion con CUDA (vLLM, TGI, llama.cpp, Ollama).
- Licencia MIT permisiva para uso comercial, pero al ser derivada del modelo original conviene revisar los terminos y la atribucion indicados en la model card de intfloat/e5-large-v2.
- No debe usarse para generacion de texto, agentes ni tareas de razonamiento: su unico output util son vectores de embedding.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/e5-large-v2-mlx-8bit
- Modelo base: https://huggingface.co/intfloat/e5-large-v2
- Variante 6 bits: https://huggingface.co/Tiendat88/e5-large-v2-mlx-6bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
