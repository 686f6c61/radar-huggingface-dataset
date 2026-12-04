# strangelab/paraphrase-multilingual-MiniLM-L12-v2-fp16-storage

## Resumen

`strangelab/paraphrase-multilingual-MiniLM-L12-v2-fp16-storage` es una reempaquetado del conocido modelo de embeddings multilingüe `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, publicado por el usuario strangelab. No se trata de un modelo nuevo entrenado desde cero, sino de una variante de almacenamiento: mantiene intactos el codificador de texto, el tokenizador y la configuración de pooling del original, pero guarda las matrices de pesos en FP16, reduciendo el fichero de pesos de 470,64 MB a 235,46 MB.

El objetivo es puramente operativo: ofrecer una versión del encoder multilingüe con la mitad de huella en disco y en memoria de almacenamiento, manteniendo la inferencia en float32 sobre CPU. Según la model card, la salida es equivalente al modelo de referencia en las pruebas realizadas: coincidencia del primer resultado de recuperación en 2.048 consultas sobre nueve idiomas de FLORES-200, y mismas decisiones en 336 pares de PAWS-X en siete idiomas con umbrales de coseno de 0,75 y 0,85.

Es relevante para equipos que despliegan búsqueda semántica multilingüe en entornos con restricciones de almacenamiento o ancho de banda, y que quieren mantener compatibilidad con el ecosistema Sentence Transformers sin cambiar la dimensionalidad de los embeddings (384) ni el límite de secuencia (128 tokens).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (MiniLM-L12, transformer encoder) |
| Parámetros totales | 117.654.272 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantización | almacenamiento FP16 de pesos; inferencia en float32 |
| Idiomas soportados | multilingüe (no se detalla la lista completa; la model card cita nueve idiomas de FLORES-200 y siete de PAWS-X) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimensión de embedding | 384 |
| Tamaño del repositorio | 0,3 GB |
| Tamaño del fichero de pesos | 235,46 MB (frente a 470,64 MB del original) |
| Librería | sentence-transformers (probado con 6.3.0) |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base: un transformer encoder BERT de tipo MiniLM-L12, con 12 capas y 117,65 millones de parámetros, que produce embeddings de 384 dimensiones mediante pooling sobre la salida del encoder. Este reempaquetado no incluye entrenamiento adicional ni ajuste fino: la model card indica explícitamente que conserva el codificador, el tokenizador y la configuración de pooling originales.

La única modificación es el almacenamiento de las matrices de pesos en FP16, mientras que la inferencia se ejecuta en float32 (el ejemplo de la model card carga el modelo con `model_kwargs={"dtype": torch.float32}` en CPU). No se documentan datos de entrenamiento, composición del dataset ni etapas de RLHF o DPO en la información disponible, ya que corresponden al modelo base y no se reproducen en esta ficha.

## Capacidades

- Generación de embeddings de frases y párrafos para similitud semántica y recuperación.
- Búsqueda semántica multilingüe: codifica consultas y documentos en un espacio vectorial común.
- Similitud entre pares de frases (paraphrase detection) con umbrales de coseno.
- Normalización de embeddings opcional (`normalize_embeddings=True`) para usar producto escalar como similitud.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles, según los tags del repositorio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe heredada del modelo base, verificada en las pruebas citadas sobre FLORES-200 y PAWS-X.

## Casos de uso

- Búsqueda semántica multilingüe en producción: indexar documentos en varios idiomas y recuperar por similitud con consultas en cualquier idioma, aprovechando la ventana de 128 tokens por fragmento y los embeddings de 384 dimensiones.
- Deduplicación de contenidos: comparar pares de frases o párrafos cortos con umbrales de coseno (la model card valida 0,75 y 0,85) para detectar duplicados o paráfrasis en corpus multilingües.
- Clasificación de texto por similitud: asignar etiquetas comparando el embedding de un texto con embeddings de prototipos por clase, sin necesidad de reentrenar un clasificador.
- Sistemas de preguntas frecuentes: emparejar la consulta del usuario con una base de respuestas predefinidas mediante recuperación del vecino más cercano.
- Filtrado previo en pipelines RAG: usar este encoder como primera etapa de recuperación barata en CPU antes de un reranker más costoso.
- Despliegue en entornos con almacenamiento limitado: al ocupar la mitad en disco que el original (235,46 MB frente a 470,64 MB), es adecuado para imágenes de contenedor pequeñas, dispositivos edge o réplicas múltiples en CPU.
- Moderación o agrupación de feedback: agrupar comentarios de usuarios por similitud semántica para priorizar revisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo de embeddings. La model card sí reporta comparaciones de equivalencia con el modelo original:

| Prueba | Cobertura | Resultado |
|---|---|---|
| Recuperación (primer resultado) | 2.048 consultas en 9 idiomas de FLORES-200 | Coincide con el modelo original |
| Recuperación en configuraciones mixtas consulta/índice | mismas 2.048 consultas | Coincide con el modelo original |
| Recall@1 y Recall@5 | mismas consultas, ambas direcciones | Coincide con el modelo original |
| Pares de frases (PAWS-X) | 336 pares en 7 idiomas | Mismas decisiones con coseno 0,75 y 0,85 |

## Requisitos de hardware

- Inferencia en CPU: el ejemplo de la model card está pensado para CPU en float32; el modelo de 117,65 M de parámetros es ligero y no requiere GPU.
- VRAM estimada: no disponible de forma explícita; por tamaño, la inferencia en float32 requiere del orden de 0,5 GB de memoria para los pesos, más activaciones.
- GPU recomendadas: no se especifican; cualquier GPU con suficiente memoria para un modelo de 117 M de parámetros es válida, pero el caso de uso declarado es CPU.
- Cabe en cualquier GPU de consumo, incluida una RTX 4090, y también en equipos sin GPU.
- Opciones de despliegue: `sentence-transformers` (versión 6.3.0 en el ejemplo), `text-embeddings-inference` y endpoints compatibles según los tags.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/paraphrase-multilingual-MiniLM-L12-v2-fp16-storage | 117,65 M | 128 tokens | 384 | Apache 2.0 | Hugging Face |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 (original) | 117,65 M | 128 tokens | 384 | Apache 2.0 | Hugging Face |
| Modelos de embeddings multilingües de mayor tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa relevante es con el modelo base: misma arquitectura, mismos parámetros, mismo contexto y misma dimensión, con la diferencia de almacenamiento FP16 (235,46 MB frente a 470,64 MB) y equivalencia reportada en las pruebas citadas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo embeddings.
- Ventana de contexto limitada a 128 tokens, insuficiente para documentos largos sin fragmentación.
- Riesgo de sesgos heredados del modelo base y de sus datos de entrenamiento, no documentados en esta información.
- Las pruebas de equivalencia son limitadas (2.048 consultas y 336 pares); no garantizan comportamiento idéntico en todos los dominios.
- El almacenamiento FP16 no reduce la precisión de inferencia declarada (se ejecuta en float32), pero conviene validar en el pipeline propio antes de sustituir el original.
- Licencia Apache 2.0 permite uso comercial, pero debe revisarse la licencia y condiciones del modelo base.
- Repositorio con 25 descargas y 0 likes: poca validación comunitaria; conviene verificar la integridad de los pesos.
- No se detalla la lista completa de idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/paraphrase-multilingual-MiniLM-L12-v2-fp16-storage
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2/tree/e8f8c211226b894fcb81acc59f3b34ba3efd5f42
- FLORES-200: https://github.com/facebookresearch/flores
- PAWS-X: https://github.com/google-research-datasets/paws/tree/master/pawsx
