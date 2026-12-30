# turkishai/modernbert-tr-absa-extraction

## Resumen

`turkishai/modernbert-tr-absa-extraction` es una réplica publicada en el Hub de Hugging Face del modelo `ytu-ce-cosmos/modernbert-tr-absa-extraction`, un modelo de extracción de aspectos para análisis de sentimiento basado en aspectos (ABSA) en turco. La tarea es de etiquetado de tokens (`token-classification`): localizar en una reseña los objetivos a los que se dirigen las valoraciones positivas o negativas (por ejemplo, "Çorba nefisti ama servis yavaştı" → "Çorba" y "servis"). El autor de la réplica, turkishai, declara explícitamente que no ha entrenado el modelo y que los pesos son idénticos a los del repositorio original; lo que añade es una model card propia en turco, una imagen de portada y documentación de un experimento de comprobación.

El modelo se apoya en ModernBERT, un transformer encoder-only con atención alterna (global y deslizante) y RoPE, optimizado para contextos largos y secuencias de entrada extensas, con un tamaño de 149.330.691 parámetros según los metadatos del Hub. Se publica con pesos `safetensors` y exportación ONNX, licencia Apache 2.0 y soporte exclusivo del idioma turco.

Su relevancia práctica es acotada pero clara: es un bloque de extracción de aspectos reutilizable para pipelines de opinión en turco (reseñas de productos, restauración, viajes) y para construir sistemas de análisis de opinión con granularidad de aspecto, en lugar de sentimiento a nivel de frase. Al ser una réplica que no modifica pesos, el riesgo de reproducción es mínimo, pero conviene remitirse al repositorio original para la documentación científica y la ficha de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder-only) |
| Parametros totales | 149.330.691 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye exportacion ONNX y safetensors) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, una arquitectura encoder-only que sustituye el encoder clásico por uno con capas de atención mixtas (algunas con atención global y otras con ventana deslizante), codificación posicional rotatoria (RoPE), normalización RMSNorm, activación GeGLU y compilación de atencio para mejorar el rendimiento en secuencias largas. La cabeza de salida es de etiquetado de tokens, adecuada para marcar los tramos correspondientes a entidades de tipo "aspecto" y sus categorías.

Los datos de entrenamiento no se detallan en la ficha proporcionada; el campo `datasets` apunta a `ytu-ce-cosmos/absa-tr`, un corpus turco de análisis de sentimiento basado en aspectos. No se dispone de información sobre el número de tokens, la composición del conjunto, ni la existencia de fases de ajuste con RLHF o DPO, ni sobre innovaciones adicionales. La model card de la réplica documenta únicamente una comprobación cualitativa en la que se selecciona, para cada fragmento, la etiqueta con mayor puntuación y se eliminan los fragmentos etiquetados. Este experimento no ofrece una tasa de acierto general, como la propia ficha avisa.

## Capacidades

- Extracción de aspectos de opinión en turco: identifica en una reseña los objetivos (segmentos de texto) sobre los que recaen las valoraciones.
- Etiquetado de tokens (`token-classification`), compatible con pipelines de `transformers` y con ejecución de la exportación ONNX.
- Procesamiento de reseñas con múltiples aspectos en la misma oración, distinguiendo entre el nombre del aspecto y los adjetivos que lo acompañan.
- Uso como bloque intermedio en pipelines de análisis de sentimiento basado en aspectos: el sentimiento se puede clasificar después con un segundo modelo o reglas.
- No dispone, en la información disponible, de soporte de tool calling, generación de texto, razonamiento multi-paso, visión ni capacidades multimodales.
- Solo turco; no hay evidencia de cobertura multilingüe.

## Casos de uso

- Análisis de reseñas de restauración: extraer los aspectos (servicio, comida, precio) sobre los que se opina en cada comentario para construir informes por categoría y negocio. El modelo está entrenado específicamente en turco y en el tipo de frases con múltiples objetivos que aparecen en este dominio.
- Monitorización de opiniones de productos en comercio electrónico: etiquetar las menciones a "kargo", "kalite", "fiyat" o "paketleme" en reseñas de compradores para agregar sentimiento por aspecto antes de pasar a un clasificador.
- Atención al cliente: alimentar una cola de herramientas internas que separa qué parte de la queja del cliente se refiere a cada proceso, sin necesidad de un LLM completo y con inferencia de bajo coste en CPU.
- Investigación en PLN turco: banco de pruebas para extraer aspectos y medir cobertura (aspectos anotados frente a detectados) sobre conjuntos de test con múltiples objetivos, tal como propone la propia ficha.
- Enriquecimiento de bases de conocimiento y reseñas en aplicaciones de viajes: detección de atributos ("personel", "oda", "kahvaltı") para filtrar y agrupar opiniones.
- Componente previo a modelos generativos: usar la extracción de aspectos como fase de anclaje que reduce el texto que se envía a un LLM de resumen, disminuyendo coste y alucinación.
- Ejecución en entornos sin GPU: gracias a la exportación ONNX y a los 149 millones de parámetros, puede desplegarse en servidores modestos para analizar volúmenes moderados de comentarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha de la réplica advierte explícitamente de que su experimento en CPU no refleja una tasa de éxito general y no incluye métricas cuantitativas (F1, precisión, recall).

## Requisitos de hardware

- VRAM estimada: con 149,3 millones de parámetros, la inferencia en `float32` ronda los 0,6 GB de pesos; en `float16`/`bfloat16`, aproximadamente 0,3 GB, y en cuantización a 8 bits, del orden de 0,15 GB. El repositorio ocupa 1,3 GB porque incluye safetensors, ONNX y archivos auxiliares.
- Cabe en cualquier GPU de consumo, así como en CPU; es adecuado para ejecución en máquinas sin acelerador con las exportaciones ONNX.
- GPU recomendadas: no requiere A100, H100 ni similar; una RTX 4090 está sobredimensionada para este modelo. Cualquier GPU con soporte de PyTorch y al menos 1-2 GB de VRAM es suficiente.
- Despliegue: la librería indicada es `transformers`; la exportación ONNX permite alternativas como el runtime de ONNX, además de servidores basados en Transformers. No consta información sobre integración específica con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. La arquitectura ModernBERT está diseñada para procesar secuencias largas de forma eficiente, pero no se citan medidas concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| turkishai/modernbert-tr-absa-extraction | ModernBERT encoder-only (token-classification) | 149,3 M | no disponible | tr | Apache 2.0 | Hub de Hugging Face (replica) |
| ytu-ce-cosmos/modernbert-tr-absa-extraction | ModernBERT encoder-only (token-classification) | no disponible en la ficha de la replica (pesos identicos declarados) | no disponible | tr | Apache 2.0 | Hub de Hugging Face (original) |
| Otros modelos de ABSA en turco | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el modelo original del que esta réplica copia los pesos; no se dispone de datos sobre alternativas comparables de la misma categoría (ABA en turco con encoders de tamaño similar).

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni razonamiento; solo etiqueta tokens. No debe utilizarse como sustituto de un LLM.
- Cobertura idiomática limitada al turco; no se garantiza su comportamiento en otros idiomas ni en variantes dialectales.
- Riesgo de error en reseñas con múltiples objetivos y sentimientos mixtos: la ficha del autor incluye una comprobación con la frase "Çorba nefisti ama servis yavaştı" y advierte de que se deben revisar tanto los aspectos faltantes como los sobrantes.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí de falsos positivos y negativos en el etiquetado de aspectos.
- La réplica no ha sido entrenada por turkishai y los pesos no se han modificado; cualquier limitación del modelo original (documentación y condiciones de uso del dataset `ytu-ce-cosmos/absa-tr`) se traslada íntegramente.
- Las condiciones de uso del dataset de entrenamiento son las de su propia ficha, que deben revisarse antes de un uso comercial.
- La licencia Apache 2.0 permite uso comercial, pero no se han publicado evaluaciones cuantitativas de rendimiento que respalden una puesta en producción sin validación propia.
- No se dispone de datos de longitud de contexto; conviene verificar el límite real de tokens del checkpoint antes de procesar reseñas muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkishai/modernbert-tr-absa-extraction
- Modelo original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-absa-extraction
- Dataset de entrenamiento: https://huggingface.co/datasets/ytu-ce-cosmos/absa-tr
- Tarjeta en navegador: https://turkishai-blog.static.hf.space/kartlar/modernbert-tr-absa-extraction.html
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Índice de modelos: https://turkishai-blog.static.hf.space/modeller.html
- README del modelo original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-absa-extraction/blob/91e25ef961d51991a7c92ed95c794d7afac24523/README.md
- Licencia: https://huggingface.co/turkishai/modernbert-tr-absa-extraction/blob/main/LICENSE
- Ficha de comprobación y salidas: https://huggingface.co/turkishai/modernbert-tr-absa-extraction/blob/main/deneme.json
