# turkishai/byt5-turkish-diacritics

## Resumen
`turkishai/byt5-turkish-diacritics` es un espejo (mirror) en Hugging Face del modelo `ceaksan/byt5-turkish-diacritics`, una adaptación experimental de ByT5 orientada a restaurar los caracteres diacríticos del turco (ç, ğ, ı, İ, ö, ş, ü) cuando el texto de entrada los ha perdido por normalización ASCII, teclados o malformaciones de codificación. El autor original es ceaksan; el repositorio `turkishai` se publica como copia con tarjeta en turco y no ha entrenado el modelo.

El modelo se enmarca en la familia ByT5, un encoder-decoder transformer que trabaja a nivel de byte, lo que le permite procesar texto sin tokenizador subword y manejar directamente bytes UTF-8 de caracteres turcos. La tarea se plantea como una transformación texto-a-texto: se antepone el prefijo `restore:` a la frase y el modelo devuelve la versión con diacríticos reconstruidos.

Es relevante porque la restauración automática de diacríticos turcos es un problema práctico en indexación, búsqueda, normalización de datos y corrección ortográfica, y este repositorio permite evaluar una aproximación byte-level con un modelo de 300 millones de parámetros y licencia Apache 2.0. Su estado es experimental y la propia tarjeta advierte de que los nombres propios y de lugar deben revisarse manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5 (encoder-decoder transformer a nivel de byte, familia T5) |
| Parametros totales | 300.768.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la tarjeta limita la generación a 96 tokens nuevos sin muestreo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo deriva de ByT5, una variante de T5 que evita el tokenizador SentencePiece y opera sobre bytes UTF-8, lo que en turco resulta especialmente útil porque permite manipular directamente caracteres como `ğ`, `ı` o `ş` sin fragmentaciones subword. El pipeline declarado es `text2text-generation` y la tarea concreta es una transformación de normalización: dada una frase sin diacríticos precedida del prefijo `restore:`, el modelo predice la frase restaurada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la duración del ajuste fino ni si se aplicaron técnicas de RLHF o DPO. La tarjeta indica que se trata de una adaptación experimental de ByT5 y que las pruebas publicadas son cualitativas, sin protocolo estadístico ni métricas agregadas.

## Capacidades
- Restauración de diacríticos turcos en texto plano que ha perdido `ç, ğ, ı, İ, ö, ş, ü` por normalización o codificación.
- Generación texto-a-texto condicionada por el prefijo `restore:`.
- Procesamiento byte-level mediante ByT5, lo que permite trabajar sobre cadenas UTF-8 sin dependencias de tokenizador subword.
- Capacidad multilingüe: limitada al turco según los metadatos del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- No se documenta soporte de cuantización, ni formatos GGUF, ni integración con TGI más allá del tag `text-generation-inference` presente en los metadatos.

## Casos de uso
- Normalización de bases de datos turcas: aplicar el modelo a columnas de texto almacenadas en ASCII (por ejemplo, `Izmir` → `İzmir`) antes de indexar, para recuperar la ortografía correcta en catálogos, fichas de cliente o registros administrativos.
- Corrección ortográfica en editores y formularios: ejecutar la restauración sobre entradas de usuario que hayan perdido diacríticos por teclados no turcos o por copia y pegado, ofreciendo una sugerencia previa a la validación humana.
- Búsqueda y recuperación de información: generar variantes con diacríticos a partir de consultas normalizadas para mejorar la coincidencia en motores de búsqueda que indexan texto con ortografía completa.
- Limpieza de corpus para entrenamiento: restaurar diacríticos en textos turcos normalizados antes de usarlos en el preentrenamiento o ajuste fino de modelos de lenguaje, evitando sesgos por inconsistencias ortográficas.
- Procesamiento de datos heredados: recuperar la ortografía original en exportaciones de sistemas antiguos o ficheros CSV donde la codificación se degradó a ASCII, aplicando el modelo por lotes.
- Evaluación comparativa de métodos de restauración: usar este modelo como baseline byte-level frente a enfoques basados en reglas o en modelos subword, empleando el conjunto propuesto `ekremcet/turkish-autocorrect-bench` como referencia.
- Preprocesado en pipelines de OCR: restaurar diacríticos en texto extraído de imágenes de documentos turcos antes de la etapa de análisis semántico o de almacenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta incluye únicamente pruebas cualitativas con dos frases: en el primer ejemplo (`Izmir sabahi sicak cay ictik.`) el modelo produce `İzmir sabahı sıcak çay içtik.`, y en el segundo (`Yarin Sivas yerine Igdir yoluna cikacagiz.`) produce `Yarın Sivas yerine İğdir yoluna çıkacağız.`, con el error de escribir `İğdir` en lugar de `Iğdır`. No hay MMLU, HumanEval ni métricas equivalentes porque el modelo no está orientado a esas tareas.

## Requisitos de hardware
- VRAM estimada para inferencia en `float32`: aproximadamente 1,2 GB de pesos (300.768.256 parámetros) más overhead de activaciones; la cifra exacta no está documentada.
- VRAM estimada en bf16/fp16: en torno a 600 MB de pesos, si el despliegue admite esa precisión; no disponible en la tarjeta.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabe en cualquier GPU de consumo moderna (GTX 1660 6 GB, RTX 3060, RTX 4060, RTX 4090) y también en CPU, como sugiere la propia tarjeta al describir pruebas "İşlemcide ne gördük?" (en CPU).
- Despliegue: compatible con la librería `transformers`; los metadatos incluyen los tags `text-generation-inference` y `endpoints_compatible`, lo que indica encaje con TGI y con endpoints gestionados. No se documenta soporte de llama.cpp, Ollama ni vLLM, y al no haber conversión GGUF publicada no se puede asumir.
- Latencia y throughput: no disponibles. La tarjeta indica que se generan como máximo 96 tokens nuevos sin muestreo, lo que puede truncar respuestas largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `turkishai/byt5-turkish-diacritics` (espejo) | 300.768.256 | no disponible | Restauración de diacríticos turcos (byte-level) | Apache 2.0 | Hugging Face, transformers |
| `ceaksan/byt5-turkish-diacritics` (original) | 300.768.256 | no disponible | La misma tarea; es el modelo base del espejo | Apache 2.0 | Hugging Face |
| ByT5 base de Google (multilingüe) | ~300 M (tamaño base) | no disponible | Tareas texto-a-texto genéricas multilingües, no especializado en diacríticos turcos | Apache 2.0 | Hugging Face, transformers |
| Enfoques basados en reglas o diccionarios para turco | no aplica | no aplica | Restauración de diacríticos por correspondencia | variable | Librerías y scripts |

La comparativa cuantitativa de rendimiento no está disponible: ninguno de los modelos referenciados tiene métricas publicadas en la información proporcionada que permitan una comparación numérica directa.

## Limitaciones y advertencias
- Modelo experimental: la tarjeta lo describe como una adaptación de prueba y las pruebas mostradas son dos frases, insuficientes para estimar una tasa de acierto general.
- Errores en nombres propios y topónimos: el propio ejemplo documentado muestra `Iğdır` restaurado como `İğdir`, y la tarjeta recomienda revisar manualmente los nombres de lugar.
- Riesgo de modificar palabras ya correctas: la tarjeta sugiere comprobar si el modelo altera términos que ya estaban bien escritos antes de aplicar la salida, lo que implica un riesgo de sobrecorrección.
- Truncamiento de salida: la generación se limita a 96 tokens nuevos sin muestreo, por lo que frases o documentos más largos pueden quedar cortados.
- Contexto de entrada máximo no documentado; no se especifica el límite de tokens de entrada.
- Idioma: el modelo está orientado exclusivamente al turco; su comportamiento con otros idiomas o con texto mixto no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribución del modelo original `ceaksan/byt5-turkish-diacritics`.
- Naturaleza de espejo: `turkishai` no ha entrenado el modelo ni modificado los pesos; los problemas del repositorio original se heredan íntegramente.

## Enlaces
- Repositorio Hugging Face (espejo): https://huggingface.co/turkishai/byt5-turkish-diacritics
- Modelo original: https://huggingface.co/ceaksan/byt5-turkish-diacritics
- Model card original (referencia de commit): https://huggingface.co/ceaksan/byt5-turkish-diacritics/blob/5e0fe5d13be1260312ecf472b098b721cacb40d5/README.md
- Licencia: https://huggingface.co/turkishai/byt5-turkish-diacritics/blob/main/LICENSE
- Conjunto de evaluación sugerido: https://huggingface.co/datasets/ekremcet/turkish-autocorrect-bench
- Tarjeta web del modelo: https://turkishai-blog.static.hf.space/kartlar/byt5-turkish-diacritics.html
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/turkcede-bir-ek.html
- Índice de modelos: https://turkishai-blog.static.hf.space/modeller.html
