# Tiendat88/sentence_similarity_spanish_es-mlx-6bit

## Resumen

`sentence_similarity_spanish_es-mlx-6bit` es una cuantización de 6 bits del modelo de embeddings `hiiamsid/sentence_similarity_spanish_es`, convertida por el usuario Tiendat88 para su ejecución en Apple silicon mediante la librería MLX y el paquete `mlx-embeddings`. El modelo original es un BERT en español orientado a similitud semántica de frases y búsqueda semántica; esta versión comprimida reduce el repositorio a 89 MB (frente a los 439 MB del original) manteniendo una fidelidad muy alta respecto a los embeddings de referencia.

La relevancia de esta conversión es práctica: permite ejecutar un modelo de embeddings en español en un Mac con chip Apple sin depender de GPU dedicadas ni de servicios en la nube, con una huella de disco y memoria mínima. Es una conversión comunitaria, no afiliada a los autores originales, y hereda la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, segun la etiqueta `bert` del repositorio) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado en la informacion proporcionada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (truncado indicado en el ejemplo de uso y en la evaluacion del autor) |
| Tipos de cuantizacion | 6 bits (MLX); existe tambien una variante de 8 bits del mismo autor |
| Idiomas soportados | espanol (`es`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), repositorio de 0.1 GB (89 MB) |

## Arquitectura y entrenamiento

El modelo base `hiiamsid/sentence_similarity_spanish_es` es un encoder BERT entrenado para producir embeddings de frase; esta version aplica cuantizacion de 6 bits en formato MLX para Apple silicon. El pooling utilizado en la inferencia es mean pooling sobre los tokens validos (segun la mascara de atencion), seguido de normalizacion L2, tal como muestra el codigo de la model card.

No se dispone en la informacion proporcionada de detalles sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La model card remite a la ficha de `hiiamsid/sentence_similarity_spanish_es` para los detalles de entrenamiento, limitaciones y citacion.

## Capacidades

- Generacion de embeddings de frases y parrafos en espanol para similitud semantica y busqueda.
- Busqueda semantica de documentos mediante similitud coseno entre embeddings.
- Agrupacion y deduplicacion de textos por cercania semantica.
- Recuperacion de informacion (retrieval) sobre corpus en espanol.
- Inferencia local en Apple silicon mediante MLX, sin GPU dedicada.
- Truncado a 512 tokens por texto en los ejemplos proporcionados.
- No dispone de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni modo de pensamiento: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica local en un Mac: indexar articulos o notas en espanol y recuperar los mas relevantes para una consulta usando similitud coseno, aprovechando que el modelo cabe en 89 MB y se ejecuta en Apple silicon con MLX.
- Motor de FAQ inteligente: emparejar preguntas de usuarios con respuestas predefinidas calculando el embedding de la consulta y comparandolo con los de la base de respuestas.
- Deduplicacion de registros: detectar entradas casi duplicadas en bases de datos de clientes, tickets o catalogos calculando la similitud entre embeddings y aplicando un umbral.
- Clasificacion ligera por vecino mas cercano: agrupar correos o incidencias en categorias preetiquetadas comparando cada texto con los prototipos de cada clase.
- Recomendacion de contenido: recomendar articulos, cursos o noticias similares a los leidos por un usuario a partir de la similitud entre sus embeddings.
- Sistemas RAG ligeros en local: usar el modelo como encoder de recuperacion en un pipeline de generacion aumentada sobre documentacion en espanol ejecutado en un portatil Apple.
- Moderacion o filtrado por temas: calcular la cercania de un texto a fraseas prohibidas o tematicas para marcar contenido potencialmente relevante.

## Benchmarks y rendimiento

Los datos publicados por el autor de la conversion (evaluados solo en espanol, textos truncados a 512 tokens) son:

| Modelo | Tamaño | XQuAD es nDCG@10 | SpanishPassage S2S nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original | 439 MB | 84.1 | 53.8 | – |
| 8-bit MLX | 117 MB | 84.1 | 53.8 | 0.9998 |
| 6-bit MLX | 89 MB | 84.3 | 53.9 | 0.9976 |

XQuAD es: 600 consultas sobre 240 documentos. SpanishPassage S2S: 167 consultas sobre 265 documentos.

## Requisitos de hardware

- Inferencia en local en Apple silicon (chip Apple M1 o posterior), mediante MLX; no se indica requisito de VRAM en la informacion disponible.
- El repositorio ocupa 0.1 GB (89 MB), lo que permite cargarlo en memoria con una huella muy reducida en cualquier Mac con chip Apple.
- No esta pensado para GPU NVIDIA ni para despliegue con vLLM, TGI o llama.cpp; la libreria indicada es MLX (`mlx-embeddings`).
- Opciones de despliegue: paquete `mlx-embeddings` sobre MLX; tambien puede usarse el modelo original con librerias de transformers o sentence-transformers si no se requiere cuantizacion MLX.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sentence_similarity_spanish_es` (original) | no disponible en la informacion | 512 tokens | XQuAD es nDCG@10 84.1; SpanishPassage S2S nDCG@10 53.8 | Apache 2.0 | Hugging Face |
| `sentence_similarity_spanish_es-mlx-8bit` | no disponible en la informacion | 512 tokens | XQuAD es nDCG@10 84.1; SpanishPassage S2S nDCG@10 53.8 | Apache 2.0 | Hugging Face |
| `sentence_similarity_spanish_es-mlx-6bit` (este) | no disponible en la informacion | 512 tokens | XQuAD es nDCG@10 84.3; SpanishPassage S2S nDCG@10 53.9 | Apache 2.0 | Hugging Face |

No se dispone de comparaciones con modelos de embeddings de otras familias (E5, BGE, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion comunitaria no oficial; los autores originales no la mantienen ni la respaldan.
- Solo soporta espanol; no se ha evaluado en otros idiomas.
- Los textos se truncan a 512 tokens; documentos mas largos pierden informacion.
- La cuantizacion de 6 bits introduce una pequena deriva: el coseno medio con el original es 0.9976, no identico a 1.
- Los benchmarks publicados son limitados a dos tareas en espanol y no cubren todos los dominios.
- Riesgo de alucinacion no aplica a generacion, pero si puede haber falsos positivos en similitud por sesgos del modelo base.
- Uso comercial permitido bajo Apache 2.0, siempre que se mantengan las atribuciones y avisos de la licencia.
- El modelo base puede heredar sesgos de los datos de entrenamiento; no se detallan en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiendat88/sentence_similarity_spanish_es-mlx-6bit
- Modelo original: https://huggingface.co/hiiamsid/sentence_similarity_spanish_es
- Variante 8-bit: https://huggingface.co/Tiendat88/sentence_similarity_spanish_es-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
