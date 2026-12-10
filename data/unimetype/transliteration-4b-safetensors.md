# UnimeType/Transliteration-4B-Safetensors

## Resumen

Transliteration-4B es un modelo de lenguaje especializado en transliteración, desarrollado por UnimeType. Su tarea concreta es convertir texto escrito con caracteres latinos (pinyin, romaji, hindi romanizado, hinglish y arabizi) a los sistemas de escritura nativos correspondientes: chino simplificado, japonés, hindi (devanagari) y árabe. No se trata de un modelo conversacional generalista, sino de una herramienta de conversión de escritura con instrucciones de sistema específicas por tarea.

El modelo se construye mediante un ajuste fino con LoRA sobre Qwen/Qwen3.5-4B, un transformer de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) con arquitectura qwen3_5_text. Los pesos se distribuyen en formato safetensors en bf16, con un total de 426 tensores (402 en BF16 y 24 en FP32), y el repositorio ocupa 16,8 GB. La licencia es Apache 2.0.

Su relevancia radica en resolver un problema práctico de entrada de texto: los usuarios que escriben en teclados latinos necesitan convertir sus mensajes a la escritura nativa sin cambiar de teclado ni recurrir a servicios en la nube. El modelo está pensado para ejecución local (on-device) y su model card documenta explícitamente sus límites de preservación de inglés, URLs, código, números y puntuación. Existen versiones posteriores (2.0 v2.1 y 3.0) que el autor recomienda para nuevos desarrollos; este repositorio se conserva por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, tipo qwen3_5_text (Qwen3.5) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors en bf16 (principal); GGUF Q8_0 para llama.cpp; MLX 6-bit para Apple silicon |
| Idiomas soportados | en, zh, ja, hi, ar (entrada latina: pinyin, romaji, hindi romanizado, hinglish, arabizi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 426 tensores: 402 BF16 + 24 FP32); GGUF; MLX |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en Qwen3.5-4B, con la arquitectura de texto qwen3_5_text. El ajuste fino se realizó mediante LoRA sobre una base Qwen3.5-4B cuantizada a 4 bits, seguida de una fusión en coma flotante. El resultado se exportó al formato de modelo de texto de Hugging Face conservando los pesos ajustados. Es importante señalar que el almacenamiento en coma flotante no restaura la precisión previa a la cuantización de la base original, y que esta exportación no es una desquantización del modelo MLX 6-bit público ni el modelo base Qwen sin ajustar.

El modelo es exclusivamente de texto: no contiene pesos de visión ni pesos auxiliares MTP. La revisión exacta del snapshot base original no quedó registrada; el archivo PROVENANCE.json identifica la fuente retenida mediante SHA-256, y SHA256SUMS lista las sumas de comprobación de los archivos públicos. Los pesos exportados superaron una comprobación de ida y vuelta exacta de 426 tensores contra la fuente ajustada retenida. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Transliteración de pinyin a chino simplificado, con preservación de palabras inglesas claras, URLs, código, números, puntuación y saltos de línea.
- Transliteración de romaji a japonés.
- Transliteración de hindi romanizado e hinglish a devanagari.
- Transliteración de arabizi a escritura árabe.
- Conversión con instrucción de sistema por tarea: el prompt define el par origen-destino y el modelo devuelve solo el texto convertido.
- Modo de pensamiento desactivable mediante el parámetro enable_thinking=False del chat template; el ejemplo de uso lo desactiva explícitamente.
- Generación de texto con formato conversacional (chat template de Qwen).
- No dispone de tool calling ni function calling documentados.
- No dispone de capacidades de agente ni de razonamiento multi-paso documentadas.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Teclados móviles y de escritorio: integración en la aplicación UnimeType Keyboard para que un usuario que escribe en pinyin obtenga caracteres chinos en el campo de texto, con el modelo ejecutándose localmente y sin enviar pulsaciones a un servidor.
- Herramientas de conversión en línea: los conversores gratuitos del autor (pinyin a chino, romaji a hiragana, inglés a hindi, translit a cirílico) pueden servirse con este modelo o sus versiones posteriores para conversiones puntuales sin instalación.
- Procesamiento por lotes de mensajes de chat: normalizar conversaciones multilingües donde los usuarios escribieron en hinglish o arabizi, convirtiendo cada mensaje a la escritura nativa antes de indexarlo o analizarlo.
- Preprocesamiento para pipelines de NLP: transformar entradas romanizadas a devanagari o árabe antes de pasarlas a modelos de análisis de sentimiento o clasificación entrenados en la escritura nativa.
- Aplicaciones de accesibilidad: permitir que usuarios con teclados latinos redacten en su escritura materna sin aprender un teclado nuevo, con la conversión ejecutada en el dispositivo.
- Entornos con restricciones de privacidad: despliegue local en portátiles Apple silicon (MLX) o en servidores propios (transformers, llama.cpp) para que el texto del usuario no salga de la infraestructura controlada.
- Generación de datos de entrenamiento: producir pares romanizado-escritura nativa para aumentar corpus de transliteración, revisando manualmente las salidas por los errores conocidos en entradas cortas ambiguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay una puntuación de precisión del conjunto completo para esta versión safetensors, y que las puntuaciones de las versiones MLX 6-bit y GGUF Q8_0 no establecen su precisión. Como referencia del linaje, la model card cita para la versión 2.0 (v2.1) un 88,4 % de precisión estricta en 4 idiomas y un 93,2 % de precisión por carácter en frases largas multiclausura, con +32,8 % sobre la v1.0, pero esos datos no son aplicables a este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,4 GB solo para pesos (4,2 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; el autor no publica una cifra mínima de memoria.
- GPU recomendadas: el autor no documenta GPU concretas. La verificación de carga se realizó con Transformers 5.16.1 y PyTorch 2.11.0, y el ejemplo de ejecución con MLX-LM 0.31.3 / MLX 0.32.2 en un Apple M5 Pro con 48 GB de memoria.
- Cabe en GPU de consumo: con cuantización Q8_0 (GGUF) o 6-bit (MLX) los requisitos bajan respecto a bf16; el autor no publica cifras de VRAM para esas variantes.
- Opciones de despliegue: MLX-LM (Apple silicon), Transformers con Qwen3_5ForCausalLM, llama.cpp mediante el archivo GGUF Q8_0. Inferencia en NVIDIA CUDA, AMD ROCm, iOS y Android no está verificada.
- Latencia y throughput: no disponibles. El autor no hace ninguna afirmación de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration-4B (este) | 4,2 B | no disponible | Transliteración pinyin/romaji/hindi/arabizi a 4 escrituras | Apache 2.0 | Safetensors, GGUF, MLX |
| UnimeType Transliteration-2.0-4B (v2.1) | 4 B (clase) | no disponible | Misma tarea, 4 idiomas; 88,4 % precisión estricta reportada | Apache 2.0 | Safetensors y variantes |
| UnimeType Transliteration-2.0-0.8B | 0,8 B (clase) | no disponible | Misma tarea en versión ultraligera | Apache 2.0 | Safetensors |
| UnimeType Transliteration-3.0-4B | 4 B (clase) | no disponible | Motor de 12 idiomas; hasta +16 pp de precisión ciega sobre versiones previas | Apache 2.0 | Safetensors |
| Qwen/Qwen3.5-4B | 4 B (clase) | no disponible | Modelo base generalista de texto | no disponible en la información | Hugging Face |

La comparativa con modelos de otros autores dedicados a transliteración no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No hay puntuación de precisión del conjunto completo para esta exportación safetensors; las métricas de las variantes MLX 6-bit y GGUF Q8_0 no son trasladables.
- En la validación de producción, un caso de contexto en árabe devolvió un salto de línea final extra y falló la comprobación de formato de salida; la exportación GGUF BF16 reprodujo el mismo fallo.
- Errores documentados en entradas cortas ambiguas en inglés, en la elección de dialecto y ortografía del árabe, y en la preservación de puntuación o emojis en japonés.
- La preservación de inglés, URLs, código, números, puntuación y saltos de línea no está garantizada; hay que revisar la salida antes de aceptar sustituciones.
- El ajuste se hizo sobre una base cuantizada a 4 bits; el almacenamiento en coma flotante no recupera la precisión previa a la cuantización.
- La revisión exacta del snapshot base original no se registró; la procedencia se documenta solo por hash SHA-256.
- Modelo exclusivamente de texto: no admite visión ni audio.
- No hay soporte documentado de tool calling, agentes ni razonamiento multi-paso; no debe emplearse como modelo conversacional generalista.
- Inferencia en CUDA, ROCm, iOS y Android no verificada; el autor no ofrece garantías de memoria ni de velocidad.
- Licencia Apache 2.0: permite uso comercial, pero el autor recomienda migrar a las versiones 2.0 o 3.0, que este repositorio solo conserva por reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-4B-Safetensors
- Versión GGUF: https://huggingface.co/UnimeType/Transliteration-4B-GGUF/tree/main
- Versión MLX: https://huggingface.co/UnimeType/Transliteration-4B/tree/main
- Versión 2.0 v2.1 (4B): https://huggingface.co/UnimeType/Transliteration-2.0-4B-Safetensors
- Versión 2.0 ultraligera (0.8B): https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
- Versión 3.0 (4B): https://huggingface.co/UnimeType/Transliteration-3.0-4B-Safetensors
- Colección Transliteration 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicación UnimeType Keyboard: https://unimetype.com/download
- Conversor pinyin a chino: https://unimetype.com/tools/pinyin-to-chinese
- Conversor romaji a hiragana: https://unimetype.com/tools/romaji-to-hiragana
- Conversor inglés a hindi: https://unimetype.com/tools/english-to-hindi
- Conversor translit a cirílico: https://unimetype.com/tools/translit-to-cyrillic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
