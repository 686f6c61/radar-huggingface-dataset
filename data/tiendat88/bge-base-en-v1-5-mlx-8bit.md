# Tiendat88/bge-base-en-v1.5-mlx-8bit

## Resumen

`Tiendat88/bge-base-en-v1.5-mlx-8bit` es una cuantizacion a 8 bits en formato MLX del modelo de embeddings `BAAI/bge-base-en-v1.5`, orientada a busqueda semantica en Apple silicon (Mac con chip de Apple). Lo publica el usuario Tiendat88 como conversion comunitaria y no esta afiliado a los autores originales del modelo base. El modelo resuelve el problema de generar representaciones vectoriales densas para recuperacion de texto por similitud semantica (pipeline `sentence-similarity`).

La arquitectura subyacente es BERT tipo encoder, con una longitud de contexto de 512 tokens segun la propia model card. La cuantizacion reduce el peso del repositorio a 116 MB (0,1 GB), aproximadamente un cuarto del original de 438 MB, con una similitud coseno de 0,9999 frente a la version sin cuantizar y practicamente sin perdida en las metricas de recuperacion reportadas.

Es relevante para desarrolladores que quieran ejecutar busqueda semantica local en Mac sin depender de la nube, integrandolo mediante la libreria `mlx-embeddings`. Al ser una conversion comunitaria con 0 descargas y 0 likes en el momento de la consulta, debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder, modelo de embeddings) |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en los textos evaluados) |
| Tipos de cuantizacion | 8-bit (existe tambien una variante 6-bit) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (misma que el modelo original) |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx / mlx-embeddings |
| Tamano del repositorio | 0,1 GB (116 MB) |
| Modelo base | BAAI/bge-base-en-v1.5 |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de `BAAI/bge-base-en-v1.5`, que emplea una arquitectura BERT de tipo encoder para producir embeddings de frases y pasajes. La conversion a 8 bits se ha realizado en formato MLX para su ejecucion en Apple silicon. No se dispone de informacion detallada sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni sobre si se aplico RLHF o DPO; esos detalles remiten al modelo original `BAAI/bge-base-en-v1.5`.

Un detalle tecnico importante documentado por el autor es que el modelo emplea el vector del token CLS (primera posicion) como embedding de la frase. No debe usarse el atributo `text_embeds` de la libreria, que aplica mean-pooling sobre esta arquitectura. En el ejemplo de uso se normalizan los vectores con norma L2 y se aplica el prefijo `"Represent this sentence for searching relevant passages: "` a las consultas, conforme a las convenciones de la familia BGE.

## Capacidades

- Generacion de embeddings densos de texto para similitud semantica y recuperacion.
- Busqueda semantica de pasajes a partir de consultas en lenguaje natural.
- Extraccion de representaciones mediante el token CLS, con normalizacion L2.
- Ejecucion local en Apple silicon mediante MLX.
- Solo idioma ingles.
- No dispone de generacion de texto, razonamiento, codigo ni capacidades multimodales: es un modelo puramente de embeddings.
- No soporta tool calling ni agentes.

## Casos de uso

- Busqueda semantica local en Mac: indexar documentos y consultarlos por significado sin conexion a la nube, aprovechando la cuantizacion de 116 MB para reducir huella en disco y memoria.
- Recuperacion aumentada en aplicaciones de escritorio: servir como bloque de recuperacion en un pipeline RAG ejecutado en Apple silicon, dado que trunca textos a 512 tokens por fragmento.
- Sistemas de preguntas y respuestas sobre corpus en ingles: usar los vectores CLS normalizados para calcular la similitud coseno entre pregunta y pasajes, como muestra el ejemplo de la model card.
- Deduplicacion y agrupacion de documentos por similitud: comparar embeddings de titulos o resumenes para detectar contenido duplicado o relacionados.
- Recomendacion de contenido y articulos: obtension de embeddings de usuarios y elementos para ranking por proximidad semantica.
- Prototipado rapido de motores de busqueda en entornos locales: la API sencilla de `mlx-embeddings` permite probar indexacion y consultas en minutos sin infraestructura de GPU externa.

## Benchmarks y rendimiento

Los resultados reportados por el autor son metricas de recuperacion (nDCG@10) en validacion en ingles. Conviene senalar que el conjunto SciFact evaluado es una muestra de 2.000 resumenes de un corpus de 5.183, por lo que los valores no son comparables con tablas de ranking publicas.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Similitud coseno con el original |
|---|---|---|---|---|
| BGE-base-en-v1.5 original | 438 MB | 96,1 | 82,5 | – |
| BGE-base-en-v1.5 MLX 8-bit | 116 MB | 96,1 | 82,6 | 0,9999 |
| BGE-base-en-v1.5 MLX 6-bit | 89 MB | 96,2 | 82,0 | 0,9986 |

No se han publicado resultados de benchmarks como MMLU, HumanEval o GSM8K, que no aplican a un modelo de embeddings. Tampoco hay datos de latencia o throughput publicados.

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio ocupa 116 MB; la huella de inferencia depende del tamano del lote y de la longitud de los textos (hasta 512 tokens), pero no se han publicado cifras concretas.
- GPU recomendadas: no hay recomendaciones especificas; el modelo esta optimizado para Apple silicon mediante MLX.
- Cabe en equipos de consumo: si, especialmente en Mac con chip Apple; no consta prueba en GPU CUDA convencionales, dado que el formato MLX es el soportado.
- Opciones de despliegue: `mlx-embeddings` con `mlx.core`; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/bge-base-en-v1.5-mlx-8bit | no disponible | 512 tokens | XQuAD en 96,1; SciFact 82,6 | MIT | HF, MLX |
| BAAI/bge-base-en-v1.5 (original) | no disponible | 512 tokens | XQuAD en 96,1; SciFact 82,5 | MIT | HF |
| Tiendat88/bge-base-en-v1.5-mlx-6bit | no disponible | 512 tokens | XQuAD en 96,2; SciFact 82,0 | MIT | HF, MLX |

No se dispone de datos suficientes para comparar con otros modelos de embeddings ajenos a la familia BGE.

## Limitaciones y advertencias

- Conversion comunitaria no afiliada a los autores originales; con 0 descargas y 0 likes, no existe validacion externa.
- Solo ingles: no se recomienda para recuperacion en castellano u otros idiomas.
- Contexto limitado a 512 tokens: los textos mas largos se truncan, lo que puede degradar la calidad en pasajes extensos.
- Riesgo de alucinacion: al ser un modelo de embeddings no genera texto, pero la recuperacion puede devolver pasajes poco relevantes si la similitud coseno se interpreta como veracidad.
- Efecto de cuantizacion 8-bit: muy bajo frente al original (coseno 0,9999), aunque existe una perdida marginal no medida en dominios especificos.
- Uso obligado del vector CLS: emplear `text_embeds` (mean-pooling) de la libreria produce embeddings incorrectos.
- Restricciones de licencia: MIT, permisiva para uso comercial, sujeta a los terminos del modelo base.
- Dependencia de Apple silicon y MLX; no esta verificado su funcionamiento en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/bge-base-en-v1.5-mlx-8bit
- Modelo base original: https://huggingface.co/BAAI/bge-base-en-v1.5
- Variante 6-bit: https://huggingface.co/Tiendat88/bge-base-en-v1.5-mlx-6bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
