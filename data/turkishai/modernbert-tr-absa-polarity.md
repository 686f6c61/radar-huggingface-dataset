# turkishai/modernbert-tr-absa-polarity

## Resumen

`turkishai/modernbert-tr-absa-polarity` es un espejo (mirror) publicado en Hugging Face del modelo `ytu-ce-cosmos/modernbert-tr-absa-polarity`, una adaptación de ModernBERT para clasificación de polaridad de sentimiento a nivel de aspecto (ABSA, *Aspect-Based Sentiment Analysis*) en turco. El modelo recibe un par de textos: la frase original y el aspecto o entidad objetivo, y devuelve una etiqueta de polaridad (por ejemplo, positiva o negativa) asociada específicamente a ese aspecto, lo que permite distinguir sentimientos contrapuestos dentro de una misma oración.

Con 149.330.691 parámetros (~149 M), se trata de un encoder Transformer de tipo ModernBERT, pensado para tareas de clasificación e inferencia en CPU o GPU modesta más que para generación de texto. El repositorio ocupa 1,3 GB e incluye pesos en `safetensors` y exportaciones a `onnx`, lo que facilita su despliegue en entornos de producción con ONNX Runtime o servicios de Text Embeddings Inference.

Su relevancia radica en cubrir una tarea muy específica y poco frecuentada en turco —análisis de sentimiento por aspecto— con una arquitectura moderna y una licencia permisiva (Apache 2.0). Conviene señalar que el autor del espejo (`turkishai`) indica explícitamente que no ha entrenado el modelo: los pesos son idénticos a los del repositorio original de `ytu-ce-cosmos`, y el espejo añade documentación y materiales de prueba en turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder Transformer), modelo de clasificación de texto |
| Parametros totales | 149.330.691 (~149 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el repositorio incluye pesos safetensors y exportaciones ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Pipeline | text-classification |
| Modelo base | ytu-ce-cosmos/modernbert-tr-absa-polarity |
| Libreria | transformers |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a ModernBERT, un encoder Transformer diseñado para ser más eficiente y con mayor contexto que BERT clásico, empleando técnicas como atención optimizada y una ventana de contexto ampliada. En esta variante se adapta a la tarea de clasificación de sentimiento por aspecto: el modelo toma un par de secuencias (la oración completa y el aspecto objetivo) y produce una etiqueta de polaridad mediante una cabeza de clasificación.

Los datos de entrenamiento no se detallan en la información proporcionada más allá de la referencia al conjunto `ytu-ce-cosmos/absa-tr`, una base de datos de ABSA en turco. No se indican número de tokens, composición del dataset, proceso de alineación (RLHF/DPO) ni innovaciones técnicas concretas de entrenamiento. Al ser un modelo de clasificación, no se emplea decodificación generativa.

## Capacidades

- Clasificación de polaridad de sentimiento a nivel de aspecto (ABSA) en turco.
- Procesamiento de pares de texto (`text_pair`) para asociar un sentimiento a una entidad o característica concreta dentro de una oración.
- Distinción de sentimientos contrapuestos en una misma frase (por ejemplo, opinión positiva sobre un atributo y negativa sobre otro).
- Salida mediante cabeza de clasificación de texto (etiquetas de polaridad, como positiva/negativa).
- Capacidad de ejecución en CPU, según las pruebas descritas en la tarjeta del modelo.
- Compatible con el pipeline de `text-classification` de `transformers` y con servicios de Text Embeddings Inference / endpoints.

## Casos de uso

- Análisis de reseñas de productos: detectar si un usuario valora positivamente la calidad de un producto pero critica el envío, pasando el aspecto correspondiente como segundo texto y obteniendo polaridades separadas.
- Monitorización de opiniones sobre servicios (restaurantes, transporte, hoteles): asociar cada queja o elogio a la característica concreta (servicio, precio, limpieza) para alimentar cuadros de mando de experiencia de cliente.
- Atención al cliente y clasificación de feedback: etiquetar de forma automática comentarios turcos según el aspecto y su sentimiento para enrutar incidencias al equipo adecuado.
- Análisis de encuestas abiertas: procesar respuestas cualitativas en turco y extraer polaridad por dimensión evaluada (soporte, aplicación, rapidez).
- Investigación en procesamiento de lenguaje natural en turco: evaluación de modelos ABSA en el corpus `ytu-ce-cosmos/absa-tr`, útil para comparar enfoques y reproducir experimentos.
- Integración en pipelines de análisis de redes sociales: clasificar menciones en turco por aspecto y polaridad para medir reputación de marca producto por producto.
- Extracción de argumentos en estudios de mercado: combinar el modelo con un extractor de aspectos para obtener un perfil de sentimiento por característica de forma automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del espejo describe una prueba cualitativa en CPU con la frase «Çorba nefisti ama servis yavaştı» y el aspecto «çorba» para obtener etiqueta positiva, pero no incluye métricas cuantitativas (F1, precisión, recall) ni resultados en MMLU, HumanEval u otros estándares. La propia tarjeta advierte de que esta prueba pequeña no refleja el rendimiento global del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 a 1,2 GB en FP32/FP16 para 149 M de parámetros; el repositorio informa de ejecución en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti o superior, RTX 3060, RTX 4090) funciona sin problemas; también puede ejecutarse enteramente en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo actual y en muchos portátiles.
- Opciones de despliegue: `transformers`, ONNX Runtime (hay exportaciones ONNX), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles, y servidores ligeros sobre ONNX. No se confirma soporte nativo de llama.cpp, aunque existen conversiones GGUF genéricas para Bing/BERT, no documentadas aquí.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turkishai/modernbert-tr-absa-polarity | 149 M | No disponible | ABSA en turco | Apache 2.0 | Hugging Face (espejo) |
| ytu-ce-cosmos/modernbert-tr-absa-polarity | 149 M | No disponible | ABSA en turco | No indicada en la fuente | Hugging Face (original) |
| Alternativas BERT-base turcas (p. ej. distilbert/mBERT) | ~110-178 M | 512 tokens típicos | Clasificación de texto general | Variable | Hugging Face |

El espejo no aporta cambios en los pesos respecto al modelo original; la elección entre ambos se reduce a la disponibilidad de documentación y a la licencia concreta que aplique el repositorio original. No se han encontrado en la información disponible benchmarks comparativos con otras alternativas turcas de ABSA, por lo que no se pueden obtener conclusiones de rendimiento relativo.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en turco; no está entrenado ni evaluado para otros idiomas.
- Es un clasificador de polaridad por aspecto, no un modelo generativo: no produce texto libre ni admite razonamiento multi-paso.
- La información sobre longitud de contexto y cuantizaciones es incompleta; deben verificarse en el repositorio original antes de dimensionar un despliegue.
- No se han publicado métricas de evaluación oficiales; la validación conlleva riesgo de alucinación de polaridades en casos límite o ambiguos.
- La tarjeta del espejo advierte de que la prueba descrita no representa el rendimiento general del modelo.
- Riesgo de sesgo propio de los datos de reseñas de origen (`ytu-ce-cosmos/absa-tr`), no analizado en la documentación disponible.
- Licencia Apache 2.0 permisiva en el espejo; no obstante, conviene revisar la licencia y los términos del repositorio original y del dataset asociado.
- Es un espejo: el autor del espejo no ha entrenado el modelo y no garantiza el soporte ni la vigencia de la versión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/turkishai/modernbert-tr-absa-polarity
- Modelo original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-absa-polarity
- Dataset ABSA-TR: https://huggingface.co/datasets/ytu-ce-cosmos/absa-tr
- Tarjeta en navegador: https://turkishai-blog.static.hf.space/kartlar/modernbert-tr-absa-polarity.html
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Índice de modelos: https://turkishai-blog.static.hf.space/modeller.html
- Licencia Apache 2.0: https://huggingface.co/turkishai/modernbert-tr-absa-polarity/blob/main/LICENSE
