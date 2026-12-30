# turkishai/modernbert-tr-base-1k

## Resumen
`turkishai/modernbert-tr-base-1k` es un espejo (mirror) del modelo `ytu-ce-cosmos/modernbert-tr-base-1k`, un encoder ModernBERT en turco desarrollado originalmente por el grupo YTÜ COSMOS y redistribuido por Turkish AI con una model card ampliada en turco, una imagen de portada y documentación de una prueba manual de relleno de huecos. El modelo resuelve la tarea de *fill-mask* (predicción de tokens enmascarados) sobre texto en turco, con 149.378.392 parámetros (aproximadamente 149 M) en pesos safetensors y un repositorio de 0,6 GB. No es un modelo generativo ni conversacional: es un codificador bidireccional pensado para obtener representaciones y predicciones en la posición de la máscara.

Su relevancia ahora es doble. Por un lado, llena un hueco en el ecosistema turco de modelos de codificación: ModernBERT aplicado a turco permite sustituir a BERTurk o XLM-R en tareas de clasificación, NER, similitud semántica y relleno de huecos con un contexto mucho más largo y una arquitectura más moderna. Por otro lado, el repositorio de Turkish AI documenta de forma transparente una prueba anecdótica (la frase «Yağmur yağınca [MASK] açtım» devuelve «kapıyı» en lugar de «şemsiye») para advertir de que un solo ejemplo no mide el rendimiento global, algo poco habitual en model cards de espejos.

La licencia Apache 2.0 y el formato estándar de `transformers` con `safetensors` facilitan la evaluación rápida, aunque conviene tener presente que este repositorio no aporta pesos nuevos: los pesos son idénticos a los del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional con atención de contexto largo) |
| Parametros totales | 149.378.392 (≈149 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el sufijo «1k» de la nomenclatura sugiere 1.024 tokens, pero no se confirma en la model card |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantización a 8 y 4 bits posible con herramientas estándar como bitsandbytes u ONNX, no documentada por el autor) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`), tamaño del repo 0,6 GB |

## Arquitectura y entrenamiento
El modelo es un ModernBERT de tamaño base (≈149 M de parámetros) adaptado al turco. ModernBERT es una familia de encoders que moderniza la arquitectura BERT clásica con atención rotatoria (RoPE), mecanismo de atención con ventanas locales alternadas con capas de atención global, normalización previa a la atención, GeGLU en la capa feed-forward e implementación optimizada en FlashAttention. La model card disponible no detalla el número de capas ni de cabezas concretas de esta variante, ni la longitud máxima de contexto efectiva.

En cuanto a los datos, la única referencia explícita en el repositorio es el conjunto `HuggingFaceFW/fineweb-2` como dataset de entrenamiento. No se documentan el número de tokens vistos, la composición del corpus ni si hubo ajuste con objetivos adicionales (contrastivo, instrucciones, etc.). Tampoco se menciona RLHF ni DPO, lo cual es coherente con un encoder de *fill-mask*: estos modelos no se alinean por preferencias, sino que se entrenan con objetivos de enmascaramiento y, en su caso, contrastivos. La carpeta del repositorio incluye un archivo `deneme.json` con entradas, salidas en bruto y versiones de software de la prueba manual descrita en la card, lo que permite reproducirla.

La innovación destacable de este repositorio no es técnica en el modelo, sino de transparencia: Turkish AI declara explícitamente que no entrenó el modelo, que los pesos son idénticos a los de `ytu-ce-cosmos/modernbert-tr-base-1k`, que la descripción y limitaciones originales siguen vigentes y que la prueba de relleno de huecos es ilustrativa y no debe interpretarse como una métrica de rendimiento.

## Capacidades
- Relleno de huecos (*fill-mask*) en turco: dado un texto con un token enmascarado, devuelve una distribución de candidatos para la posición de la máscara.
- Codificación bidireccional de secuencias en turco, utilizable como extractor de características para clasificación de texto, regresión, etiquetado de secuencias y búsqueda semántica mediante *embeddings* de la capa de salida o de la representación del token CLS.
- Aplicaciones derivadas de la codificación: sentimentalismo, análisis de intención, detección de tópicos, NER, reranking, similitud entre frases.
- No dispone de generación autoregresiva, por lo que no produce texto libre ni mantiene conversaciones.
- No soporta *tool calling* ni *function calling*: no es un modelo de chat con instrucciones ni plantillas de herramientas.
- No dispone de capacidades multimodales (visión, audio) ni de búsqueda web.
- Soporte lingüístico limitado al turco: la model card declara únicamente `tr`, y no se documenta multilingüismo.
- No tiene modo de razonamiento ni etiquetas think; no aparece ninguna referencia a este tipo de formato en la información disponible.

## Casos de uso
- Relleno de huecos en turco para evaluación lingüística o juegos de palabras: el modelo predice el token enmascarado en una frase como «Yağmur yağınca [MASK] açtım», lo que permite construir ejercicios de tipo test o comprobar hipótesis sobre el conocimiento del idioma. La card advierte de que un solo ejemplo no mide el rendimiento global, así que este uso es didáctico y debe complementarse con un conjunto de evaluación.
- Clasificación de texto turco (análisis de sentimientos, detección de intención) como base preentrenada: se añade una cabeza lineal sobre la representación del token CLS y se ajusta con un conjunto etiquetado en turco; el modelo base ya ha visto texto turco de `fineweb-2`, por lo que requiere menos datos que un modelo entrenado desde cero.
- Reconocimiento de entidades nombradas (NER) en documentos turcos mediante etiquetado de tokens: la arquitectura bidireccional encaja con tareas de etiquetado por token (personas, organizaciones, lugares), y el formato de salida por posición es directamente aprovechable.
- Búsqueda semántica y recuperación de documentos en turco: los *embeddings* de la capa de salida permiten indexar y recuperar pasajes por similitud; sirve en bases de conocimiento, catálogos o archivos periodísticos.
- Reranking dentro de un pipeline de recuperación aumentada (RAG): combinar el modelo con un sistema de vectores permite reordenar candidatos según su relevancia contextual antes de pasarlos a un generador, sin necesidad de un modelo grande en esta etapa.
- Modificación de texto asistida en herramientas de edición: rellenar automáticamente palabras enmascaradas en plantillas turcas o sugerir completaciones léxicas en un diccionario o un editor con activación bajo demanda.
- Evaluación comparativa de espejos y variantes turcas de ModernBERT: al ser un repositorio con licencia Apache 2.0 y pesos estándar, sirve para reproducir pruebas locales (por ejemplo, con el conjunto `musabg/wikipedia-tr` citado en la card) y comparar versiones enmascarando palabras de una sola token en frases cortas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta una prueba cualitativa con dos frases: para «Yağmur yağınca [MASK] açtım» el primer candidato es «kapıyı», y para «Susadığım için bir bardak [MASK] içtim» el candidato es «su». La propia card advierte de que esta pequeña prueba no indica una tasa de acierto global.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: aproximadamente 0,6 GB de pesos más el coste de activaciones; en FP16/BF16 ronda 0,3 GB. Con cuantización de 8 bits baja a unos 150 MB y en 4 bits a unos 75 MB.
- Cabe con holgura en cualquier GPU de consumo (GTX 1060 6 GB, RTX 3060, RTX 4090) y en CPU, incluso en portátiles sin acelerador. El repositorio de 0,6 GB también se puede cargar en memoria de un teléfono de gama alta.
- GPU recomendadas para desarrollo local: una RTX 4090 o incluso una RTX 3060 es más que suficiente; para entrenamiento de ajustes finos se recomienda A100 o H100 por comodidad de lote y throughput, aunque un ajuste fino con secuencia moderada también cabe en una RTX 3090/4090.
- Despliegue: la librería de `transformers` ya permite cargar el modelo directamente; es compatible con vLLM en modo *embedding* (según soporte de la versión), con llama.cpp mediante conversión a GGUF si se necesita ejecución en CPU, y con Ollama solo si se generan los archivos adecuados, ya que Ollama no está pensado para *fill-mask*. También se puede exportar a ONNX con Optimum para inferencia en producción.
- Latencia y throughput: no hay mediciones publicadas en la información proporcionada. En GPU de consumo y secuencias cortas, un modelo de 149 M en FP16 suele responder en milisegundos por lote, pero esos valores son estimaciones generales y no datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turkishai/modernbert-tr-base-1k (espejo) | ≈149 M | No disponible (el sufijo «1k» sugiere 1.024 tokens) | Turco | Apache 2.0 | Hugging Face, `transformers`, safetensors |
| ytu-ce-cosmos/modernbert-tr-base-1k (original) | ≈149 M | No disponible | Turco | Apache 2.0 | Hugging Face; referenciado como base de este espejo |
| BERTurk (dbmdz, variantes base y cased/uncased) | ≈110 M | 512 tokens (estándar de BERT) | Turco | Apache 2.0 / MIT según variante | Hugging Face, ampliamente usado |
| XLM-RoBERTa base | ≈278 M | 512 tokens | 100 idiomas, incluido turco | MIT | Hugging Face |

No hay datos de benchmarks proporcionados para ninguna de estas alternativas, por lo que la comparación se limita a parámetros, contexto, licencia e idioma. ModernBERT ofrece una arquitectura más reciente y potencialmente mayor contexto que BERTurk, pero el repositorio no aporta números que lo demuestren.

## Limitaciones y advertencias
- Es un espejo de `ytu-ce-cosmos/modernbert-tr-base-1k`: Turkish AI no entrenó el modelo y los pesos son idénticos; cualquier limitación o sesgo del original se hereda íntegramente. Conviene consultar la model card original y su versión fijada (commit `c2e35f553101cce5b03fbb318ef8728473fd34dd`) antes de usar en producción.
- Solo está entrenado y documentado en turco; no hay soporte declarado para otros idiomas. Usarlo en español o en inglés dará resultados pobres.
- Es un modelo de *fill-mask* y no un generador: no puede usarse como chatbot ni para completar texto libre de forma coherente sin adaptarlo. Las expectativas de «generación» deben acotarse a predicciones de un token enmascarado.
- Riesgo de alucinación en el sentido de candidatos plausibles pero incorrectos: la propia card muestra que «Yağmur yağınca [MASK] açtım» devuelve «kapıyı» en lugar de «şemsiye», porque el contexto admite varias interpretaciones. No debe confiarse en un único candidato sin validación externa.
- No se documenta el contexto máximo efectivo ni el número de tokens de entrenamiento, lo que dificulta planificar tareas de recuperación o de documentos largos. El sufijo «1k» indica una pista, pero no una garantía.
- Sesgos no evaluados: no hay análisis de sesgo de género, étnico, político o religioso en la información disponible. Al entrenarse sobre `fineweb-2`, hereda los sesgos del corpus web.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y aviso de cambios. Aun así, como es un espejo con documentación añadida, conviene revisar `LICENSE`, `KAYNAK.json` y `SOURCE.txt` en el repositorio para cumplir la atribución de forma correcta.
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta, por lo que no hay evidencia comunitaria de uso ni de estabilidad en producción.
- La prueba publicada es anecdótica y no debe presentarse como rendimiento: cualquier afirmación de calidad necesita evaluación propia con un conjunto etiquetado en turco.

## Enlaces
- Repositorio del espejo en Hugging Face: https://huggingface.co/turkishai/modernbert-tr-base-1k
- Modelo original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base-1k
- README del original en el commit fijado: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base-1k/blob/c2e35f553101cce5b03fbb318ef8728473fd34dd/README.md
- Licencia Apache 2.0 del repositorio: https://huggingface.co/turkishai/modernbert-tr-base-1k/blob/main/LICENSE
- Documento de la prueba manual y sus datos: https://huggingface.co/turkishai/modernbert-tr-base-1k/blob/main/deneme.json
- Metadatos de versión y fuentes: https://huggingface.co/turkishai/modernbert-tr-base-1k/blob/main/KAYNAK.json
- Texto plano de la card original: https://huggingface.co/turkishai/modernbert-tr-base-1k/blob/main/SOURCE.txt
- Dataset de entrenamiento citado: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset sugerido para ampliar la evaluación: https://huggingface.co/datasets/musabg/wikipedia-tr
- Ficha en el blog de Turkish AI: https://turkishai-blog.static.hf.space/kartlar/modernbert-tr-base-1k.html
- Artículo relacionado sobre selección de pruebas en turco: https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Índice de fichas de modelos: https://turkishai-blog.static.hf.space/modeller.html
