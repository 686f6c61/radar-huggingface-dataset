# UnimeType/Transliteration-4B-Safetensors

## Resumen

Transliteration-4B es un modelo de generacion de texto de la familia Qwen3.5, afinado por UnimeType para una tarea muy concreta: convertir texto escrito en caracteres latinos (pinyin, romaji, hindi romanizado, hinglish y arabizi) a los sistemas de escritura nativos correspondientes (chino simplificado, japones, hindi y arabe). El modelo parte de Qwen/Qwen3.5-4B y conserva 4.205.751.296 parametros, con soporte para ingles, chino, japones, hindi y arabe.

Su relevancia practica radica en que resuelve un problema de entrada de texto en dispositivos: usuarios que escriben en teclados latinos necesitan que el modelo convierta la transliteracion a la escritura correcta sin traducir ni reescribir el contenido, preservando palabras en ingles, URLs, codigo, numeros y puntuacion. Se distribuye bajo licencia Apache 2.0 en formato safetensors, con variantes GGUF y MLX para despliegue local.

La model card indica que esta version esta marcada como "superseded" (sustituida) por releases posteriores de la misma familia (Transliteration-3.4-4B y 3.5-zh-4B/9B), por lo que se mantiene publica principalmente por compatibilidad y reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (qwen3_5_text, familia Qwen3.5) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Safetensors en punto flotante (BF16 segun ejemplo de carga); GGUF Q8_0; MLX 6-bit |
| Idiomas soportados | en, zh, ja, hi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,8 GB); GGUF y MLX en repos separados |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-4B, un transformer causal de la familia Qwen3.5 con 4,2 mil millones de parametros. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; estos datos figuran como no disponibles.

La tarea de entrenamiento es la transliteracion supervisada con instrucciones: el modelo recibe un mensaje de sistema que especifica el idioma de destino y debe devolver exclusivamente el texto convertido, sin traducir, pulir ni explicar. La model card menciona que el modelo admite "thinking mode" (etiquetas think) desactivable mediante `enable_thinking=False` en la plantilla de chat, y que las exportaciones se validaron con una comprobacion de ida y vuelta de 426 tensores contra los pesos originales afinados. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Transliteracion de pinyin a chino simplificado.
- Transliteracion de romaji a japones (hiragana/kanji segun contexto).
- Transliteracion de hindi romanizado y hinglish a devanagari.
- Transliteracion de arabizi a escritura arabe.
- Preservacion (no garantizada) de palabras en ingles, URLs, codigo, numeros, puntuacion y saltos de linea.
- Generacion de texto conversacional con plantilla de chat (formato de mensajes system/user).
- Modo "thinking" (etiquetas think) activable o desactivable.
- Soporte multilingue limitado a los cinco idiomas declarados (en, zh, ja, hi, ar).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Teclados y apps de entrada en movil: el modelo convierte lo que el usuario teclea en un teclado latino (pinyin, romaji, hinglish, arabizi) a la escritura nativa antes de enviar el mensaje; su tamano de 4B permite ejecucion local en dispositivos con recursos moderados.
- Mensajeria instantanea multilingue: integrado como paso de preprocesado en un cliente de chat, convierte mensajes romanizados a chino, japones, hindi o arabe manteniendo intactos enlaces y numeros de telefono.
- Herramientas web de conversion sin instalacion: la propia documentacion enlaza convertidores online de pinyin a chino, romaji a japones, hinglish a hindi y translit ruso a cirilico, que pueden servirse con este modelo como backend.
- Normalizacion de datos para pipelines de NLP: convertir corpus romanizados (por ejemplo, titulos o comentarios en hinglish) a su escritura nativa antes de alimentar modelos de analisis o busqueda.
- Asistencia a la escritura en entornos de desarrollo: el modelo preserva bloques de codigo y URLs, por lo que puede usarse para convertir comentarios o cadenas romanizadas en documentacion tecnica sin alterar el codigo.
- Despliegue en Apple silicon: con MLX-LM (probado con MLX-LM 0.31.3 / MLX 0.32.2 en un M5 Pro con 48 GB) se puede ejecutar localmente para conversiones por lotes sin depender de la nube.
- Traduccion asistida con revisión humana: como primer paso para convertir entradas romanizadas antes de una revision editorial, dado que la model card advierte que la preservacion de formato no esta garantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta release en safetensors. La model card indica explicitamente que no existe una puntuacion de precision de suite completa para esta version y que las puntuaciones de las versiones MLX 6-bit y GGUF Q8_0 no establecen su precision.

Datos de rendimiento citados en la model card (corresponden a otras releases de la familia, no a esta):

| Release | Dato citado |
|---|---|
| Transliteration-3.4-4B | 74,0 % (12 idiomas), 0 casos danados |
| Transliteration-3.5-zh-4B | 197 ms (chino + ingles) |
| Transliteration-2.0 v2.1 (4B) | 88,4 % precision estricta (4 idiomas); 93,2 % en frases largas multi-clausula |
| Esta release (4B safetensors) | Sin puntuacion publicada; una prueba de produccion en arabe fallo la comprobacion de formato por un salto de linea final extra |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 4,2 B de parametros, en BF16 el peso ronda los 8,4 GB; en cuantizacion de 8 bits, unos 4,2 GB; en 6 bits (MLX), aproximadamente 3,2 GB. Son estimaciones derivadas del tamano, no cifras publicadas por el autor.
- GPU recomendadas: no se documentan GPU concretas. El autor verifico la carga en Apple M5 Pro (48 GB) con MLX y en Transformers 5.16.1 con PyTorch 2.11.0, pero no confirma inferencia en CUDA ni ROCm.
- Consumer GPU: por tamano, cabria en GPUs con 8-12 GB en cuantizaciones de 8 bits o menores, aunque el autor no lo verifica.
- Opciones de despliegue: MLX-LM (Apple silicon), Transformers con `Qwen3_5ForCausalLM`, llama.cpp mediante el repo GGUF (Q8_0), y endpoints compatibles segun los tags del Hub.
- Latencia y throughput: no disponible para esta release. La model card declara que no se hace ninguna afirmacion de velocidad ni de memoria minima.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| Transliteration-4B-Safetensors (esta) | 4,2 B | no disponible | sin puntuacion publicada | Apache 2.0 | Superseded |
| Transliteration-3.4-4B-Safetensors | 4 B | no disponible | 74,0 % (12 idiomas) | no disponible | Release recomendada para 12 idiomas |
| Transliteration-3.5-zh-4B-Safetensors | 4 B | no disponible | 197 ms (chino + ingles) | no disponible | Release rapida para zh/en |
| Transliteration-2.0-4B-Safetensors | 4 B | no disponible | 88,4 % (4 idiomas) | no disponible | Generacion anterior (v2.1) |

La model card indica que 3.4-4B supera a 3.0-9B con la mitad de RAM y que 3.5-zh-9B supera a DeepSeek V4.1 Flash en la tarea zh/en, segun afirmaciones del propio autor que no se acompanan de tablas de benchmark detalladas.

## Limitaciones y advertencias

- Release sustituida: la model card recomienda migrar a Transliteration-3.4-4B (12 idiomas) o a 3.5-zh-4B/9B (chino + ingles); esta version se conserva por compatibilidad.
- Sin puntuacion de precision publicada para esta exportacion en safetensors; las metricas de otras versiones no son extrapolables.
- La preservacion de ingles, URLs, codigo, numeros, puntuacion y saltos de linea no esta garantizada; hay que revisar la salida antes de usarla.
- Errores conocidos en entradas cortas ambiguas en ingles, en la eleccion de dialecto y ortografia arabe, y en la preservacion de puntuacion o emojis japoneses.
- En una prueba de produccion en arabe, la salida incluyo un salto de linea final extra y fallo la comprobacion de formato; el fallo se reprodujo tambien en la exportacion GGUF BF16.
- Inferencia en NVIDIA CUDA, AMD ROCm, iOS y Android no verificada por el autor.
- No se documenta longitud de contexto maxima ni soporte de tool calling o agentes.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser una tarea de conversion, el riesgo principal es la alteracion no deseada del texto en lugar de la invencion de contenido.

## Enlaces

- Repositorio Hugging Face (safetensors): https://huggingface.co/UnimeType/Transliteration-4B-Safetensors
- Repositorio GGUF (Q8_0): https://huggingface.co/UnimeType/Transliteration-4B-GGUF/tree/main
- Repositorio MLX (6-bit): https://huggingface.co/UnimeType/Transliteration-4B/tree/main
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Release recomendada 12 idiomas: https://huggingface.co/UnimeType/Transliteration-3.4-4B-Safetensors
- Release chino + ingles (4B): https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-Safetensors
- Release chino + ingles (9B): https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-Safetensors
- Coleccion Transliteration 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Release 2.0-4B: https://huggingface.co/UnimeType/Transliteration-2.0-4B-Safetensors
- Release 2.0-0.8B: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- App de teclado: https://unimetype.com/download
- Convertidor pinyin a chino: https://unimetype.com/tools/pinyin-to-chinese
- Convertidor romaji a japones: https://unimetype.com/tools/romaji-to-hiragana
- Convertidor hinglish a hindi: https://unimetype.com/tools/english-to-hindi
- Convertidor translit ruso a cirilico: https://unimetype.com/tools/translit-to-cyrillic
