# UnimeType/Transliteration-4B

## Resumen

UnimeType Transliteration 4B es un modelo de conversión de escritura (transliteración) desarrollado por UnimeType, un proyecto centrado en la entrada de texto multilingüe en dispositivos. El modelo parte de Qwen3.5-4B y se ha ajustado finamente para una tarea muy concreta: convertir texto romanizado (Pinyin, Romaji, hindi romanizado, Hinglish y Arabizi) a su escritura nativa (chino simplificado, japonés, devanagari y árabe), preservando intactos los términos en inglés, nombres de producto, URLs, código, números, puntuación y emoji que aparezcan mezclados en la frase.

La relevancia del modelo está en su enfoque: no es un traductor ni un asistente general, sino un motor de conversión de script pensado para teclados móviles y de escritorio. Con 4.205.751.296 parámetros y una ventana de contexto validada de 2.048 tokens, está diseñado para frases cortas de chat y mensajes mixtos, no para documentos largos. Se distribuye en formato MLX de 6 bits (tamaño de archivo 3,42 GB) para Apple Silicon, con exportaciones adicionales en safetensors estándar y GGUF Q8_0.

El repositorio corresponde a la versión 1.0 del modelo; el propio autor lo conserva por reproducibilidad y remite a la generación 3.0 como la recomendada actualmente. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las obligaciones de atribución de la propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B, familia qwen3_5) |
| Parametros totales | 4.205.751.296 (4B class) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens usados en validación; longitud máxima nativa no disponible |
| Tipos de cuantizacion | MLX 6-bit affine, group size 64; exportación GGUF Q8_0; safetensors en coma flotante estándar |
| Idiomas soportados | en, zh, ja, hi, ar (entrada romanizada en latín, salida en escritura nativa) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (repo principal), safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer decoder-only Qwen3.5-4B. No se documenta en la información disponible la composición exacta del dataset de ajuste, el número de tokens de entrenamiento, ni si se emplearon técnicas de RLHF o DPO. La model card describe el objetivo de entrenamiento de forma funcional: conversión contextual de script con preservación de elementos que no deben transformarse (inglés, código, URLs, Markdown, números y emoji).

La innovación principal no es arquitectónica sino de producto: el modelo opera en modo de conversión directa, sin modo de razonamiento (thinking desactivado), con temperatura 0 y un máximo de 128 tokens de salida para mensajes cortos. Está empaquetado en MLX para ejecución local en Apple Silicon, lo que lo orienta a inferencia en dispositivo (teclado móvil y de escritorio) más que a servidores. Las exportaciones a safetensors y GGUF amplían la compatibilidad con otros runtimes, aunque la model card advierte que dichas exportaciones documentan un error conocido de salto de línea final en árabe y validaciones específicas por runtime.

## Capacidades

- Conversión de Pinyin (con y sin tonos) a caracteres chinos simplificados.
- Conversión de Romaji a japonés con mezcla de kanji, hiragana y katakana.
- Conversión de hindi romanizado y Hinglish a devanagari, preservando términos en inglés.
- Conversión de Arabizi y árabe romanizado conversacional a escritura árabe, preservando inglés.
- Preservación de términos en inglés, nombres de producto, vocabulario técnico, URLs, correos electrónicos y fragmentos de código.
- Preservación de puntuación, saltos de línea, Markdown, números y emoji.
- Detección implícita de texto que ya está en la escritura destino, que debe devolverse sin cambios.
- Manejo de frases mixtas y mensajes conversacionales cortos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de tarea única.
- No realiza traducción, reescritura, pulido ni explicación; solo conversión de script.

## Casos de uso

- Teclados móviles y de escritorio: integración en la app UnimeType (iOS, iPadOS, Android, macOS y Windows en beta) para que el usuario escriba en latín y convierta a la escritura deseada con una pulsación. El tamaño de 3,42 GB en 6 bits y el contexto de 2.048 tokens encajan con mensajes de chat típicos.
- Mensajería mixta en entornos laborales: frases como `aaj meeting hai` o `ashita Tokyo de meeting ga arimasu` se convierten preservando los términos en inglés, algo habitual en equipos internacionales que mezclan inglés con la lengua local.
- Soporte al cliente en mercados asiáticos y de Oriente Medio: agentes que escriben en romanización rápida pueden generar respuestas en la escritura nativa sin cambiar de teclado, manteniendo nombres de producto y enlaces intactos.
- Localización de contenido generado por usuarios: normalización de comentarios, reseñas y chats escritos en Pinyin, Romaji o Arabizi antes de almacenarlos o mostrarlos en la interfaz en su script nativo.
- Procesamiento de entradas en buscadores y formularios: conversión previa de consultas romanizadas a la escritura nativa para mejorar la coincidencia con índices en chino, japonés, hindi o árabe.
- Herramientas de accesibilidad y aprendizaje de idiomas: utilidades que muestran al estudiante cómo se escribe en script nativo lo que acaba de teclear en romanización, con preservación de números y puntuación para no alterar el texto original.
- Preprocesado en pipelines de NLP: paso previo de normalización de script antes de tareas posteriores (clasificación, moderación, extracción de entidades) en corpus multilingües con mezcla de latín y escrituras nativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluación histórica con coincidencia exacta del texto final, pero el contenido proporcionado se interrumpe antes de detallar las cifras. Tampoco se ofrecen datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: el repo MLX de 6 bits ocupa 3,42 GB en disco; en memoria unificada de Apple Silicon se requiere un espacio comparable más el overhead del runtime. La exportación GGUF Q8_0 y la de safetensors en coma flotante requieren más memoria (del orden de 8-9 GB para fp16, estimación no confirmada en la información disponible).
- GPU recomendadas: el formato principal es MLX, orientado a Apple Silicon (series M1, M2, M3, M4). Para GGUF y safetensors, cabe en GPUs de consumo con 8-12 GB de VRAM, como RTX 3060, RTX 4060 Ti o RTX 4070; en A100 y H100 se ejecutaría sobradamente, aunque el modelo está pensado para dispositivo.
- Cabe en GPU de consumo: sí, en el rango de 8-12 GB de VRAM para cuantizaciones de 6-8 bits.
- Opciones de despliegue: MLX-LM y LM Studio (Apple Silicon); llama.cpp u Ollama para la exportación GGUF; vLLM o TGI para la exportación safetensors si se necesita servir en GPU.
- Latencia y throughput: no disponibles en la información proporcionada. El diseño con temperatura 0 y salida máxima de 128 tokens sugiere una latencia baja para mensajes cortos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 4B | 4,2B | 2.048 tokens validados | Transliteración de 4 scripts | Apache 2.0 | MLX, safetensors, GGUF |
| Qwen3.5-4B (modelo base) | 4B class | no disponible | Generación de texto general | no disponible en la información | Hugging Face |
| UnimeType Transliteration 2.0-4B | 4B class | no disponible | Transliteración (4 idiomas) | no disponible en la información | Hugging Face |
| UnimeType Transliteration 3.0-4B | 4B class | no disponible | Transliteración (12 idiomas) | no disponible en la información | Hugging Face |

La comparación con modelos de propósito general no es directa: este modelo sacrifica el razonamiento y la generación abierta por una tarea de conversión de script muy acotada. Frente a sus propias versiones posteriores, la 3.0 amplía a 12 idiomas y reporta hasta +16 puntos porcentuales de precisión ciega, según la model card.

## Limitaciones y advertencias

- Es un modelo de tarea única: no traduce, no reescribe, no explica y no mantiene conversaciones. Usarlo fuera de la conversión de script produce resultados no fiables.
- El autor advierte explícitamente de que la preservación de términos en inglés, URLs, código y emoji no está garantizada; recomienda revisar las salidas antes de usarlas.
- Error conocido de salto de línea final en árabe en las exportaciones safetensors y GGUF.
- Ventana de contexto validada de solo 2.048 tokens: no apto para documentos largos ni para conversaciones multi-turno extensas.
- Riesgo de alucinación y de conversiones incorrectas en palabras ambiguas, especialmente en Pinyin sin tonos y en Arabizi, donde una misma secuencia latina puede corresponder a varias lecturas.
- Sesgos lingüísticos y de dominio no documentados; el modelo se entrenó para mensajes cotidianos y vocabulario técnico en inglés, por lo que puede fallar en jerga regional o dialectos no representados.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo se distribuye como versión 1.0 preservada por reproducibilidad; el autor recomienda migrar a la generación 3.0.
- El formato principal MLX limita el despliegue directo a Apple Silicon; para otras plataformas hay que recurrir a las exportaciones GGUF o safetensors, con validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Exportación safetensors: https://huggingface.co/UnimeType/Transliteration-4B-Safetensors/tree/main
- Exportación GGUF: https://huggingface.co/UnimeType/Transliteration-4B-GGUF/tree/main
- Versión 2.0-4B: https://huggingface.co/UnimeType/Transliteration-2.0-4B
- Versión 2.0-0.8B: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
- Versión 3.0-4B: https://huggingface.co/UnimeType/Transliteration-3.0-4B
- Colección de la versión 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la app UnimeType: https://unimetype.com/download
- Convertidor Pinyin a chino: https://unimetype.com/tools/pinyin-to-chinese
- Convertidor Romaji a hiragana: https://unimetype.com/tools/romaji-to-hiragana
- Convertidor inglés a hindi: https://unimetype.com/tools/english-to-hindi
- Convertidor translit a cirílico: https://unimetype.com/tools/translit-to-cyrillic
