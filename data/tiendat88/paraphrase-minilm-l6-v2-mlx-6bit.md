# Tiendat88/paraphrase-MiniLM-L6-v2-mlx-6bit

## Resumen

`Tiendat88/paraphrase-MiniLM-L6-v2-mlx-6bit` es una conversion comunitaria a formato MLX con cuantizacion de 6 bits del modelo de embeddings `sentence-transformers/paraphrase-MiniLM-L6-v2`, orientada a busqueda semantica en equipos con chips Apple Silicon mediante la libreria `mlx-embeddings`. El modelo original es un transformer BERT de tipo MiniLM disenado para similitud entre frases, y esta variante reduce el peso del repositorio a unos 19 MB frente a los 91 MB del original.

La relevancia de esta version radica en su tamano reducido (menos de 20 MB) combinado con una degradacion minima de calidad: el autor reporta una similitud coseno de 0.9953 entre los embeddings de esta version y los del modelo original, y cifras de recuperacion practicamente identicas en los benchmarks evaluados. Es una pieza util para ejecutar recuperacion semantica o deduplicacion de texto enteramente en local en macOS sin depender de servicios externos.

Se trata de una conversion no oficial, no afiliada a los autores originales, publicada con licencia Apache 2.0 y con soporte exclusivo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MiniLM), encoder de embeddings |
| Parametros totales | no disponible (el recuento de parametros del repo figura sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (la model card indica que el original fija 128 tokens; las metricas se midieron a 512) |
| Tipos de cuantizacion | 6 bits (MLX); existe tambien una variante de 8 bits del mismo autor |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion MLX de 6 bits de `sentence-transformers/paraphrase-MiniLM-L6-v2`, un encoder transformer de la familia MiniLM entrenado para similitud de frases. El procedimiento de embeddings emplea mean pooling sobre los estados ocultos del ultimo nivel, ponderado por la mascara de atencion, seguido de normalizacion L2 para obtener vectores unitarios comparables mediante producto escalar o similitud coseno.

No se dispone de informacion propia sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en esta ficha; el autor remite a la model card del modelo original para los detalles de entrenamiento, limitaciones y citacion. La innovacion de esta variante es exclusivamente la cuantizacion de 6 bits con MLX, que reduce el tamano a unos 19 MB manteniendo una similitud coseno de 0.9953 con los embeddings del original y un rendimiento en recuperacion practicamente equivalente (XQuAD en nDCG@10 de 90.2 frente a 90.1 del original).

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion.
- Busqueda semantica y comparacion de documentos mediante similitud coseno.
- Deduplicacion y agrupamiento de textos por significado.
- Ejecucion local en Apple Silicon con la libreria MLX (`mlx-embeddings`).
- Pooling de tipo mean pooling con normalizacion L2 integrada en el flujo de uso documentado.
- Soporte exclusivo de ingles.
- Sin soporte de tool calling, agentes, vision, audio ni modo de razonamiento (no es un modelo generativo).

## Casos de uso

- Busqueda semantica local en aplicaciones de escritorio para macOS: el modelo indexa frases y responde a consultas por similitud coseno enteramente en el dispositivo, sin enviar datos a la nube, gracias a su tamano de 19 MB y a la ejecucion nativa con MLX.
- Deduplicacion de registros en pipelines de datos: comparar embeddings de titulos o descripciones para detectar entradas repetidas o casi identicas antes de cargarlas en una base de datos.
- Clasificacion de tickets o correos por similitud con frases plantilla: asignar una categoria comparando el embedding del mensaje con las de cada categoria, con latencia muy baja por el reducido coste de computo.
- Motor de recomendacion de contenido basado en frases cortas: calcular similitud entre descripciones breves de articulos o productos para ordenar recomendaciones.
- Filtrado y recuperacion en asistentes de conocimiento interno: combinar el modelo con un indice vectorial para recuperar los fragmentos mas relevantes ante consultas en ingles.
- Experimentacion academica y prototipado en investigacion sobre NLP: reproducir pipelines de similitud de frases en equipos Apple sin infraestructura GPU, con un modelo de menos de 20 MB facil de distribuir.

## Benchmarks y rendimiento

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Similitud coseno con el original |
|---|---|---|---|---|
| Original | 91 MB | 90.1 | 61.3 | – |
| 8-bit (mismo autor) | 24 MB | 90.2 | 61.8 | 0.9997 |
| 6-bit (este modelo) | 19 MB | 90.2 | 61.4 | 0.9953 |

Notas del autor: XQuAD en mide 600 consultas sobre 240 documentos; SciFact mide 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183. Los corpora muestreados producen puntuaciones mas altas que el corpus completo, por lo que los resultados no son comparables con tablas de clasificacion publicas. Los textos se truncaron a 512 tokens y solo se evaluo ingles.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 19 MB en disco, por lo que la huella en memoria del modelo es muy reducida.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y superiores) con soporte de MLX; no esta orientado a GPU NVIDIA.
- Compatibilidad con GPU de consumo: si, en cualquier Mac con chip Apple Silicon; no aplica a RTX 4090 u otras GPU dedicadas, al requerir el backend MLX.
- Opciones de despliegue: `mlx-embeddings` (libreria documentada por el autor), mediante `pip install mlx-embeddings`; no se mencionan conversiones a GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Backend | Rendimiento |
|---|---|---|---|---|---|
| Este modelo (MLX 6-bit) | 19 MB | 512 tokens (original fija 128) | Apache 2.0 | MLX (Apple Silicon) | XQuAD en 90.2 / SciFact 61.4 |
| paraphrase-MiniLM-L6-v2 original | 91 MB | 128 tokens | Apache 2.0 | Transformers / sentence-transformers | XQuAD en 90.1 / SciFact 61.3 |
| Variante MLX 8-bit del mismo autor | 24 MB | 512 tokens en evaluacion | Apache 2.0 | MLX (Apple Silicon) | XQuAD en 90.2 / SciFact 61.8 |

## Limitaciones y advertencias

- Solo soporta ingles; no debe usarse para consultas o documentos en castellano u otros idiomas.
- El modelo original fija una longitud de 128 tokens, por lo que funciona mejor con frases cortas que con documentos largos; el autor advierte de esta limitacion.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el modelo puede producir similitudes engañosas en textos ambiguos o muy cortos, ya que solo devuelve representaciones vectoriales.
- Es una conversion comunitaria no oficial; no hay garantia de soporte ni mantenimiento por parte de los autores originales.
- Al ser una cuantizacion de 6 bits, existe una perdida minima de fidelidad (similitud coseno 0.9953 frente al original), aceptable para recuperacion pero relevante en tareas que requieran maxima precision numerica.
- Los resultados de SciFact provienen de un corpus muestreado, por lo que no son comparables con los de tablas de clasificacion publicas.
- Los recuentos de parametros del repositorio figuran sin verificar; no deben usarse para estimar requisitos de memoria.
- Uso comercial permitido bajo licencia Apache 2.0, con las obligaciones de atribucion correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/paraphrase-MiniLM-L6-v2-mlx-6bit
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-MiniLM-L6-v2
- Variante MLX 8-bit: https://huggingface.co/Tiendat88/paraphrase-MiniLM-L6-v2-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
