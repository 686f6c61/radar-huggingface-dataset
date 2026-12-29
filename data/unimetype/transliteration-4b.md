# UnimeType/Transliteration-4B

## Resumen
UnimeType Transliteration 4B es un modelo de conversión de escritura (transliteración) orientado a mensajes cotidianos con mezcla de idiomas. Lo desarrolla UnimeType, autor de una aplicación de teclado que integra la función "Convert", y está afinado a partir de Qwen/Qwen3.5-4B. Su tarea es convertir texto escrito en caracteres latinos —Pinyin, Romaji, hindi romanizado y Hinglish, y Arabizi— al sistema de escritura destino correspondiente: chino simplificado, japonés, devanagari o árabe, dejando intactos los términos ingleses, nombres de producto, URLs, código, números, puntuación y emoji.

El modelo se distribuye en formato MLX de 6 bits para Apple silicon, con exportaciones adicionales en safetensors y GGUF Q8_0, y está publicado bajo licencia Apache 2.0. Es relevante ahora porque cubre un caso de uso estrecho pero muy extendido en dispositivos: escribir con caracteres latinos familiarizados y obtener el sistema de escritura correcto en una sola pasada, sin depender de servicios en la nube. La model card indica que esta versión está marcada como reemplazada por lanzamientos posteriores (Transliteration 3.0, 3.4 y 3.5), que se conserva por compatibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo afinado sobre Qwen/Qwen3.5-4B; la model card no describe la arquitectura interna) |
| Parametros totales | No disponible de forma verificada; el identificador comercial indica 4B y el recuento de parámetros de Hugging Face figura sin verificar |
| Parametros activos | No disponible |
| Longitud de contexto | 2048 tokens (contexto usado para validación según la model card) |
| Tipos de cuantizacion | 6 bits (MLX); GGUF Q8_0 en repositorio separado; safetensors en punto flotante estándar |
| Idiomas soportados | en, zh, ja, hi, ar (según metadatos de Hugging Face) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (6-bit), safetensors estándar, GGUF Q8_0 |

## Arquitectura y entrenamiento
El modelo es un ajuste fino (fine-tuning) de Qwen/Qwen3.5-4B, cuantizado a 6 bits para ejecución con MLX en Macs con Apple silicon. La model card no detalla la arquitectura interna del modelo base —transformer denso o híbrido—, ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del ajuste.

La información disponible se limita a la funcionalidad objetivo: conversión de texto romanizado a cuatro sistemas de escritura (chino simplificado, japonés, hindi en devanagari y árabe), con preservación de elementos que deben permanecer sin cambios (inglés, nombres de producto, URLs, código, números, puntuación, saltos de línea, Markdown y emoji). La model card advierte explícitamente de un error conocido en árabe relacionado con una nueva línea final, y recomienda desactivar el modo de razonamiento (etiquetas think) y usar temperatura 0 con un máximo de 128 tokens para mensajes cortos.

## Capacidades
- Conversión de Pinyin y Pinyin sin marcas tonales a caracteres chinos simplificados.
- Conversión de Romaji a kanji, hiragana y katakana.
- Conversión de hindi romanizado y Hinglish a devanagari, preservando términos en inglés.
- Conversión de Arabizi y árabe romanizado conversacional a escritura árabe, preservando inglés.
- Preservación de inglés, nombres de producto, vocabulario técnico, URLs, direcciones de correo y fragmentos de código dentro del texto convertido.
- Mantenimiento de puntuación, saltos de línea, Markdown, números y emoji.
- Detección implícita de texto que ya está en el sistema de escritura destino, que no debe modificarse.
- Salida directa del texto convertido, sin explicaciones ni formato adicional.
- Modo conversacional y generación de texto (pipeline `text-generation`).
- No dispone de soporte documentado de tool calling, function calling ni razonamiento multi-paso; el modo de razonamiento se recomienda desactivado para esta tarea.

## Casos de uso
- Mensajería en dispositivos móviles: el usuario escribe con caracteres latinos y el modelo devuelve el mensaje en el sistema de escritura correcto. Su contexto de 2048 tokens y su diseño para frases cortas lo hacen adecuado para chat de baja latencia en local.
- Teclado y aplicación de escritura: integración directa en la función "Convert" de la app UnimeType, donde el modelo convierte la entrada del usuario sin salir del dispositivo y sin dependencias de red.
- Soporte a usuarios multilingües en atención al cliente: conversión de mensajes en Hinglish o Arabizi a hindi o árabe estándar para su procesamiento posterior, preservando nombres de producto y URLs que aparecen en la conversación.
- Documentación técnica con términos mezclados: conversión de notas o instrucciones escritas en Pinyin o Romaji que contienen términos en inglés, comandos y fragmentos de código, que deben quedar intactos al pasar al sistema de escritura local.
- Publicación de contenido en soportes mixtos: adaptación de titulares o mensajes cortos escritos en caracteres latinos a la escritura local para redes sociales o boletines en chino, japonés, hindi o árabe.
- Procesamiento de entrada de voz o dictado: transcripción romanizada de audio convertida a la escritura nativa como paso previo a la revisión humana.
- Prototipado en Mac con Apple silicon: ejecución local mediante MLX-LM o LM Studio para pruebas de conversión sin GPU dedicada y con modelo de 6 bits en memoria unificada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card cita cifras de lanzamientos posteriores (por ejemplo, 74,0 % para Transliteration-3.4-4B y 88,4 % de precisión estricta en cuatro idiomas para Transliteration-2.0-4B v2.1), pero no atribuye ninguna métrica a este modelo en concreto.

## Requisitos de hardware
- Inferencia en MLX sobre Apple silicon con pesos de 6 bits; el tamaño del repositorio es de 6,9 GB, aunque la model card no indica la VRAM ni la memoria unificada necesaria.
- La cuantización de 6 bits reduce el consumo frente a pesos en punto flotante, pero no se documenta la huella exacta.
- No hay datos publicados de GPU compatibles ni de si cabe en GPU de consumo (RTX 4090, etc.): los pesos principales están en formato MLX, pensado para Mac, y existe un repositorio GGUF Q8_0 para ejecución con llama.cpp.
- Opciones de despliegue: MLX-LM, LM Studio (runtime compatible con MLX) y llama.cpp mediante la exportación GGUF Q8_0. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponible. La model card solo indica un máximo recomendado de 128 tokens para mensajes cortos y una temperatura de 0.
- Configuración recomendada: razonamiento desactivado (etiquetas think), temperatura 0, máximo 128 tokens en mensajes cortos, contexto de validación de 2048 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| UnimeType Transliteration-4B (este) | ~4B (no verificado) | 2048 tokens validados | Apache 2.0 | MLX 6-bit, safetensors, GGUF Q8_0 | Versión marcada como reemplazada |
| UnimeType Transliteration-3.4-4B | 4B (según nombre) | No disponible | Apache 2.0 (no confirmado) | No disponible | Recomendado para 12 idiomas; la model card cita 74,0 % |
| UnimeType Transliteration-3.0-4B | 4B (según nombre) | No disponible | No disponible | No disponible | Familia 3.0 (0.8B/2B/4B/9B), hasta +16 pp de precisión ciega |
| UnimeType Transliteration-3.5-zh-4B / 9B | 4B y 9B | No disponible | No disponible | No disponible | Orientados a chino + inglés; el 9B se presenta como modelo insignia |
| Qwen/Qwen3.5-4B (base) | 4B (según nombre) | No disponible | No disponible | No disponible | Modelo base antes del ajuste fino |

La comparación con alternativas externas de la misma categoría (transliteración romanizada a escritura nativa) no está disponible en la información proporcionada.

## Limitaciones y advertencias
- La model card indica revisar las salidas antes de usarlas: la preservación de inglés, URLs, código y puntuación no está garantizada.
- Error conocido en árabe relacionado con una nueva línea final, documentado en las exportaciones de safetensors y GGUF.
- Esta versión está marcada como reemplazada (superseded) y se mantiene pública solo por compatibilidad; se recomienda migrar a Transliteration-3.4-4B o a los modelos 3.5 para chino e inglés.
- El alcance idiomático se limita a chino, japonés, hindi y árabe como destinos, con inglés como idioma preservado; no se documenta soporte para otros sistemas de escritura.
- La arquitectura, los datos de entrenamiento y el origen del ajuste fino no están documentados; no se puede evaluar el sesgo por composición del dataset.
- Riesgo de alucinación en la conversión de términos ambiguos o nombres propios: la model card no ofrece métricas de precisión para esta versión.
- El modelo usa etiquetas think en el pipeline de generación; para esta tarea la model card recomienda desactivarlas, por lo que conviene verificar la configuración del runtime.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y verificar las condiciones del modelo base Qwen/Qwen3.5-4B.
- Los pesos principales están en formato MLX, orientado a Apple silicon; en otros entornos hay que recurrir a las exportaciones safetensors o GGUF, que la model card asocia a validaciones específicas por runtime.
- El modelo está diseñado para mensajes cortos (máximo recomendado de 128 tokens); textos largos pueden degradar la preservación de elementos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/UnimeType/Transliteration-4B
- Pesos en safetensors: https://huggingface.co/UnimeType/Transliteration-4B-Safetensors/tree/main
- Pesos GGUF Q8_0: https://huggingface.co/UnimeType/Transliteration-4B-GGUF/tree/main
- Lanzamiento recomendado (12 idiomas): https://huggingface.co/UnimeType/Transliteration-3.4-4B
- Versión para chino e inglés (4B): https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Versión para chino e inglés (9B): https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
- Colección Transliteration 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Transliteration-3.0-4B: https://huggingface.co/UnimeType/Transliteration-3.0-4B
- Transliteration-2.0-4B: https://huggingface.co/UnimeType/Transliteration-2.0-4B
- Transliteration-2.0-0.8B: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
- Espacio de demostración: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación: https://unimetype.com/download
- Conversor Pinyin a chino: https://unimetype.com/tools/pinyin-to-chinese
- Conversor Romaji a japonés: https://unimetype.com/tools/romaji-to-hiragana
- Conversor Hinglish a hindi: https://unimetype.com/tools/english-to-hindi
- Conversor translit a cirílico: https://unimetype.com/tools/translit-to-cyrillic
